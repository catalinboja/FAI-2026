import math

dosare = {
    "D01": {"venit": 3.2, "vechime": 4.5, "datorii": 6.1, "rambursat": 0},
    "D02": {"venit": 6.5, "vechime": 5.4, "datorii": 2.6, "rambursat": 1},
    "D03": {"venit": 8.1, "vechime": 3.9, "datorii": 6.9, "rambursat": 0},
    "D04": {"venit": 8.0, "vechime": 6.1, "datorii": 6.4, "rambursat": 1},
    "D05": {"venit": 2.6, "vechime": 9.5, "datorii": 2.1, "rambursat": 1},
    "D06": {"venit": 8.5, "vechime": 4.2, "datorii": 0.5, "rambursat": 1},
    "D07": {"venit": 2.4, "vechime": 9.4, "datorii": 5.6, "rambursat": 0},
    "D08": {"venit": 7.0, "vechime": 4.8, "datorii": 6.2, "rambursat": 0},
    "D09": {"venit": 5.5, "vechime": 1.3, "datorii": 2.9, "rambursat": 0},
    "D10": {"venit": 2.6, "vechime": 0.9, "datorii": 0.0, "rambursat": 1},
    "D11": {"venit": 6.9, "vechime": 8.4, "datorii": 4.6, "rambursat": 1},
    "D12": {"venit": 4.9, "vechime": 9.3, "datorii": 7.6, "rambursat": 0},
    "D13": {"venit": 2.1, "vechime": 7.5, "datorii": 1.1, "rambursat": 1},
    "D14": {"venit": 6.1, "vechime": 0.7, "datorii": 4.7, "rambursat": 0},
    "D15": {"venit": 8.9, "vechime": 7.8, "datorii": 3.8, "rambursat": 1},
    "D16": {"venit": 8.1, "vechime": 5.5, "datorii": 6.4, "rambursat": 0},
    "D17": {"venit": 3.1, "vechime": 4.8, "datorii": 4.1, "rambursat": 0},
    "D18": {"venit": 9.0, "vechime": 0.3, "datorii": 1.5, "rambursat": 1},
    "D19": {"venit": 6.0, "vechime": 9.2, "datorii": 6.5, "rambursat": 1},
    "D20": {"venit": 7.3, "vechime": 0.7, "datorii": 7.2, "rambursat": 0},
    "D21": {"venit": 2.1, "vechime": 7.4, "datorii": 2.6, "rambursat": 1},
    "D22": {"venit": 7.0, "vechime": 3.8, "datorii": 7.2, "rambursat": 0},
    "D23": {"venit": 2.9, "vechime": 5.0, "datorii": 3.1, "rambursat": 0},
    "D24": {"venit": 6.5, "vechime": 6.2, "datorii": 4.2, "rambursat": 1},
}

def imparte_date(date, n_test=6):
    chei = list(date)
    return ({c:date[c] for c in chei[:-n_test]}, {c:date[c] for c in chei[-n_test:]})

ATRIBUTE_KMEANS= ["venit", "vechime"]
ATRIBUTE_KNN = ["venit", "vechime", "datorii"]

#metoda conversie dosar la vector/punct
def get_punct(dosar, atribute = ATRIBUTE_KMEANS):
    valori = []
    for i in range(len(atribute)):
        valori.append(dosar[atribute[i]])
    return valori

#metoda care calculeaza distanta Euclidiana intre 2 puncte
#cele 2 puncte p si q sunt vectori
def get_distanta(p, q):
    if len(p) != len(q):
        return -1
    suma = 0
    for i in range(len(p)):
        suma += (p[i] - q[i])**2
    return math.sqrt(suma)

#metoda pentru calcul medie puncte - centroid
#toate punctele au acelasi numar de valori
def get_medie(puncte):
    numar_valori = len(puncte[0])
    medie = []
    #parcurgem matricea pe coloane - puncte este o lista de liste aka matrice
    for j in range(numar_valori):
        suma = 0
        for i in range(len(puncte)):
            suma += puncte[i][j]
        medie.append(suma / len(puncte))
    
    return medie

# etapa 4 asociere centroizi
def get_atribuire(puncte, centroizi):

    indecsi = []
    #calculam distanta fata de centroizi pentru fiecare punct
    for punct in puncte:
        distante = []
        for centroid in centroizi:
            distante.append(get_distanta(punct, centroid))
        indecsi.append(distante.index(min(distante)))
    
    return indecsi

# determinam media punctelor pentru fiecare grup si actualizam centroizii pentru acel grup
# returnam noii centroizi
def get_actualizare(puncte, grupuri, centroizi):
    centroizi_noi = []
    for i in range(len(centroizi)):
        puncte_grup = []
        for j in range(len(puncte)):
            if grupuri[j] == i:
                puncte_grup.append(puncte[j])
        if len(puncte_grup) > 0:
            centroizi_noi.append(get_medie(puncte_grup))
        else:
            centroizi_noi.append(centroizi[i])
    return centroizi_noi

# antreneaza sistemul pana cand centroizii ajung la valorile "optime"
def get_kmeans(puncte, centroizi, max_iteratii=100):
    vechi = None
    for _ in range(max_iteratii):
        grupuri = get_atribuire(puncte, centroizi)
        if grupuri == vechi:
            break
        centroizi = get_actualizare(puncte, grupuri, centroizi)
        vechi = grupuri
    return centroizi, grupuri


# Metode KNN - se refolosesc cele legate de distante

#metoda care determina cei mai apropiati vecini
#returneaza perechi de tipul (distanta_vecin, clasificare)
def get_cei_mai_apropiati(date_antrenare, dosar, k = 3, atribute = ATRIBUTE_KNN):
    lista_vecini = []
    punct_dosar = get_punct(dosar, atribute)

    for dosar_antrenare in date_antrenare.values():
        p = get_punct(dosar_antrenare, atribute)
        distanta = get_distanta(punct_dosar, p)
        eticheta = dosar_antrenare["rambursat"]
        lista_vecini.append((distanta, eticheta))
    lista_vecini.sort(key= lambda t: t[0])
    return lista_vecini[0:k]

# metoda care stabileste in ce grup va merge dosarul in functie de numarul de puncte apropiate
# sunt luate in calcul doar 2 valori
def get_prezice_knn(date_antrenare, dosar, k):
    vecini = get_cei_mai_apropiati(date_antrenare, dosar, k)

    voturi_0 = 0
    voturi_1 = 0

    for vecin in vecini:
        eticheta = vecin[1]

        if eticheta == 0:
            voturi_0 += 1
        else:
            voturi_1 += 1

    if voturi_1 > voturi_0:
        return 1
    else:
        return 0

#metoda care verifica acuratetea sistemului - cate clasificari au fost corecte
def get_acuratete(etichete_reale, etichete_prezise):
    rezultate_corecte = 0
    for i in range (len(etichete_reale)):
        if etichete_reale[i] == etichete_prezise[i]:
            rezultate_corecte += 1
    return rezultate_corecte / len(etichete_reale)


    
print("Puncte D01: ", get_punct(dosare["D01"]))
print("Puncte D01: ", get_punct(dosare["D01"], ATRIBUTE_KNN))
print("Distanta: ", get_distanta([1,2],[4,6]))
print("Centroid: ", get_medie([[1,2],[3,4]]))

print(get_atribuire([[1,1],[9,9]], [[0,0],[10,10]]))
X = [
 [3.2, 4.5], # D01
 [6.5, 5.4], # D02
 [2.6, 9.5] # D05
]
centroizi = [[3.2, 4.5], [2.6, 9.5]] 
print(get_atribuire(X, centroizi))

print("Centroizi dupa actualizare:", get_actualizare([[1,2],[3,4]],[0,0],[[0,0],[9,9]]))

X = [[1,2],[2,1],[3,3],[6,5],[7,7],[8,6]]
c,g = get_kmeans(X,[X[0],X[2]])

print("Centroizi:", c)
print("Clasificare grup:", g)

# teste KNN
date_antrenare = imparte_date(dosare)[0]
date_test = imparte_date(dosare)[1]

DOSAR_TEST = {"venit": 6.0, "vechime":4, "datorii": 3, "rambursat": 0}
print("Cei mai apropiati vecini:", get_cei_mai_apropiati(date_antrenare, DOSAR_TEST, k = 3))

print("Clasificare dosar test:", get_prezice_knn(date_antrenare, DOSAR_TEST, k = 3))
print("Clasificare dosar D20:", get_prezice_knn(date_antrenare, dosare["D20"], k = 3))

print("Acuratete rezultate: ", get_acuratete([1,0,1],[1,1,1]))