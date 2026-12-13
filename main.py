import os

LINE = (
    "Congrats: your 2 a.m. 'quick question' ping turned final_v7 into "
    "final_v7_REAL_FINAL, and somehow I'm the one who lacks urgency."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
