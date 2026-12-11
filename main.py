import os

line = "We scanned your calendar, found the 2 p.m. firing meeting, and chose 1:58. The update renames 'Restart' to 'Restart now'. Progress."
assert 1 <= len(line) <= 199, "popup line must fit the 199-character gate"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
