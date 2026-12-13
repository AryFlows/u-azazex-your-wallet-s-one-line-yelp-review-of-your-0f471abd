import os

ENTRY = (
    "★★☆☆☆ Nine years in his back pocket, still flinching at checkout: "
    "a $34 'Forest Rain' candle, a meditation app opened once in March, "
    "tips like rent isn't due — sweet man, terrible forecast."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
