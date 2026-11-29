import json, subprocess, sys, os
O = os.path.expanduser("~/workspace/tools/openshot/squashfs-root/AppRun")
env = dict(os.environ, QT_QPA_PLATFORM="offscreen", XDG_RUNTIME_DIR="/tmp/runtime")
def run(args, timeout=120):
    p = subprocess.run([O, "--cli"] + args, capture_output=True, text=True, timeout=timeout, env=env)
    print("CMD:", " ".join(args), "EXIT:", p.returncode)
    print((p.stdout or "")[:2000])
    if p.stderr: print("STDERR:", p.stderr[:1000])
    return p
def jout(p):
    try:
        return json.loads(p.stdout)
    except Exception:
        return None
p = run(["session", "start"])
d = jout(p)
sid = None
if isinstance(d, dict):
    r = d.get("result") or d
    sid = r.get("session_id") or r.get("session") or r.get("id")
print("SESSION_ID:", sid)
if not sid:
    sys.exit("no session id")
env["OPENSHOT_SESSION"] = sid
# import file (session passed via env? also try --session)
p = run(["--session", sid, "file", "import", os.path.expanduser("~/workspace/tools/test/test.mp4")])
d = jout(p)
fid = None
if isinstance(d, dict):
    r2 = d.get("result") or d
    fid = (r2.get("data") or {}).get("id") or r2.get("file_id") or r2.get("id")
print("FILE_ID:", fid, "RAW:", (p.stdout or "")[:500])
if not fid:
    sys.exit("no file id")
p = run(["--session", sid, "clip", "add", str(fid), "--layer", "1000000", "--position", "0", "--start", "0", "--end", "3"])
print("CLIP RAW:", (p.stdout or "")[:500])
out = os.path.expanduser("~/workspace/tools/test/openshot-out/export.mp4")
p = run(["--session", sid, "export", "start", out, "--wait"], timeout=180)
print("EXPORT DONE, exists:", os.path.exists(out), os.path.getsize(out) if os.path.exists(out) else 0)
