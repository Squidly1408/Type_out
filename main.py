import time
import pyautogui

INPUT_FILE = "words.txt"

# Read file contents
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    content = f.read()

# Split on commas and remove whitespace
words = [word.strip() for word in content.split(",") if word.strip()]

# Join with spaces
output = " ".join(words)

print("Will type:")
print(output)

# Gives you time to click into the target window
print("\nStarting in 5 seconds...")
time.sleep(5)

# Type it out
pyautogui.write(output, interval=0.05)
print("Done!")
