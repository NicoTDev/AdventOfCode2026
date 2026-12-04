tableau = list(map(lambda e: str(e.replace("\n","")),open("jour4","r").readlines()))



def jour4star1(codes):

    codesTailles = []
    for code in codes:

        #On essaye chaque longueur de clé
        for cleTentative in range(1, len(code) + 1):

            motif = [None] * cleTentative

            #pour tous les items
            for i in range(len(code)):

                # si c'est un ? on s'en fou
                if code[i] == "?":
                    continue

                # on get la bonne position dans le motif relatif
                position = i % cleTentative

                #si c'est none, on le change
                if motif[position] is None:
                    motif[position] = code[i]

                #sinon, le motif est infaisable avec la longeur K et on sort de là
                elif motif[position] != code[i]:
                    break

            #Si on a sorti de la boucle sans break (le code est généré good), on l'ajoute et on break
            else:
                codesTailles.append(cleTentative)
                break
        #si on a jamais trouvé la bonne taille, on prend la full clé
        else:

            codesTailles.append(len(code))


    return sum(codesTailles)

def jour4star2(code):

    # On essaye chaque longueur de clé
    for cleTentative in range(1, len(code) + 1):

        motif = [None] * cleTentative

        # pour tous les items
        for i in range(len(code)):

            # si c'est un ? on s'en fou
            if code[i] == "?":
                continue

            # on get la bonne position dans le motif relatif
            position = i % cleTentative

            # si c'est none, on le change
            if motif[position] is None:
                motif[position] = code[i]

            # sinon, le motif est infaisable avec la longeur K et on sort de là
            elif motif[position] != code[i]:
                break

        # Si on a sorti de la boucle sans break (le code est généré good), on l'ajoute et on break
        else:
            return cleTentative


print(jour4star1(tableau))
print(jour4star2("".join(tableau)))



