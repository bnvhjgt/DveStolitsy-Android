"""CI signing setup. Never silently issue a new signing identity."""
import base64
import os
from pathlib import Path
import subprocess

blob=os.environ.get("DV_SIGN_P12_BASE64","").strip()
password=os.environ.get("DV_SIGN_PASSWORD","")
if not blob or not password:
    raise SystemExit(
        "SIGNING_NOT_CONFIGURED: configure repository Actions secrets "
        "DV_SIGN_P12_BASE64 and DV_SIGN_PASSWORD. "
        "Do not publish a randomly re-signed APK as an update."
    )
root=Path("/tmp/twocapitals-signing")
root.mkdir(mode=0o700,parents=True,exist_ok=True)
root.chmod(0o700)
key=root/"travel.p12"
token=root/"travel.pass"
try:
    key.write_bytes(base64.b64decode(blob,validate=True))
except Exception as e:
    raise SystemExit("SIGNING_KEY_INVALID_BASE64") from e
token.write_text(password,encoding="utf-8")
key.chmod(0o600)
token.chmod(0o600)
subprocess.run([
    "keytool","-list","-keystore",str(key),"-storetype","PKCS12",
    "-storepass:file",str(token),"-alias","travel"
],check=True,stdout=subprocess.DEVNULL)
print("SIGNING_IDENTITY_LOADED: stable PKCS12 key validated (certificate not printed)")
print("DV_SIGN_DIR="+str(root))
