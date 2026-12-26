# midi-to-text

Перетворює ноти MIDI-клавіатури на текст і гарячі клавіші в середовищі Linux/X11.

## Особливості

- Автоматично знаходить підключений MIDI-вхід.
- Підтримує українську та англійську розкладки.
- Нота 96 перемикає мову.
- Ліва октава надсилає системні комбінації через `xdotool`.
- Працює в X11; Wayland не підтримується скриптом.

## Вимоги

- Linux з X11.
- Python 3.10 або новішої версії.
- Пакети ALSA/JACK для доступу до MIDI-пристрою.
- `mido` з бекендом `python-rtmidi`.
- `xdotool`.

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv xdotool libasound2-dev libjack-jackd2-dev
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install mido python-rtmidi
```

Перевірте доступні MIDI-пристрої:

```bash
aconnect -l
```

## Запуск

1. Підключіть MIDI-клавіатуру.
2. Активуйте віртуальне середовище:

```bash
source .venv/bin/activate
```

3. Запустіть скрипт:

```bash
python midi-to-text.py
```

4. Натисніть `Ctrl+C` у терміналі для зупинки.

## Нотний контроль

- Нота 96 перемикає режим між українською та англійською.
- Ноти 36–47: Enter, Backspace, пробіл, Скасувати/Копіювати/Вставити/Виділити все, стрілки та Tab.
- Середні білі клавіші набирають літери, а чорні — цифри та пунктуацію.
