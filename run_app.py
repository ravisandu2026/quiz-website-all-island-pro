import os
import sys
import time
import threading
import webbrowser
import uvicorn

# Ensure backend directory is in python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from backend.app import app
import subprocess
import time

def start_backend():
    """Runs FastAPI backend server on localhost:8000"""
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")

def main():
    print("=" * 60)
    print("[*] Launching QuizVerse Python GUI Software...")
    print("=" * 60)

    # 1. Start backend server in a background thread
    server_thread = threading.Thread(target=start_backend, daemon=True)
    server_thread.start()

    # No need to start a dev server – static files are served by FastAPI after `npm run build`
    # Wait a moment for the backend to be ready
    time.sleep(2)
    url = "http://127.0.0.1:8000"

    # 2. Try launching PyWebView Native GUI Window
    gui_launched = False
    try:
        import webview
        print("Creating PyWebView Native Desktop Application Window...")
        window = webview.create_window(
            title="QuizVerse - Interactive Python Quiz Platform",
            url=url,
            width=1280,
            height=850,
            resizable=True,
            min_size=(900, 600)
        )
        gui_launched = True
        webview.start()
    except Exception as e:
        print(f"[Notice] PyWebView GUI mode failed or not installed ({e}).")

    # 3. Fallback to Web Browser if PyWebView is unavailable or closed
    if not gui_launched:
        print(f"Opening QuizVerse in default browser: {url}")
        webbrowser.open(url)
        # Keep main thread alive while backend thread runs
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nShutting down QuizVerse...")

if __name__ == "__main__":
    main()
