# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "I typed 'I miss you' at 2 a.m., deleted it, and sent a meme instead, which is basically the same thing with worse lighting."
assert 1 <= len(ENTRY) <= 200

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# Revision alpha for makefun-unsent-text.
# Revision beta for makefun-unsent-text.
