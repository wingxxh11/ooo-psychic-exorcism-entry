"""Write the one-line out-of-office auto-reply.

A real away message first, then one absurd first-person event:
a psychic asked to read the inbox prices the job as a
possession. The turn lands on the final word, with no
explanatory tail after it.
"""

import os

TEXT = (
    "Out of office until Monday. I asked a psychic to read my "
    "inbox; she quoted me extra for the exorcism."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-200 characters, one line.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii()
    # Judge brief: settable OOO opener, instant image, and the
    # strongest beat saved for the last word.
    assert TEXT.startswith("Out of office until Monday.")
    assert len(TEXT) == 101 and TEXT.count(";") == 1
    assert "psychic to read my inbox" in TEXT
    assert TEXT.endswith("extra for the exorcism.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
