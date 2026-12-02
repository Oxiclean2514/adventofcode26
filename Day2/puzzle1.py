waypointIndexes = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
waypointDistances = [6, 1, 2, 3, 4, 5]

totalDistance = 0
currentSquare = "r"

with open("input", "r") as file:
    input = file.readline().rstrip()

# Loop through input
for i in input:
    # Find what to offset array by
    arrayOffset = waypointIndexes[currentSquare]
    # Get distance travelled from array
    totalDistance += waypointDistances[(waypointIndexes[i] - arrayOffset % 6)]
    currentSquare = i

print(totalDistance)

# r 6 1 2 3 4 5
# o 5 6 1 2 3 4
# y 4 5 6 1 2 3
# g 3 4 5 6 1 2
# b 2 3 4 5 6 1
# v 1 2 3 4 5 6
