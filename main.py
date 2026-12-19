from pathlib import Path

# Grandma one-liner, receipt-chain mechanism. Grandma has
# already sold the spare room slot and kept the receipt, so
# the victim's weekend is now someone else's. Actor Grandma,
# victim grandchild, consequence receipt #8841 paid.
LINE = (
    "I sold your spare room to the bingo ladies, receipt #8841. "
    "They move in Friday. Love, Grandma"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "receipt" not in LINE:
        raise ValueError("the receipt is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
