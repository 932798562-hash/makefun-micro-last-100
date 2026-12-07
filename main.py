# What You'd Do With Your Last $100 - make.fun entry
# Program/v1 harness: this program writes the entry line to /output/entry.txt.
import os

LINE = (
    "I'd buy a secondhand bike: it turns my last $100 into free transport, "
    "a delivery job by Friday, and rent money by the end of the month."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
