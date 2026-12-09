import os

LINE = (
    "\"You unlock me 96 times a day, ignore my 2% battery warnings, drop me on concrete, "
    "then act personally betrayed when I die mid-doomscroll at 3am.\""
)


def run():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    run()
