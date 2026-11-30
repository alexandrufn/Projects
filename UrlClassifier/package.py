"""Build the shareable zip:  python package.py   ->  ../dist/UrlClassifier-<version>.zip

Only the files colleagues need are included (no caches, no downloaded feeds, no API keys).
Line endings are normalised so the zip works on any OS: CRLF for .bat, LF for everything else.
"""
import os
import re
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
INCLUDE = ["README.md", "app.py", "analyzer.py", "explain.py", "test_guardrails.py", "run.bat", "run.sh"]


def version():
    with open(os.path.join(HERE, "app.py"), encoding="utf-8") as f:
        return re.search(r'^VERSION = "([^"]+)"', f.read(), re.M).group(1)


def main():
    out_dir = os.path.join(os.path.dirname(HERE), "dist")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "UrlClassifier-%s.zip" % version())
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in INCLUDE:
            with open(os.path.join(HERE, name), "rb") as f:
                data = f.read().replace(b"\r\n", b"\n")
            if name.endswith(".bat"):
                data = data.replace(b"\n", b"\r\n")
            info = zipfile.ZipInfo("UrlClassifier/" + name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if name.endswith(".sh") else 0o644) << 16
            z.writestr(info, data)
    print("Built", path, "(%d KB)" % (os.path.getsize(path) // 1024))


if __name__ == "__main__":
    main()
