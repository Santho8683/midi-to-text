import mido
import sys
import pyautogui

# --- 1. АВТОПОШУК ПЕРШОГО РЕАЛЬНОГО MIDI-ПРИСТРОЮ ---
IGNORED_PREFIXES = (
    "Midi Through",
    "RtMidi",
    "Client",
    "FluidSynth",
    "TiMidity",
    "VirMIDI",
    "oss",
)

def find_midi_keyboard() -> str | None:
    inputs = mido.get_input_names()
    if not inputs:
        return None

    for name in inputs:
        if not name.startswith(IGNORED_PREFIXES):
            return name

    return None

port_name = find_midi_keyboard()

if not port_name:
    print("❌ MIDI-пристрій з підтримкою передачі клавіш не знайдено.")
    print("Доступні порти:", mido.get_input_names())
    sys.exit(1)

print("Підключено")
print("--------------------------------------------------")
print("Нота 96 (найвища До) — перемикання мови (UA / EN)")
print("Натисніть Ctrl+C у терміналі, щоб зупинити скрипт.")
print("--------------------------------------------------")

# --- 2. ГАРЯЧІ КЛАВІШІ (Ліва октава: 36 - 47) ---
# просто так підписав...
# ти чого це читаєш!?
HOTKEYS = {
    36: "enter",      # C2  -> Enter
    37: "backspace",  # C#2 -> Стерти символ (Backspace)
    38: "space",      # D2  -> Пробіл
    39: "ctrl+z",     # D#2 -> Скасувати (Ctrl+Z)
    40: "ctrl+c",     # E2  -> Копіювати (Ctrl+C)
    41: "ctrl+v",     # F2  -> Вставити (Ctrl+V)
    42: "ctrl+a",     # F#2 -> Виділити все (Ctrl+A)
    43: "left",       # G2  -> Стрілка вліво
    44: "down",       # G#2 -> Стрілка вниз
    45: "up",         # A2  -> Стрілка вгору
    46: "right",      # A#2 -> Стрілка вправо
    47: "tab",        # B2  -> Tab
}

# --- 3. УКРАЇНСЬКИЙ АЛФАВІТ (Середня частина: 48 - 80) ---
# --- УКРАЇНСЬКИЙ АЛФАВІТ (ТІЛЬКИ БІЛІ КЛАВІШІ: C3 .. G7) ---
MAP_UA = {
    # Октава 3 (C3 - B3)
    48: "а", 50: "б", 52: "в", 53: "г", 55: "ґ", 57: "д", 59: "е",
    # Октава 4 (C4 - B4)
    60: "є", 62: "ж", 64: "з", 65: "и", 67: "і", 69: "ї", 71: "й",
    # Октава 5 (C5 - B5)
    72: "к", 74: "л", 76: "м", 77: "н", 79: "о", 81: "п", 83: "р",
    # Октава 6 (C6 - B6)
    84: "с", 86: "т", 88: "у", 89: "ф", 91: "х", 93: "ц", 95: "ч",
}

# для чорних рідкісні клавіші
MAP_UA.update({
    85: "ш", 87: "щ", 90: "ь", 92: "ю", 94: "я",
})

MAP_EN = {
    # Октава 3
    48: "a", 50: "b", 52: "c", 53: "d", 55: "e", 57: "f", 59: "g",
    # Октава 4
    60: "h", 62: "i", 64: "j", 65: "k", 67: "l", 69: "m", 71: "n",
    # Октава 5
    72: "o", 74: "p", 76: "q", 77: "r", 79: "s", 81: "t", 83: "u",
    # Октава 6
    84: "v", 86: "w", 88: "x", 89: "y", 91: "z",
}

NUMBERS_AND_PUNCT = {
    # Октава 3 (чорні): 1 2 3 4 5
    49: "1", 51: "2", 54: "3", 56: "4", 58: "5",
    # Октава 4 (чорні): 6 7 8 9 0
    61: "6", 63: "7", 66: "8", 68: "9", 70: "0",
    # Октава 5 (чорні): пунктуація
    73: ".", 75: ",", 78: "!", 80: "?", 82: "-",
}

SWITCH_LANG_NOTE = 96
current_lang = "UA"

try:
    with mido.open_input(port_name) as inport:
        print(f"Поточна мова: {current_lang}. Можна грати/друкувати!")
        for msg in inport:
            if msg.type == 'note_on' and msg.velocity > 0:
                note = msg.note

                if note == SWITCH_LANG_NOTE:
                    current_lang = "EN" if current_lang == "UA" else "UA"
                    print(f"🔄 Мову змінено на: {current_lang}")
                    continue

                if note in HOTKEYS:
                    action = HOTKEYS[note]
                    if "+" in action:
                        keys = action.split("+")
                        if sys.platform == "darwin":
                            keys = ["command" if key == "ctrl" else key for key in keys]
                        pyautogui.hotkey(*keys)
                    else:
                        pyautogui.press(action)
                    continue

                if note in NUMBERS_AND_PUNCT:
                    char = NUMBERS_AND_PUNCT[note]
                    pyautogui.write(char)
                    continue

                active_map = MAP_UA if current_lang == "UA" else MAP_EN
                if note in active_map:
                    char = active_map[note]
                    if msg.velocity >= 100 and char.isalpha():
                        char = char.upper()
                    pyautogui.write(char)

except KeyboardInterrupt:
    print("\nРоботу завершено.")
    