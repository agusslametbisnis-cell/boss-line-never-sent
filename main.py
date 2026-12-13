import os

LINE = "Boss, congrats presenting my spreadsheet to the board: you read my tiny red F47 note, 'DON'T mention Q3 is shaky,' out loud — then paused for applause for 'your strategy.'"

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
