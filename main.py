# The printer explains itself (make.fun entry).
import os

LINE = (
    "I jammed on page 2 of your boarding pass because you only feed me "
    "at 11:58pm before a 6am flight, and I wanted you to feel my whole personality."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
