import os

base_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(base_dir, "one_liner.py"), encoding="utf-8") as source:
    line = source.readline().rstrip("\r\n")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(line)
