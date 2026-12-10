import ctypes, json, os, sys, time

X_MIN, X_MAX = 218, 617
Y_BRIGHTNESS, Y_TEMP = 172, 96
X_PAUSE, Y_PAUSE = 248, 320
X_CUSTOM, Y_CUSTOM = 579, 364

WM_LBUTTONDOWN, WM_LBUTTONUP, MK_LBUTTON = 0x0201, 0x0202, 0x0001
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"brightness": 100, "temperature": 6500, "paused": False}

def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f)

def send_click(x: int, y: int, clamp_slider: bool = True):
    u32 = ctypes.windll.user32
    hwnd = u32.FindWindowW("SOUIHOST", "CareUEyes")
    if not hwnd:
        return False
    if clamp_slider:
        x = max(X_MIN, min(X_MAX, int(x)))
    else:
        x = int(x)
    lparam = (int(y) << 16) | (x & 0xFFFF)
    u32.PostMessageW(hwnd, WM_LBUTTONDOWN, MK_LBUTTON, lparam)
    time.sleep(0.02)
    u32.PostMessageW(hwnd, WM_LBUTTONUP, 0, lparam)
    return True

def apply_brightness(val: int):
    send_click(X_MIN + ((val - 10) / 90.0) * (X_MAX - X_MIN), Y_BRIGHTNESS, True)

def apply_temperature(val: int):
    send_click(X_MIN + ((val - 1200) / (6500 - 1200)) * (X_MAX - X_MIN), Y_TEMP, True)

def main():
    if len(sys.argv) < 3:
        return
    mode, action = sys.argv[1], sys.argv[2]
    ticks = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    state = load_state()

    if mode == "brightness":
        val = state.get("brightness", 100)
        if action == "rotate": val = max(10, min(100, val + ticks * 5))
        elif action == "reset": val = 100
        if action in ("rotate", "reset"):
            apply_brightness(val)
            state["brightness"] = val
            state["paused"] = False
            save_state(state)
        print(f"{val}%")

    elif mode == "temperature":
        val = state.get("temperature", 6500)
        if action == "rotate": val = max(1200, min(6500, val + ticks * 200))
        elif action == "reset": val = 6500
        if action in ("rotate", "reset"):
            apply_temperature(val)
            state["temperature"] = val
            state["paused"] = False
            save_state(state)
        print(f"{val}K")

    elif mode == "sync":
        b_val = state.get("brightness", 100)
        t_val = state.get("temperature", 6500)
        paused = state.get("paused", False)

        if action == "reset":
            if not paused:
                send_click(X_PAUSE, Y_PAUSE, False)
                state["paused"] = True
                save_state(state)
                print("PAUSED")
            else:
                send_click(X_CUSTOM, Y_CUSTOM, False)
                state["paused"] = False
                save_state(state)
                print(f"{b_val}%\n{t_val}K")
            return

        if action == "rotate":
            b_val = max(10, min(100, b_val + ticks * 5))
            t_val = max(1200, min(6500, t_val + ticks * 250))
            apply_brightness(b_val)
            time.sleep(0.03)
            apply_temperature(t_val)
            state["brightness"] = b_val
            state["temperature"] = t_val
            state["paused"] = False
            save_state(state)

        if state.get("paused", False):
            print("PAUSED")
        else:
            print(f"{b_val}%\n{t_val}K")

if __name__ == "__main__":
    main()