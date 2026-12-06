"""Package app source for the dashboard's download button."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "downloads" / "BMW_App_Source.zip"
names = (
    "app.py", "seed_db.py", "schema.sql", "requirements.txt", "Dockerfile",
    ".dockerignore", "README.md", "how_to_run.doc", "START_WINDOWS.cmd",
    "make_source_zip.py", "Procfile", "render.yaml", "wsgi_pythonanywhere.py",
)
DEST.parent.mkdir(exist_ok=True)
with ZipFile(DEST, "w", ZIP_DEFLATED) as archive:
    for name in names:
        archive.write(ROOT / name, name)
    for directory in ("data", "static", "templates", "tests"):
        for path in sorted((ROOT / directory).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, path.relative_to(ROOT))
