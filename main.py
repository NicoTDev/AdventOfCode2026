programme = open("2/jour2", "r").readline()
zone = "roygbv"

currentPointeur = 0
nextPoint = 0
totalDistance = 0
for instruction in programme:
    #on prend le prochain point
    nextPoint = zone.index(instruction)

    distance = 0

    #on trouve la distance entre les deux
    if nextPoint < currentPointeur:
        distance = len(zone)-currentPointeur + nextPoint

    elif nextPoint == currentPointeur:
        distance += len(zone)
    else:
       distance = nextPoint-currentPointeur


    currentPointeur = nextPoint

    totalDistance += distance
print(totalDistance)

