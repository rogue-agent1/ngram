#!/usr/bin/env python3
"""ngram - N-gram text analysis and generation."""
import argparse, random, json
from collections import Counter

def extract_ngrams(text: str, n: int, word_level: bool = True) -> list:
    if word_level:
        tokens = text.split()
        return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]
    return [text[i:i+n] for i in range(len(text)-n+1)]

def main():
    p = argparse.ArgumentParser(description="N-gram analysis")
    p.add_argument("cmd", choices=["analyze", "generate", "compare"])
    p.add_argument("text", nargs="?")
    p.add_argument("-f", "--file")
    p.add_argument("-n", type=int, default=2)
    p.add_argument("-c", "--char", action="store_true", help="Character-level")
    p.add_argument("--top", type=int, default=20)
    p.add_argument("--length", type=int, default=50, help="Generation length")
    p.add_argument("--text2")
    args = p.parse_args()
    if args.file: text = open(args.file).read()
    elif args.text: text = args.text
    else: import sys; text = sys.stdin.read()
    word = not args.char
    if args.cmd == "analyze":
        ngrams = extract_ngrams(text, args.n, word)
        counts = Counter(ngrams).most_common(args.top)
        for ng, c in counts:
            label = " ".join(ng) if isinstance(ng, tuple) else ng
            print(f"{c:5d} {label}")
    elif args.cmd == "generate":
        ngrams = extract_ngrams(text, args.n, word)
        model = {}
        for i in range(len(ngrams)-1):
            key = ngrams[i]
            nxt = ngrams[i+1][-1] if isinstance(nxt:=ngrams[i+1], tuple) else ngrams[i+1][-1]
            model.setdefault(key, []).append(nxt)
        current = random.choice(list(model.keys()))
        result = list(current) if isinstance(current, tuple) else [current]
        for _ in range(args.length):
            if current not in model: break
            nxt = random.choice(model[current])
            result.append(nxt)
            if isinstance(current, tuple):
                current = current[1:] + (nxt,)
            else:
                current = current[1:] + nxt
        sep = " " if word else ""
        print(sep.join(result))
    elif args.cmd == "compare" and args.text2:
        ng1 = set(extract_ngrams(text, args.n, word))
        ng2 = set(extract_ngrams(args.text2, args.n, word))
        jaccard = len(ng1 & ng2) / len(ng1 | ng2) if ng1 | ng2 else 0
        print(f"Jaccard similarity: {jaccard:.4f}")

if __name__ == "__main__":
    main()
