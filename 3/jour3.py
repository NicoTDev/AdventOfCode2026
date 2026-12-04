tableau = list(map(lambda e: str(e.replace("\n","")),open("jour3","r").readlines()))


def jour3star1(tableau):

    compteur = 0
    neededTrees = []
    for indexOfLine, line in enumerate(tableau):
        for indexOfItem, item in enumerate(line):

            if item == "#":

                #si c'est un arbre, on construit toutes les possibilités de needed trees
                for i in range(indexOfItem+1,len(line)):
                    if line[i] == "#":

                        distance = i-indexOfItem

                        if ((indexOfLine,indexOfItem),(indexOfLine,i)) in neededTrees:
                            compteur +=1

                        nouvelleValeur = ((indexOfLine+distance,indexOfItem),(indexOfLine+distance,i))


                        neededTrees.append(nouvelleValeur)




    return neededTrees, compteur


def jour3star2(tableau):


    #on trouves toutes les coordonnés de valeurs
    arbres = {(indexOfLigne, indexOfItem)
              for indexOfLigne, ligne in enumerate(tableau)
              for indexOfItem, item in enumerate(ligne) if item == "#"}

    compteur = 0

    # on regarde toutes les possibilités d'arbres
    for y1, x1 in arbres:
        for y2, x2 in arbres:

            print("Test")

            #si le vecteur est le même on l'oublie
            deltaX,deltaY=x2-x1,y2-y1
            if deltaX == 0 and deltaY == 0:
                continue

            # On rotation de 90 avec la formule de rotation (shoutout au cours d'algèbre linéaire)
            vecteurX, vecteurY = -deltaY, deltaX

            pointImaginaire3 = (y1 + vecteurY, x1 + vecteurX)
            pointImaginaire4 = (y2 + vecteurY, x2 + vecteurX)

            if pointImaginaire3 in arbres and pointImaginaire4 in arbres:
                compteur += 1


    #vu qu'on pouvait pas y aller top down tous les carrés ont été compter trop de fois
    return compteur // 4

compteur = jour3star2(tableau)
print(compteur)