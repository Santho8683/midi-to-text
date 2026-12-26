# midi-to-text

Перетворює ноти MIDI-клавіатури на текст і гарячі клавіші в Windows, macOS і Linux.
Хто хоче може надіслати оновлення для цього коду, я перевірю та випущу патч/оновлення, наприклад:
Мови (російська, китайська, польска і тд)
механіки
і тд
Пошта: ivanovolexandr12@gmail.com

## Особливості

- Автоматично знаходить підключений MIDI-вхід.
- Підтримує українську та англійську розкладки.
- Нота 96 перемикає мову.
- Ліва октава надсилає системні комбінації та гарячі клавіші.

## Вимоги

- Python 3.10 або новішої версії.
- MIDI-клавіатура або MIDI-інтерфейс.
- Пакети `mido`, `python-rtmidi` і `pyautogui`.

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install mido python-rtmidi pyautogui
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install mido python-rtmidi pyautogui
```

На macOS дозвольте терміналу керування комп'ютером у «Системні налаштування → Приватність і безпека → Доступність».

### Linux

Для керування клавіатурою PyAutoGUI потрібне графічне середовище. На Wayland може знадобитися запуск в сеансі X11 або інша реалізація X11-команд.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install mido python-rtmidi pyautogui
```

Якщо Python не має доступу до X11 або веб-серверу дисплея, у дистрибутивах Linux потрібно встановити системні пакети Tkinter та залежності PyAutoGUI за їх документацією.

## Запуск

1. Підключіть MIDI-клавіатуру.
2. Активуйте віртуальне середовище для вашої ОС.
3. Запустіть скрипт:

```bash
python midi-to-text.py
```

4. Натисніть `Ctrl+C` у терміналі для зупинки.

## Нотний контроль

- Нота 96 перемикає режим між українською та англійською.
- Ноти 36–47: Enter, Backspace, пробіл, Скасувати/Копіювати/Вставити/Виділити все, стрілки та Tab.
- На macOS комбінації Ctrl автоматично замінюються на Command.
- Середні білі клавіші набирають літери, а чорні — цифри та пунктуацію.
