import os

ENTRY = (
    "3:09 AM: Checkout is down. Data is safe, cause found. "
    "The engineer fixing it also shipped it: motivation high, sleep low. Next update 3:40."
)

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
