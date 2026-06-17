# Type Out

A small Python utility that reads a comma-separated list of words from a file and automatically types them out into any active window using keyboard simulation.

## What it does

1. Reads `words.txt`, which contains a comma-separated list of words
2. Strips whitespace, joins them with spaces, and previews the output in the terminal
3. Waits 5 seconds so you can click into the target window
4. Types the words out with a short delay between keystrokes

## Usage

1. Edit `words.txt` with your comma-separated words
2. Run the script:
   ```bash
   python main.py
   ```
3. Within 5 seconds, click into the window where you want the text typed
4. The script types the words automatically

## Requirements

- Python 3
- [pyautogui](https://pyautogui.readthedocs.io/)

Install the dependency:
```bash
pip install pyautogui
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `INPUT_FILE` | `words.txt` | Path to the word list file |
| `interval` | `0.05` | Seconds between each keystroke |

The 5-second countdown delay is hardcoded in `main.py` and can be adjusted by changing the `time.sleep(5)` call.
