# One-line recipe entry: the perfect pancakes.
import os

ENTRY = "Whisk flour, baking powder, sugar and salt with buttermilk, egg and melted butter until just lumpy, rest ten minutes, then ladle onto a hot buttered griddle and flip once bubbles pop."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
