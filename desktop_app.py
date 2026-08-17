import threading
import subprocess
import sys
import os
import time
import webview

def start_backend():
    """Start the FastAPI backend using uvicorn.
    Assumes the virtual environment / dependencies are already installed.
    """
    # Using the current Python interpreter to run uvicorn as a module
    subprocess.run([sys.executable, "-m", "uvicorn", "backend.app:app", "--host", "127.0.0.1", "--port", "8000"], check=True)

def start_frontend():
    """Start the React development server.
    This runs `npm run dev` inside the frontend directory.
    """
    cwd = os.path.join(os.path.dirname(__file__), "frontend")
    # Ensure we are using the right node executable; rely on PATH
    subprocess.run(["npm", "run", "dev"], cwd=cwd, check=True)

if __name__ == "__main__":
    # Launch backend in a daemon thread so it does not block the main thread.
    backend_thread = threading.Thread(target=start_backend, daemon=True)
    backend_thread.start()

    # Give the backend a moment to start up before opening the GUI.
    time.sleep(2)

    # Open a native window that loads the frontend (dev server).
    # When you are ready for a production build, replace the URL with the path to the built `index.html`.
    webview.create_window("Realistic Quiz Platform", "http://127.0.0.1:3000", width=1200, height=800)
    webview.start()
