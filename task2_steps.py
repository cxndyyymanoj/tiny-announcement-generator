"""Run the six START-HERE steps of Task 2 and print the results.

Usage (from the repository folder):
    python task2_steps.py
"""
import random
from collections import Counter
from pathlib import Path

from tinygen.fact_check import check_announcement, load_facts
from tinygen.ngram import NGramModel, clean_corpus, generate, tokenize

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "announcements_train.txt"


def main():
    raw = RAW.read_text(encoding="utf-8").splitlines()
    train = clean_corpus(raw)

    print("== Step 1: first 20 lines of the file ==")
    for line in raw[:20]:
        print("  ", line)

    print("\n== Step 2: lines and different words ==")
    lines = [line.strip() for line in raw if line.strip()]
    words = [w for line in lines for w in tokenize(line.lower())]
    print("lines in file:", len(raw))
    print("non-empty lines:", len(lines))
    print("clean lines after the cleaning rules:", len(train))
    print("words (tokens) in non-empty lines:", len(words))
    print("different words:", len(set(words)))

    print("\n== Step 3: most common next words ==")
    pairs = {}
    for line in train:
        toks = tokenize(line)
        for a, b in zip(toks, toks[1:]):
            pairs.setdefault(a, Counter())[b] += 1
    for word in ("ferry", "jetty"):
        print(f"after '{word}':", pairs[word].most_common(3))

    print("\n== Step 4: 10 new announcements ==")
    model = NGramModel(n=3, k=0.01).fit(train)
    rng = random.Random(42)
    lines10 = [generate(model, rng, strategy="sample", temperature=0.5) for _ in range(10)]
    train_set = set(train)
    facts = load_facts(ROOT / "data" / "timetable_facts.csv")
    for i, line in enumerate(lines10, 1):
        copied = line in train_set
        print(f"{i:2d}. {line}")
        print(f"    copied word for word: {copied} | fact check: {check_announcement(line, facts)}")

    print("\n== Step 5: copy check ==")
    print("lines copied word for word from the clean training file:",
          sum(1 for x in lines10 if x in train_set))


if __name__ == "__main__":
    main()
