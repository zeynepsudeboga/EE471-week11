import sys
from pathlib import Path

version = sys.argv[1]
Path("VERSION").write_text(version + "\n")
print(f"VERSION updated to {version}")
