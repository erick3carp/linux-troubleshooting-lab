from pathlib import Path
from datetime import datetime
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config" / "app.conf"
LOG_FILE = BASE_DIR / "logs" / "app.log"


def main():
    try:
        print("[INFO] Reading application configuration")

        config = {}

        with CONFIG_FILE.open("r") as file:
            for line in file:
                if "=" in line:
                    key, value = line.strip().split("=", 1)
                    config[key] = value

        print(f"Application: {config['APP_NAME']}")
        print(f"Environment: {config['ENVIRONMENT']}")
        print(f"Log level: {config['LOG_LEVEL']}")

        print("[INFO] Writing application log")

        timestamp = datetime.now().isoformat(timespec="seconds")

        with LOG_FILE.open("a") as file:
            file.write(f"{timestamp} Application started successfully\n")

        print("[SUCCESS] Application completed successfully")
        return 0

    except (OSError, KeyError) as error:
        print(f"[ERROR] {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
