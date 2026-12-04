"""

Jacob Williams
261203

day_02.py
The purpose of this code is to forcibly refresh myself on best practice use of Python by solving Day 2 of Advent of Code 2026.

"""

from collections import Counter

def calculate_distance_between_waypoints(waypoint_a: str, waypoint_b: str) -> int:    
    waypoints_pattern = ["r", "o", "y", "g", "b", "v"]
    
    position_in_pattern = 0
    for i in range(len(waypoints_pattern)):
        if waypoints_pattern[i] == waypoint_a:
            position_in_pattern = i
            break
        else:
            pass

    traveling = True
    distance_traveled_to_next_waypoint = 0
    while traveling:
        if waypoints_pattern[position_in_pattern] == waypoint_b and distance_traveled_to_next_waypoint != 0:
            traveling = False
            return distance_traveled_to_next_waypoint
        elif position_in_pattern == len(waypoints_pattern) - 1:
            position_in_pattern = 0
            distance_traveled_to_next_waypoint += 1
        else:
            position_in_pattern += 1
            distance_traveled_to_next_waypoint += 1

with open("C:\\Users\\JacobWilliams\\OneDrive - Kingston Process Metallurgy\\Documents\\Jacob\\Advent of Code 2026\\advent-of-code-2026\\day02\\puzzle_input.txt", "rt") as f:
    puzzle_input = list(f.read())

#region ____ Part 1: ____
total_distance_traveled = 0

initial_waypoint = "r"
total_distance_traveled += calculate_distance_between_waypoints("r", puzzle_input[0]) #MARK: There's gotta be a better way to do this...?

for i in range(len(puzzle_input) - 1):
    total_distance_traveled += calculate_distance_between_waypoints(puzzle_input[i], puzzle_input[i + 1])

part_1_puzzle_answer = total_distance_traveled

print("\n\tPart 1/2 Puzzle Answer = " + str(part_1_puzzle_answer))
#endregion

#region ____ Part 2: ____
programmed_waypoints_by_counts_decending = Counter(puzzle_input)

part_2_puzzle_answer = (6 * programmed_waypoints_by_counts_decending["r"]) + 5 + (6 * (programmed_waypoints_by_counts_decending["v"] - 1)) + 5 + (6 * (programmed_waypoints_by_counts_decending["b"] - 1)) + 5 + (6 * (programmed_waypoints_by_counts_decending["g"] - 1)) + 5 + (6 * (programmed_waypoints_by_counts_decending["y"] - 1)) + 5 + (6 * (programmed_waypoints_by_counts_decending["o"] - 1))

print("\n\tPart 2/2 Puzzle Answer = " + str(part_2_puzzle_answer))
#endregion