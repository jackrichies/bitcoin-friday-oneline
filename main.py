import os

LINE = (
    "BTC closes Friday, Dec 18 at $48,940: the Dec 9 Fed hike flushed "
    "leverage to $46,693, so quarterly options-expiry hedging that day "
    "pulls spot toward $49,000."
)

assert 1 <= len(LINE) <= 160, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
