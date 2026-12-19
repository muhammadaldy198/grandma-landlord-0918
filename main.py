from pathlib import Path

# Grandma one-liner, irreversible-commitment mechanism. Grandma
# has already promised the landlord a marriage, so the rent is
# family now and the victim cannot undo it without a wedding or
# an eviction. Actor Grandma, victim grandchild, consequence
# lands in the last clause before the sign-off, unlike the
# church-ladies prayer line or the must-be-nice comment, which
# only embarrass; this one changes his legal and housing status.
LINE = (
    "Your landlord called. I told him you're marrying his "
    "daughter, so rent is family now. Love, Grandma"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if not LINE.endswith("Love, Grandma"):
        raise ValueError("sign-off is the format")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
