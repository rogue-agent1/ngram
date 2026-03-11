#!/usr/bin/env python3
"""N-gram analysis — extract and count n-grams from text."""
import sys, re
from collections import Counter

def ngrams(tokens, n=2):
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

def char_ngrams(text, n=3):
    text = text.lower()
    return [text[i:i+n] for i in range(len(text)-n+1)]

def analyze(text, n=2, top=15):
    words = re.findall(r'\w+', text.lower())
    word_ng = Counter(ngrams(words, n))
    char_ng = Counter(char_ngrams(text, n))
    print(f"=== Word {n}-grams (top {top}) ===")
    for ng, c in word_ng.most_common(top):
        print(f"  {' '.join(ng):30s} {c}")
    print(f"\n=== Char {n}-grams (top {top}) ===")
    for ng, c in char_ng.most_common(top):
        print(f"  {ng!r:10s} {c}")
    return word_ng, char_ng

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    if len(sys.argv) > 2 and sys.argv[2] != "-":
        text = open(sys.argv[2]).read()
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        text = "the quick brown fox jumps over the lazy dog the fox the dog the quick brown"
    analyze(text, n)
