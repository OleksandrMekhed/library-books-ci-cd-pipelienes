import sys

from app.db import check_connection
from app.menu import run_menu


def main() -> int:
    ok, details = check_connection()
    if not ok:
        print(f"[check] Database: NOT connected ({details})", file=sys.stderr)
        print("[check] App: cannot work without the database", file=sys.stderr)
        return 1
    print(f"[check] Database: connected ({details})")
    run_menu()
    return 0


if __name__ == "__main__":
    sys.exit(main())
