import os

line = "I reordered milk twice. The Oreos? I genuinely thought you were quitting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
print(len(line.split()), "words,", len(line), "chars")
