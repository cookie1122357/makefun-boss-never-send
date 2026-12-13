import os

LINE = (
    "Your 2 a.m. 'quick question' ping is why "
    "final_v7_REAL exists."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
