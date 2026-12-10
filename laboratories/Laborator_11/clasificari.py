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
    return None

    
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
