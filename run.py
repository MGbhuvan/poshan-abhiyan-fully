import threading
import uvicorn
import webbrowser
from app.config import PORT


def open_site():
    webbrowser.open(f"http://localhost:{PORT}/intro.html")


if __name__ == "__main__":
    threading.Timer(1.2, open_site).start()
    uvicorn.run("app.main:app", host="0.0.0.0", port=PORT, reload=False)
