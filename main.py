import os

LINE = "Complaint #2,000: zero thanks, one mysterious stain, and you blamed it on the cat we don't have."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip())

if __name__ == "__main__":
    main()
