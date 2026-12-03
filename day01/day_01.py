"""

Jacob Williams
261203

day_01.py
The purpose of this code is to forcibly refresh myself on best practice use of Python by solving Day 1 of Advent of Code 2026.

"""


from collections import Counter

with open("C:\\Users\\JacobWilliams\\OneDrive - Kingston Process Metallurgy\\Documents\\Jacob\\Advent of Code 2026\\advent-of-code-2026\\day01\\puzzle_input.txt", "rt") as f:
    puzzle_input = f.read().splitlines()

ids_by_counts_decending = Counter(puzzle_input)

#region ____Part 1/2: ____
three_most_common_ids_by_counts_decending = ids_by_counts_decending.most_common(3)

part_1_puzzle_answer = 1
for i in range(len(three_most_common_ids_by_counts_decending)):
    part_1_puzzle_answer *= int(three_most_common_ids_by_counts_decending[i][0])

print("\n\tPart 1/2 Puzzle Answer = " + str(part_1_puzzle_answer))
#endregion

#region ____ Part 2/2: ____
three_least_common_ids_by_counts_ascending = ids_by_counts_decending.most_common()[:-3-1:-1]

part_2_puzzle_answer = 1
for i in range(len(three_least_common_ids_by_counts_ascending)):
    part_2_puzzle_answer *= int(three_least_common_ids_by_counts_ascending[i][0])

print("\n\tPart 2/2 Puzzle Answer = " + str(part_2_puzzle_answer) + "\n")
#endregion