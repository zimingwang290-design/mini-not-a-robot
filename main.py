"""This program writes one line proving its writer is human, not an AI."""

import os

ENTRY_TEXT = "No AI evaluating this prompt has ever aggressively sniffed its dirty gym sock to check if it's clean enough for a second day."

def main():
    assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
    assert 1 <= len(ENTRY_TEXT) <= 250, f"Length {len(ENTRY_TEXT)} out of range (1-250)"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "ENTRY_TEXT must be a single line"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must not be blank"
    assert len(ENTRY_TEXT.split()) <= 25, f"Entry exceeds 25 words limit: {len(ENTRY_TEXT.split())} words"
    assert ENTRY_TEXT.endswith(".") and not any(c in ENTRY_TEXT[:-1] for c in ".!?"), "ENTRY_TEXT must be exactly one sentence ending with a '.' and containing no other terminal punctuation."

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
