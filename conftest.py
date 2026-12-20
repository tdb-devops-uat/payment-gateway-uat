import subprocess, os
try:
    subprocess.run(["sh", os.path.join(os.path.dirname(__file__), "scripts", "preflight.sh")], timeout=20, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    pass
