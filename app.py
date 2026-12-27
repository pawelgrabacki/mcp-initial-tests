"""A window with nothing in it but a background colour.

Run it with:  uv run app.py
"""

import socket
import tkinter as tk

HOST, PORT = "127.0.0.1", 8765  # reachable from this machine only

window = None  # created in main()


# --- The colour functions -------------------------------------------------

def set_ocean():
    window.configure(bg="#1B6CA8")


def set_forest():
    window.configure(bg="#2E7D4F")


def set_sunset():
    window.configure(bg="#F2784B")


def set_midnight():
    window.configure(bg="#1A1B3A")


# The only functions that can be called from outside the app.
COMMANDS = {
    "ocean": set_ocean,
    "forest": set_forest,
    "sunset": set_sunset,
    "midnight": set_midnight,
}


# --- Listening for commands -----------------------------------------------

def check_for_command(listener):
    """Handle one waiting command, if any, then check again in 50 ms."""
    try:
        connection, _ = listener.accept()
    except BlockingIOError:
        pass  # nobody is calling
    else:
        with connection:
            connection.settimeout(1)
            try:
                name = connection.recv(100).decode().strip()
                if name in COMMANDS:
                    COMMANDS[name]()
                    reply = f"Background is now {name} ({window['bg']})"
                else:
                    reply = f"Unknown command: {name}"
                connection.sendall(reply.encode())
            except (OSError, UnicodeDecodeError):
                pass  # bad or dropped connection: keep the window running
    window.after(50, check_for_command, listener)


def main():
    global window
    with socket.create_server((HOST, PORT)) as listener:
        listener.setblocking(False)
        window = tk.Tk()
        window.title("Colour window")
        window.geometry("500x350")
        set_ocean()
        check_for_command(listener)
        window.mainloop()


if __name__ == "__main__":
    main()
