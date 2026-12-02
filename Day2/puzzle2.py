waypointIndexes = {
    "r": 0,
    "o": 5,
    "y": 4,
    "g": 3,
    "b": 2,
    "v": 1,
}

# Retrieve input
with open("input", "r") as file:
    input = file.readline().rstrip()

# Get counts of each waypoint
waypointCounts = [0, 0, 0, 0, 0, 0]
for i in input:
    waypointCounts[waypointIndexes[i]] += 1


totalDistance = 0
same = 0
change = 0
changeOffset = 0
for i in range(len(waypointCounts)):  # Loop through waypoint counts array
    if i == 0:
        # Always start at r if available, each r will be a 'same' jump
        same += waypointCounts[i]
    else:
        if waypointCounts[i] != 0:  # If a number is available
            totalDistance += (
                5 - changeOffset
            )  # Add distance it will take to reach new number
            changeOffset = 0  # Reset change offset
            # Number of same jumps is number of letters - 1 (For the initial change to reach there)
            same += waypointCounts[i] - 1
        else:  # If cannot jump to next number, the distance to reach changed number will be 1 less
            changeOffset += 1

totalDistance += 6 * same  # Each same jump is 6 steps
print(totalDistance)
