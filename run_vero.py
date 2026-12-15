"""PyInstaller entry point: runs VERO and logs startup failures."""

import sys
import traceback


def main():
    if "--selftest" in sys.argv:
        from app import models
        from app.hardware import detect
        detect()
        return 0 if all(models.is_ready(m) for m in models.CATALOG) else 2
    try:
        from app.main import main as run
        return run()
    except Exception:
        from app.paths import user_dir
        try:
            (user_dir() / "startup-error.log").write_text(
                traceback.format_exc(), encoding="utf-8")
        except OSError:
            pass
        raise


if __name__ == "__main__":
    sys.exit(main())
