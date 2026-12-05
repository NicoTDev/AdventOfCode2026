operations = [
    lambda i: i * 9,
    lambda i: int(oct(i)[2:]),
    lambda i: i // 2,
    lambda i: i * 7,
    lambda i: int(str(i) + "5"),
    lambda i: int(str(i) + "9"),
    lambda i: int(str(i).replace("0", "1")),
    lambda i: int(str(i).replace("1", "9")),
    lambda i: i // 10
]


def jour5star1():
    chiffrePossible = {0}

    #On met ici 0,1,5,9 parce que c'est les seuls chiffres possibles après 1 tour
    for i in [0, 1, 5, 9]:
        for operation in operations:
            chiffrePossible.add(operation(i))

    #ici on est déjà rendu au tour 3, on fait juste une dernière boucle

    #on met à jour le tableau
    #pour tous les chiffres après,
    for i in set(chiffrePossible).copy():
        for operation in operations:
            chiffrePossible.add(operation(i))

    return sum(chiffrePossible)


def jour5star2():

    chiffrePossible = {0}
    previousLength = 0
    # première étape les seules chiffres possibles
    for i in [0, 1, 5, 9]:
        for operation in operations:
            chiffrePossible.add(operation(i))

    #tant qu'on a ajouté un chiffre, on continue
    while previousLength < len(chiffrePossible):
        previousLength = len(chiffrePossible)

        for i in chiffrePossible.copy():
            for operation in operations:
                operationCourante = operation(i)
                if operationCourante <= 9999:
                    chiffrePossible.add(operation(i))

    return sum(chiffrePossible)

print(jour5star1())
print(jour5star2())