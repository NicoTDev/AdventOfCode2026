fichier = list(map(lambda e: int(e.replace("\n","")),open("jour1","r").readlines()))

def jour1Star1(data):

    # construire tableau de fréquence
    tableauFrequence = {}
    for i in data:
        if i in tableauFrequence.keys():
            tableauFrequence[i] += 1
        else:
            tableauFrequence[i] = 1

    #on place correctement les 3 items les fréquents dans le tableau
    tableauFinal = [] # plus fréquent au début

    for i in tableauFrequence:

        compteur = 0

        while compteur < len(tableauFinal) and tableauFrequence[tableauFinal[compteur]] > tableauFrequence[i]:
            compteur += 1

        tableauFinal.insert(compteur, i)

        tableauFinal = tableauFinal[:3]


    return tableauFinal[0]*tableauFinal[1]*tableauFinal[2]

def jour1Star2(data):

    # construire tableau de fréquence
    tableauFrequence = {}
    for i in data:
        if i in tableauFrequence.keys():
            tableauFrequence[i] += 1
        else:
            tableauFrequence[i] = 1

    #on place correctement les 3 items les fréquents dans le tableau
    tableauFinal = [] # plus fréquent au début

    for i in tableauFrequence:

        compteur = 0

        while compteur < len(tableauFinal) and tableauFrequence[tableauFinal[compteur]] < tableauFrequence[i]:
            compteur += 1

        tableauFinal.insert(compteur, i)

        tableauFinal = tableauFinal[:3]

    return tableauFinal[0]*tableauFinal[1]*tableauFinal[2]

print(jour1Star2(data=fichier))