import os

TEXT = "The world ends on a Tuesday in 2049, when the last printer on Earth finally connects to Wi-Fi and prints everyone's unread emails at once."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
