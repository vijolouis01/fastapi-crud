"""Command-line server helpers."""

import argparse
import subprocess
import sys


def dev() -> None:
    """Start the FastAPI development server."""
    subprocess.run(
        [sys.executable, "-m", "fastapi", "dev", "main.py"],
        check=True,
    )


def pro() -> None:
    """Start the Uvicorn production server."""
    subprocess.run(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"],
        check=True,
    )


def main() -> None:
    """Provide a direct Python entry point."""
    parser = argparse.ArgumentParser(description="Run the FastAPI CRUD server")
    parser.add_argument("mode", nargs="?", choices=("dev", "pro"), default="dev")
    args = parser.parse_args()
    dev() if args.mode == "dev" else pro()


if __name__ == "__main__":
    main()
