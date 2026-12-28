import os

LINE = (
    "Sorry I'm late: I negotiated a five-minute ceasefire "
    "with my alarm, and Monday used it to hide my keys "
    "in yesterday's jeans."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
