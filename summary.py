import sys
from collections import Counter

filename = sys.argv[1]
field_index = int(sys.argv[2])

with open(filename) as f:
	lines = f.readlines()

print("Total lines:",len(lines))

counts = Counter()
timestamps = []

for line in lines:
	fields = line.split()
	if len(fields) > 1 and fields[0].startswith("20"):
		timestamps.append(fields[0] + " " + fields[1])
	if len(fields) > field_index:
		key = fields[field_index]
		counts[key] += 1

if timestamps:
	print("Earliest:", min(timestamps))
	print("Latest:", max(timestamps))

print("Top 5:")
for item, n in counts.most_common(5):
	print(item, n)
