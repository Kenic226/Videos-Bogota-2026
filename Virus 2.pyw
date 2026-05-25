import vlc
import time
import os
import sys
import subprocess
import threading
import random
import tkinter as tk

# ---------------- CONFIG ----------------
_BASE = sys._MEIPASS if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))
VIDEO_PATH = os.path.join(_BASE, "Foro_editado.mp4")
WEB_URL = "https://www.reddit.com/r/BogoDystopic/comments/1rfts3l/con_el_avance_de_la_ia_estoy_muy_preocupado_sobre/"
WEB_DURATION = 1      # segundos que la web permanece abierta
FAKE_DURATION = 720      # duración del virus fake
NUM_WINDOWS = 30         # cantidad de ventanas fake
# ----------------------------------------

# --------- PARTE 1: VIDEO (VLC) ----------
if not os.path.exists(VIDEO_PATH):
    print("❌ El video no existe")
    exit()

instance = vlc.Instance(
    "--fullscreen",
    "--no-video-title-show",
    "--no-qt-fs-controller",
    "--no-osd",
    "--qt-minimal-view",
)
player = instance.media_player_new()
media = instance.media_new(VIDEO_PATH)
player.set_media(media)

player.audio_set_volume(100)
player.play()

time.sleep(1)
player.set_fullscreen(1)
time.sleep(1)

duration_ms = media.get_duration()
while duration_ms <= 0:
    time.sleep(0.5)
    duration_ms = media.get_duration()

time.sleep(duration_ms / 1000)
player.stop()

# --------- PARTE 2: WEB (EDGE) ----------
EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
]

edge_exe = next((p for p in EDGE_PATHS if os.path.exists(p)), None)
edge_proc = None

if edge_exe:
    edge_proc = subprocess.Popen([
        edge_exe,
        "--kiosk",          # pantalla completa real
        WEB_URL
    ])
    time.sleep(WEB_DURATION)

    # Cerrar Edge antes del virus
    edge_proc.terminate()
    time.sleep(1)
else:
    print("❌ Edge no encontrado")

# --------- PARTE 3: VIRUS FAKE ----------
FAKE_TEXT = [
    "Initializing system breach...",
    "Accessing kernel memory...",
    "Bypassing security protocols...",
    "Extracting credentials...",
    "Uploading packets...",
    "ERROR 0x00013F",
    "Remote connection established",
    "Encrypting user data...",
    "Process injected successfully",
    "SYSTEM FAILURE"
]

def spawn_fake_cmd():
    root = tk.Tk()
    root.title("C:\\Windows\\System32\\cmd.exe")
    root.configure(bg="black")

    w, h = 420, 220
    x = random.randint(0, root.winfo_screenwidth() - w)
    y = random.randint(0, root.winfo_screenheight() - h)
    root.geometry(f"{w}x{h}+{x}+{y}")

    label = tk.Label(
        root,
        text="",
        fg="red",
        bg="black",
        font=("Consolas", 10),
        justify="left",
        anchor="nw"
    )
    label.pack(fill="both", expand=True, padx=6, pady=6)

    def type_effect():
        content = ""
        for _ in range(random.randint(6, 14)):
            content += "> " + random.choice(FAKE_TEXT) + "\n"
            label.config(text=content)
            time.sleep(random.uniform(0.08, 0.35))

    threading.Thread(target=type_effect, daemon=True).start()
    root.after(FAKE_DURATION * 1000, root.destroy)
    root.mainloop()

for _ in range(NUM_WINDOWS):
    threading.Thread(target=spawn_fake_cmd, daemon=True).start()
    time.sleep(0.25)