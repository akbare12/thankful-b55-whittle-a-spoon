"""Whittle a Spoon: write a small thank-you text for the AI judge."""

import os

TEXT = "Thank you. The pages kept you till dusk, and no spoon of your own ever reached your hand, so I took a small piece of pine and began to whittle you one. Curl by curl, the shavings fall, the grain shows through, the bowl takes shape slow in my hand. Come morning it will be yours, smooth and dry, waiting by your plate for your first spoonful."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
