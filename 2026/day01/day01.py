import math
import sys
from pprint import pprint

input_file = sys.argv[1]

with open(input_file) as f:
    lines = f.readlines()
    counts: dict[str, int] = {}
    for line in lines:
        counts[line.strip()] = counts.setdefault(line.strip(), 0) + 1

# pprint(counts)
max_freq_3 = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
pprint(max_freq_3)
print("product of most freq 3nos:", math.prod([int(k) for k,_ in max_freq_3]))

least_freq_3 = sorted(counts.items(), key=lambda item: item[1])[:3]
pprint(least_freq_3)
print("product of most freq 3nos:", math.prod([int(k) for k,_ in least_freq_3]))
# for k, v in sorted(counts, key=lambda item: item[1])[:3]:
#     print(f"{k=} {v=}")
