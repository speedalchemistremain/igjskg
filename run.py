# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Launch the Scanline web app.

Run with: python run.py
Serves the API and static frontend on http://127.0.0.1:8000

Accepts the same flags as the installed `scanline` command, so
`python run.py --port 9000` works from a checkout. See scanline/cli.py.
"""

from scanline.cli import main

if __name__ == "__main__":
    main()
