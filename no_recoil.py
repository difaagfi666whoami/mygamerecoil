"""
NO-RECOIL SCRIPT v2
- GUI slider panel (tkinter)
- Multi-weapon profiles (hotkey switch)
- Real-time tuning tanpa restart
- Kalibrasi untuk PUBG-like: 800 DPI, ADS 35, VertSens 1.00-1.02

Hotkeys:
  F8    = Toggle ON/OFF
  F1-F4 = Switch weapon profile (Beryl / M416 / AKM / Custom)
  F9    = Save current settings ke profile aktif
  F10   = Exit
"""

import time
import threading
import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from pynput.mouse import Controller, Button
from pynput import keyboard, mouse as pynput_mouse

PROFILES_FILE = "profiles.json"

DEFAULT_PROFILES = {
    "Beryl M762": {
        "vertical_strength": 8,
        "horizontal_strength": 1,
        "tick_rate": 0.010,
        "ramp_up_ticks": 7,
        "decay_ticks": 40,
        "decay_factor": 0.65,
        "max_duration": 4.0,
        "horizontal_pattern": [0, 1, -1, 1, -1, 0, 1, -1, 1, -1],
        "hotkey": "F1",
    },
    "M416": {
        "vertical_strength": 5,
        "horizontal_strength": 1,
        "tick_rate": 0.010,
        "ramp_up_ticks": 5,
        "decay_ticks": 35,
        "decay_factor": 0.70,
        "max_duration": 4.0,
        "horizontal_pattern": [0, 1, 0, -1, 1, -1, 0, 1],
        "hotkey": "F2",
    },
    "AKM": {
        "vertical_strength": 9,
        "horizontal_strength": 2,
        "tick_rate": 0.010,
        "ramp_up_ticks": 8,
        "decay_ticks": 45,
        "decay_factor": 0.60,
        "max_duration": 4.0,
        "horizontal_pattern": [0, 1, -1, 1, -1, 2, -1, 0, -2, 1],
        "hotkey": "F3",
    },
    "Custom": {
        "vertical_strength": 6,
        "horizontal_strength": 0,
        "tick_rate": 0.010,
        "ramp_up_ticks": 5,
        "decay_ticks": 35,
        "decay_factor": 0.70,
        "max_duration": 4.0,
        "horizontal_pattern": [0, 1, -1, 1, -1, 0],
        "hotkey": "F4",
    },
}

mouse_ctrl = Controller()
state = {
    "enabled": False,
    "firing": False,
    "stop": False,
    "active_profile": "Beryl M762",
}
profiles = {}
config = {}


def load_profiles():
    global profiles
    if not os.path.exists(PROFILES_FILE):
        profiles = json.loads(json.dumps(DEFAULT_PROFILES))
        save_profiles()
        print(f"[+] Created default profiles: {PROFILES_FILE}")
    else:
        with open(PROFILES_FILE) as f:
            profiles = json.load(f)
        for name, defs in DEFAULT_PROFILES.items():
            if name not in profiles:
                profiles[name] = defs
        print(f"[+] Loaded profiles: {', '.join(profiles.keys())}")
    set_active_profile(state["active_profile"])


def save_profiles():
    with open(PROFILES_FILE, "w") as f:
        json.dump(profiles, f, indent=4)


def set_active_profile(name):
    global config
    if name not in profiles:
        name = list(profiles.keys())[0]
    state["active_profile"] = name
    config = profiles[name]


def recoil_loop():
    start = time.time()
    pattern = config["horizontal_pattern"]
    pattern_len = len(pattern)
    i = 0
    tick = 0

    while state["firing"] and state["enabled"]:
        if time.time() - start > config["max_duration"]:
            break

        if tick < config["ramp_up_ticks"]:
            factor = (tick + 1) / max(1, config["ramp_up_ticks"])
        elif tick < config["decay_ticks"]:
            factor = 1.0
        else:
            factor = config["decay_factor"]

        dy = int(round(config["vertical_strength"] * factor))
        dx = int(round(pattern[i % pattern_len] * config["horizontal_strength"] * factor))

        if dx or dy:
            mouse_ctrl.move(dx, dy)

        i += 1
        tick += 1
        time.sleep(config["tick_rate"])


def on_mouse_click(x, y, button, pressed):
    if button == Button.left:
        if pressed and state["enabled"]:
            state["firing"] = True
            threading.Thread(target=recoil_loop, daemon=True).start()
        elif not pressed:
            state["firing"] = False


def on_key_press(key):
    try:
        k = key.name if hasattr(key, "name") else None
        if key == keyboard.Key.f8:
            state["enabled"] = not state["enabled"]
            print(f"[{'ON' if state['enabled'] else 'OFF'}] Recoil")
            update_status_label()
        elif key == keyboard.Key.f9:
            profiles[state["active_profile"]] = dict(config)
            save_profiles()
            print(f"[+] Saved profile: {state['active_profile']}")
            update_status_label()
        elif key == keyboard.Key.f10:
            print("[+] Exiting")
            state["stop"] = True
            if root is not None:
                root.after(0, root.destroy)
            return False
        elif key in (keyboard.Key.f1, keyboard.Key.f2, keyboard.Key.f3, keyboard.Key.f4):
            idx = int(k[1]) - 1
            names = list(profiles.keys())
            if idx < len(names):
                set_active_profile(names[idx])
                print(f"[+] Switched to: {state['active_profile']}")
                refresh_gui_from_config()
    except Exception:
        pass


root = None
sliders = {}
status_label = None
profile_var = None
enabled_var = None


def refresh_gui_from_config():
    if root is None:
        return
    for key, (var, scale) in sliders.items():
        if key in config:
            var.set(config[key])
    if profile_var is not None:
        profile_var.set(state["active_profile"])
    update_status_label()


def update_status_label():
    if status_label is None:
        return
    onoff = "ON" if state["enabled"] else "OFF"
    status_label.config(
        text=f"Status: {onoff}   |   Profile: {state['active_profile']}   |   "
             f"V={config['vertical_strength']}  H={config['horizontal_strength']}"
    )


def build_gui():
    global root, status_label, profile_var, enabled_var

    root = tk.Tk()
    root.title("No-Recoil Control Panel")
    root.geometry("460x560")
    root.configure(bg="#1e1e1e")
    root.attributes("-topmost", True)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TFrame", background="#1e1e1e")
    style.configure("TLabel", background="#1e1e1e", foreground="#e0e0e0", font=("Consolas", 10))
    style.configure("Header.TLabel", font=("Consolas", 13, "bold"), foreground="#00ff88")
    style.configure("TCheckbutton", background="#1e1e1e", foreground="#e0e0e0")

    ttk.Label(root, text="NO-RECOIL PANEL", style="Header.TLabel").pack(pady=(12, 4))

    status_label = ttk.Label(root, text="", foreground="#ffcc00")
    status_label.pack(pady=(0, 8))

    frm_top = ttk.Frame(root)
    frm_top.pack(fill="x", padx=15, pady=6)

    ttk.Label(frm_top, text="Profile:").pack(side="left")
    profile_var = tk.StringVar(value=state["active_profile"])
    prof_cb = ttk.Combobox(frm_top, textvariable=profile_var,
                           values=list(profiles.keys()), state="readonly", width=16)
    prof_cb.pack(side="left", padx=6)

    def on_profile_change(event=None):
        set_active_profile(profile_var.get())
        refresh_gui_from_config()

    prof_cb.bind("<<ComboboxSelected>>", on_profile_change)

    enabled_var = tk.BooleanVar(value=state["enabled"])

    def toggle_enabled():
        state["enabled"] = enabled_var.get()
        update_status_label()

    ttk.Checkbutton(frm_top, text="Enabled (F8)", variable=enabled_var,
                    command=toggle_enabled).pack(side="right")

    frm_sliders = ttk.Frame(root)
    frm_sliders.pack(fill="both", expand=True, padx=15, pady=8)

    def add_slider(key, label, from_, to, res, is_int=True):
        row = ttk.Frame(frm_sliders)
        row.pack(fill="x", pady=4)
        ttk.Label(row, text=label, width=22).pack(side="left")
        var = tk.DoubleVar(value=config.get(key, 0))
        val_lbl = ttk.Label(row, text="", width=6)
        val_lbl.pack(side="right")
        precision = max(0, len(f"{res:.10f}".rstrip("0").split(".")[-1]))

        def on_change(v, k=key, lbl=val_lbl, isi=is_int):
            val = round(float(v), precision)
            config[k] = int(val) if isi else val
            lbl.config(text=f"{config[k]}")
            update_status_label()

        scale = tk.Scale(row, variable=var, from_=from_, to=to, resolution=res,
                         orient="horizontal", showvalue=False, length=180,
                         bg="#1e1e1e", fg="#e0e0e0", troughcolor="#333",
                         highlightthickness=0, command=on_change)
        scale.pack(side="left", padx=4)
        sliders[key] = (var, scale)
        on_change(config.get(key, 0))

    add_slider("vertical_strength",   "Vertical Strength",     0, 20,  1, True)
    add_slider("horizontal_strength", "Horizontal Strength",   0, 5,   1, True)
    add_slider("tick_rate",           "Tick Rate (s)",         0.004, 0.03, 0.001, False)
    add_slider("ramp_up_ticks",       "Ramp-up Ticks",         0, 20,  1, True)
    add_slider("decay_ticks",         "Decay Ticks",           10, 100, 1, True)
    add_slider("decay_factor",        "Decay Factor",          0.3, 1.0, 0.05, False)
    add_slider("max_duration",        "Max Duration (s)",      0.5, 8.0, 0.5, False)

    frm_footer = ttk.Frame(root)
    frm_footer.pack(fill="x", padx=15, pady=(4, 12))

    ttk.Label(root, text="F1-Beryl  F2-M416  F3-AKM  F4-Custom  F8-Toggle  F9-Save  F10-Exit",
              foreground="#888").pack(pady=(0, 8))

    def save_current():
        profiles[state["active_profile"]] = dict(config)
        save_profiles()
        messagebox.showinfo("Saved", f"Profile '{state['active_profile']}' saved.")

    ttk.Button(frm_footer, text="Save Profile (F9)", command=save_current).pack(side="left")
    ttk.Button(frm_footer, text="Reset Defaults",
               command=lambda: (set_active_profile("Custom"), refresh_gui_from_config())
               ).pack(side="right")

    refresh_gui_from_config()
    return root


if __name__ == "__main__":
    print("=" * 55)
    print(" NO-RECOIL SCRIPT v2  (PUBG Beryl-calibrated, 800 DPI)")
    print("=" * 55)
    print(" F1-Beryl  F2-M416  F3-AKM  F4-Custom")
    print(" F8-Toggle  F9-Save  F10-Exit")
    print("=" * 55)

    load_profiles()

    kb_listener = keyboard.Listener(on_press=on_key_press)
    kb_listener.daemon = True
    kb_listener.start()

    ms_listener = pynput_mouse.Listener(on_click=on_mouse_click)
    ms_listener.daemon = True
    ms_listener.start()

    root = build_gui()
    root.mainloop()
    print("[+] Shutdown")
