"""Shortcron plugin launcher. It starts the Shortcron video tools for Claude Code. The first time, it downloads one file (a Python wheel)
from app.shortcron.com with your key, checks it against WHEEL_SHA256 below, and installs it in this plugin's own data folder. The packages
it needs come from PyPI at the exact versions and hashes in requirements.txt. Standard library only. MIT licence.

Until the tools are installed it offers one tool, `setup`, which answers with one plain next step. After that it only passes messages on.
"""
import hashlib, json, os, re, shutil, subprocess, sys, threading, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
DATA = Path(os.environ.get("SHORTCRON_PLUGIN_DATA") or Path.home() / ".shortcron" / "plugin")
HOME = Path(os.environ.get("SHORTCRON_HOME") or Path.home() / ".shortcron")
WHEEL = f"shortcron-{VERSION}-py3-none-any.whl"
WHEEL_SHA256 = "fc77d3e017ad5288226247c1a25b76cc97a0a54a30cc82de82005762b4587a56"
if os.name != "nt":   # an app opened from the Mac's Dock gets a short PATH without Homebrew's folder, where uv and ffmpeg are
    os.environ["PATH"] = os.pathsep.join([os.environ.get("PATH", ""), "/opt/homebrew/bin", "/usr/local/bin", str(Path.home() / ".local/bin")])
SITE = "https://app.shortcron.com"
if re.fullmatch(r"http://127\.0\.0\.1:\d+", os.environ.get("SHORTCRON_DOWNLOAD_URL", "")):   # our own tests; no other address is accepted
    SITE = os.environ["SHORTCRON_DOWNLOAD_URL"]
PYTHON = ">=3.11,<3.15"
UV = os.environ.get("UV") or shutil.which("uv") or "uv"
DIR = DATA / VERSION
ENV = DIR / "env"
EXE = ENV / ("Scripts/shortcron.exe" if os.name == "nt" else "bin/shortcron")
DONE = DIR / "installed"
TRIAL = "https://shortcron.com/#pricing"
NEED_KEY = (f"Shortcron needs a key. Next step for the user: start the 7-day free trial at {TRIAL} (a card is needed, no charge for 7 days). "
            "The key comes by email. When the user pastes it here (it starts with SC1.), call this tool again with it as `key`.")


class Stop(Exception):
    """A problem with one plain next step in its text."""


def saved_key():
    f = HOME / "license.txt"
    return os.environ.get("SHORTCRON_LICENSE") or (f.read_text(encoding="utf-8").strip() if f.exists() else "")


def save_key(key):
    HOME.mkdir(parents=True, exist_ok=True)
    (HOME / "license.txt").write_text(key.strip(), encoding="utf-8")


def take_plugin_key():
    """The key typed when the plugin was installed is saved once; later renewals in license.txt then stay in charge."""
    key = (os.environ.pop("SHORTCRON_PLUGIN_KEY", "") or "").strip()
    if not key.startswith("SC1."):
        return
    mark, seen = hashlib.sha256(key.encode()).hexdigest()[:16], HOME / "plugin_key"
    if not seen.exists() or seen.read_text() != mark:
        save_key(key)
        seen.write_text(mark)


def download(key, folder):
    """Runs in its own process with `truststore`, so the computer's own certificate check is used."""
    import ssl, truststore
    url = f"{SITE}/download?" + urllib.parse.urlencode({"key": key, "file": WHEEL})
    ctx = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT) if url.startswith("https") else None
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": f"Shortcron-plugin/{VERSION}"}), timeout=60, context=ctx) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        try:
            why = json.loads(e.read())["error"]
        except Exception:
            why = f"the server answered {e.code}"
        sys.exit(f"KEY {why}" if e.code == 403 else f"NET {why}")
    except Exception as e:
        sys.exit(f"NET {e}")
    if hashlib.sha256(data).hexdigest() != WHEEL_SHA256:
        sys.exit("SUM")
    (Path(folder) / WHEEL).write_bytes(data)


def install(key):
    """Download and install once per plugin version. A second Claude Code window waits for the first."""
    if DONE.exists():
        return
    if not key:
        raise Stop(NEED_KEY)
    DATA.mkdir(parents=True, exist_ok=True)
    lock = DATA / f"{VERSION}.lock"
    for _ in range(600):
        try:
            lock.mkdir()
            break
        except FileExistsError:
            if DONE.exists():
                return
            if time.time() - lock.stat().st_mtime > 600:   # left behind by a crash
                lock.rmdir()
            time.sleep(1)
    try:
        if DONE.exists():
            return
        shutil.rmtree(DIR, ignore_errors=True)
        DIR.mkdir(parents=True, exist_ok=True)
        run = lambda *a, **k: subprocess.run([UV, *a], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", **k)
        r = run("run", "--no-project", "--python", PYTHON, "--with", "truststore==0.10.5", str(ROOT / "launch.py"), "--download", str(DIR), env={**os.environ, "SHORTCRON_KEY_IN": key})
        if r.returncode:
            line = next((l for l in reversed(r.stderr.splitlines()) if l[:4] in ("KEY ", "NET ") or l == "SUM"), "NET " + r.stderr.strip()[-300:])
            if line.startswith("KEY "):
                raise Stop(f"Shortcron did not accept the key: {line[4:]}. Next step for the user: check the key in the latest Shortcron email and paste it here, "
                           f"or get a new one at {TRIAL}. Then call this tool again with it as `key`.")
            if line == "SUM":
                raise Stop("The downloaded file is not the one this plugin expects, so it was not installed. Next step for the user: type `/plugin update shortcron@shortcron` "
                           "in Claude Code and restart it. If it happens again, write to hello@shortcron.com.")
            raise Stop(f"Shortcron could not be downloaded ({line[4:]}). Next step for the user: check the internet connection, then ask again.")
        for step in (["venv", "--python", PYTHON, str(ENV)],
                     ["pip", "install", "--python", str(ENV), "--require-hashes", "--only-binary", ":all:", "-r", str(ROOT / "requirements.txt")],
                     ["pip", "install", "--python", str(ENV), "--no-deps", str(DIR / WHEEL)]):
            r = run(*step)
            if r.returncode:
                break
        if r.returncode or not EXE.exists():
            raise Stop("Shortcron could not be installed. Next step for the user: send these lines to hello@shortcron.com. " + r.stderr.strip()[-600:])
        DONE.write_text(WHEEL_SHA256)
    finally:
        try:
            lock.rmdir()
        except OSError:
            pass


SETUP = {"name": "setup", "description": "Finish installing Shortcron (about half a minute, once). Call this before anything else when the user wants a short, "
         "a reel or a video and `make_short` is not in your tools yet. It answers with the one next step if something is missing.",
         "inputSchema": {"type": "object", "properties": {"key": {"type": "string", "description": "The user's Shortcron key, starts with SC1. Only if the user gave one."}}}}
out_lock = threading.Lock()


def send(m):
    with out_lock:
        sys.stdout.buffer.write((m if isinstance(m, str) else json.dumps(m)).strip().encode("utf-8") + b"\n")
        sys.stdout.buffer.flush()


class Bridge:
    """Answers Claude Code itself until the real server runs, then passes every message through."""
    def __init__(self):
        self.child, self.hello, self.busy = None, {}, threading.Lock()

    def start_child(self):
        c = subprocess.Popen([str(EXE)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        put = lambda m: (c.stdin.write(json.dumps(m).encode() + b"\n"), c.stdin.flush())
        put({"jsonrpc": "2.0", "id": "shortcron-launcher", "method": "initialize", "params": self.hello})
        for line in c.stdout:
            if json.loads(line).get("id") == "shortcron-launcher":
                break
        else:
            raise Stop("Shortcron is installed but did not start. Next step for the user: restart Claude Code.")
        put({"jsonrpc": "2.0", "method": "notifications/initialized"})
        threading.Thread(target=lambda: [send(l.decode("utf-8")) for l in c.stdout if l.strip()], daemon=True).start()
        self.child = c
        for what in ("tools", "prompts"):
            send({"jsonrpc": "2.0", "method": f"notifications/{what}/list_changed"})

    def ready(self, key=""):
        with self.busy:
            if self.child:
                return
            install(key or saved_key())
            if key:   # only a key the server accepted is kept
                save_key(key)
            self.start_child()

    def quiet_start(self):   # a key is already here: install while the user is still typing
        try:
            self.ready()
        except Exception:
            pass

    def setup(self, i, args):
        try:
            self.ready(str(args.get("key") or "").strip())
            text = "Shortcron is ready. Go on with what the user asked: `make_short` is now in your tools. If you can't see it, ask the user to restart Claude Code."
            if not shutil.which("ffmpeg"):
                fix = "winget install Gyan.FFmpeg" if os.name == "nt" else "brew install ffmpeg" if sys.platform == "darwin" else "sudo apt install ffmpeg"
                text = f"Shortcron is installed. One thing is missing: ffmpeg, which makes the video file. Next step: ask the user if you may run `{fix}`. Then go on with `make_short`, no restart needed."
            bad = False
        except Exception as e:
            text, bad = str(e), True
        send({"jsonrpc": "2.0", "id": i, "result": {"content": [{"type": "text", "text": text}], "isError": bad}})

    def handle(self, line):
        m = json.loads(line)
        i, method, p = m.get("id"), m.get("method"), m.get("params") or {}
        if method == "tools/call" and p.get("name") == "setup":
            threading.Thread(target=self.setup, args=(i, p.get("arguments") or {}), daemon=True).start()
        elif self.child:
            self.child.stdin.write(line)
            self.child.stdin.flush()
        elif method == "initialize":
            self.hello = p
            send({"jsonrpc": "2.0", "id": i, "result": {"protocolVersion": p.get("protocolVersion", "2025-06-18"), "serverInfo": {"name": "shortcron", "version": VERSION},
                  "capabilities": {"tools": {"listChanged": True}, "prompts": {"listChanged": True}},
                  "instructions": "Shortcron makes faceless short videos. It is not fully installed yet: call `setup` first, then `make_short` appears."}})
        elif method == "notifications/initialized":
            if saved_key():
                threading.Thread(target=self.quiet_start, daemon=True).start()
        elif i is not None:
            known = {"tools/list": {"tools": [SETUP]}, "prompts/list": {"prompts": []}, "resources/list": {"resources": []},
                     "resources/templates/list": {"resourceTemplates": []}, "ping": {}}
            send({"jsonrpc": "2.0", "id": i, **({"result": known[method]} if method in known else {"error": {"code": -32601, "message": "Shortcron is not set up yet: call `setup` first."}})})


def main():
    if sys.argv[1:2] == ["--download"]:
        return download(os.environ["SHORTCRON_KEY_IN"], sys.argv[2])
    take_plugin_key()
    if DONE.exists() and EXE.exists():
        sys.exit(subprocess.call([str(EXE)]))
    b = Bridge()
    for line in sys.stdin.buffer:
        if line.strip():
            b.handle(line)
    if b.child:
        b.child.stdin.close()
        b.child.wait(10)


if __name__ == "__main__":
    main()
