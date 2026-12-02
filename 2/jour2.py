programme = open("jour2", "r").readline()

def jour2Star1(data):
    currentPointeur, totalDistance, zone = 0, 0, "roygbv"
    for instruction in data:
        # on prend le prochain point
        nextPoint = zone.index(instruction)

        distance = 0

        # on trouve la distance entre les deux
        if nextPoint < currentPointeur:
            distance = len(zone) - currentPointeur + nextPoint

        elif nextPoint == currentPointeur:
            distance += len(zone)
        else:
            distance = nextPoint - currentPointeur

        currentPointeur = nextPoint

        totalDistance += distance
    return totalDistance


def jour2Star2(data):
    meilleureDistance = "rvbgyo"

    # On sort le tableau de toute façon avec la longueur de l'instance faire un tableau de fréquences pas trop nécesaires
    data = "".join(sorted(data, key=lambda e: meilleureDistance.index(e)))

    return jour2Star1(data)


print(jour2Star2(data=programme))