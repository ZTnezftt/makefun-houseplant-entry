import os

LINE = "You water me every time someone visits, so I suppose I'm less a plant than a prop with roots."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
