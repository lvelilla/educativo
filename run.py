"""
Start the program and open it in the web browser.

Usage (from the folder that contains this file):
    python run.py                 # Spanish interface, http://127.0.0.1:8050
    python run.py --lang en       # English interface
    python run.py --port 8060     # another port, if 8050 is busy
"""

import argparse
import threading
import webbrowser

from educativo import i18n
from educativo.app import create_app


def main():
    parser = argparse.ArgumentParser(description="Interactive radio-astronomy teaching modules.")
    parser.add_argument("--lang", choices=i18n.SUPPORTED, default="es",
                        help="interface language (default: es)")
    parser.add_argument("--port", type=int, default=8050,
                        help="local port of the web server (default: 8050)")
    parser.add_argument("--no-browser", action="store_true",
                        help="do not open the web browser automatically")
    args = parser.parse_args()

    i18n.set_language(args.lang)
    app = create_app()

    url = f"http://127.0.0.1:{args.port}"
    print(f"educativo running at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        # Open the browser one second later, when the server is already up.
        threading.Timer(1.0, webbrowser.open, args=[url]).start()

    # 127.0.0.1: the page is only reachable from this computer.
    app.run(host="127.0.0.1", port=args.port, debug=False)


if __name__ == "__main__":
    main()
