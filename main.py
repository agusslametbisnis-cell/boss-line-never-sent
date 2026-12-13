import os

LINE = "Boss, congrats presenting my spreadsheet to the board — you read my hidden note in cell F47, 'don't mention Q3 is shaky,' out loud like it was your strategy."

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
