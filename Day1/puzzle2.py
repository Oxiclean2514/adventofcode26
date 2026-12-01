ids = {}

with open("input", "r") as file:
    current = file.readline().rstrip()
    while current != "":
        if ids.get(int(current), None):
            ids[int(current)] += 1 
        else:
            ids[int(current)] = 1
        current = file.readline().rstrip()
idsdesc = sorted(ids.items(), key=lambda item: item[1], reverse=False)

print(idsdesc[0][0]*idsdesc[1][0]*idsdesc[2][0])
