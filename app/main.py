import sys
import os

from app.db import check_connection


def main() -> int:
    ok, details = check_connection()
    if not ok:
        print(f"[check] Database: NOT connected ({details})", file=sys.stderr)
        print("[check] App: cannot work without the database")
        return 1
    print(f"[check] Database: connected ({details})", file=sys.stderr)
    print("[check] App: connected and ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
