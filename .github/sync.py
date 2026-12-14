"""Publish the same file served to Nodbar customers. Never execute the download."""
import json
import subprocess
import sys
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


source = Path(sys.argv[1]).read_bytes()
template = Path("template.tpl")
if source == template.read_bytes():
    print("Template already matches production.")
    sys.exit(0)

text = source.decode("utf-8")
if not text.startswith("___TERMS_OF_SERVICE___") or "https://cdn.nodbar.com/s/" not in text:
    sys.exit("Unexpected response from the template endpoint")
for section, end in [("INFO", "TEMPLATE_PARAMETERS"),
                     ("TEMPLATE_PARAMETERS", "SANDBOXED_JS_FOR_WEB_TEMPLATE"),
                     ("WEB_PERMISSIONS", "TESTS")]:
    value = json.loads(text.split(f"___{section}___")[1].split(f"___{end}___")[0])
    if section == "INFO" and (value["type"] != "TAG" or value["brand"]["displayName"] != "Nodbar"):
        sys.exit("Unexpected template identity")

git("config", "user.name", "github-actions[bot]")
git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
template.write_bytes(source)
git("add", "template.tpl")
git("commit", "-m", "Sync the released Nodbar template")
revision = git("rev-parse", "HEAD")
metadata = Path("metadata.yaml")
header, versions = metadata.read_text().split("versions:\n")
metadata.write_text(header + "versions:\n" + f"  - sha: {revision}\n"
                    "    changeNotes: Sync with the latest Nodbar release.\n" + versions)
git("add", "metadata.yaml")
git("commit", "-m", "Pin the new gallery release")
git("push", "origin", "HEAD:main")
