from collections import Counter
from math import prod

example = [int(x) for x in open('example.txt').read().split('\n') if len(x) > 0]
puzzle = [int(x) for x in open('input.txt').read().split('\n') if len(x) > 0]


def main(puzzle):
    counts = Counter(puzzle)
    counts_srt = (sorted(counts.items(), key = lambda item: item[1], reverse=True))

    items = [a for a, _ in counts_srt[:3]]
    return prod(items)

print(f'Example: {main(example)}')
print(f'Solution: {main(puzzle)}')
