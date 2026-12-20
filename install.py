"""Copy the self-contained skill to one explicit project, without replacing files."""
from pathlib import Path
import shutil
import sys

if len(sys.argv) != 2:
    sys.exit("usage: python install.py PROJECT_DIRECTORY")
project = Path(sys.argv[1]).resolve(strict=True)
if not project.is_dir():
    sys.exit("expected a project directory")
dest = project / ".agents" / "skills" / "wek486-mode"
if not dest.resolve().is_relative_to(project) or dest.exists() or dest.is_symlink():
    sys.exit("destination exists or leaves project, refused")
shutil.copytree(Path(__file__).resolve().parent / "skills" / dest.name, dest,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
print(dest)
