import os
LINE = "Sorry I'm late — my cat has been asleep in my shoes for 20 minutes, warming them and staring me down, and legally that makes them hers now."
def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
