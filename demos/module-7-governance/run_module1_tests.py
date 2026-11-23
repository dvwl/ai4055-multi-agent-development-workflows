from pathlib import Path
import subprocess
import sys


def main() -> int:
    module_root = Path(__file__).resolve().parents[1] / "module-1-python"
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=module_root,
        check=False,
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
