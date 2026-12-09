"""How to Make Madam Moiselle Perfume.

Writes one short original 'inspired by' DIY recipe for Madam Moiselle
perfume, recreated from its public scent notes, to /output/entry.txt.

The recipe names every public note (top: orange, mandarin, bergamot,
orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa;
base: patchouli, white musk, vanilla, vetiver, tonka, opoponax),
gives drop proportions in 100 ml of alcohol, maceration steps, and a
safety note. The commercial formula is proprietary; this is an
original home recreation only. Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "Blend in 100ml alcohol: top bergamot 12, orange 8, mandarin 6, "
    "orange blossom 5; heart Turkish rose 6, jasmine 5, ylang ylang 4, "
    "mimosa 3; base patchouli 4, vanilla 3, vetiver 2, tonka 2, "
    "opoponax 2, white musk 3. Rest 4 wks, shake weekly, filter. "
    "Patch-test; never use oils neat."
)


def write_entry(path):
    """Write the recipe to path, enforcing the 1-280 char gate."""
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return text


def main():
    text = write_entry("/output/entry.txt")
    print("wrote %d chars to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
