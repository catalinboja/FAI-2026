
import time

_HARTA = {
    "Arad":           {"Zerind": 75, "Sibiu": 140, "Timișoara": 118},
    "Zerind":         {"Arad": 75, "Oradea": 71},
    "Oradea":         {"Zerind": 71, "Sibiu": 151},
    "Timișoara":      {"Arad": 118, "Lugoj": 111},
    "Lugoj":          {"Timișoara": 111, "Mehadia": 70},
    "Mehadia":        {"Lugoj": 70, "Drobeta": 75},
    "Drobeta":        {"Mehadia": 75, "Craiova": 120},
    "Craiova":        {"Drobeta": 120, "Râmnicu Vâlcea": 146, "Pitești": 138},
    "Sibiu":          {"Arad": 140, "Oradea": 151, "Făgăraș": 99, "Râmnicu Vâlcea": 80},
    "Râmnicu Vâlcea": {"Sibiu": 80, "Craiova": 146, "Pitești": 97},
    "Făgăraș":        {"Sibiu": 99, "București": 211},
    "Pitești":        {"Râmnicu Vâlcea": 97, "Craiova": 138, "București": 101},
    "București":      {"Făgăraș": 211, "Pitești": 101, "Giurgiu": 90, "Urziceni": 85},
    "Giurgiu":        {"București": 90},
    "Urziceni":       {"București": 85, "Hârșova": 98, "Vaslui": 142},
    "Hârșova":        {"Urziceni": 98, "Eforie": 86},
    "Eforie":         {"Hârșova": 86},
    "Vaslui":         {"Urziceni": 142, "Iași": 92},
    "Iași":           {"Vaslui": 92, "Neamț": 87},
    "Neamț":          {"Iași": 87},
}

SCOP = "București"
START = "Arad"

cereri = [] #log-uri cereri realizate de clienti

def acces_harta(locatie):
    destinatie = _HARTA.get(locatie)
    cereri.append(locatie) #log locatie ceruta
    #simulare cost cerere
    time.sleep(1)
    return destinatie

#definire harta locala
harta_locala = {}

#functie incarcare date primite de la serviciu in harta locala
def incarca(locatia):
    locatie_existenta = harta_locala.get(locatia)
    if locatie_existenta == None:
        harta_locala[locatia] = acces_harta(locatia)
    return harta_locala[locatia]

def resetare():
    harta_locala.clear()
    cereri.clear()

    
#testare agent
# print(acces_harta("Iași"))
# print(acces_harta("Giurgiu"))
# incarca("Iași")
# incarca("Timișoara")

# print(cereri)
# print(harta_locala)
# resetare()
# print(cereri)
# print(harta_locala)

#etapa 3

def actiuni(locatie):
    raspuns = []
    orase_adiacente = incarca(locatie)
    if orase_adiacente != None:
        for oras in orase_adiacente.keys():
            raspuns.append(oras)
    return sorted(raspuns)

def rezultat(locatie, destinatie):
    return destinatie

def cost(sursa, actiune, destinatia):
    #aplicam tranzactia de la sursa prin actiune
    locatie_urmatoare = rezultat(sursa, actiune)
    if(locatie_urmatoare !=  destinatia):
        return -1
    #obtinem informatia din harta locala despre destinatie
    orase_adiacente = incarca(sursa)
    return orase_adiacente[destinatia]

print(actiuni("Arad"))
print(cost("Arad","Sibiu","Sibiu"))

#etapa 4
# g este costul/distanta dintre parinte si locatie
def nod_nou(locatie, parinte = None, g = 0):
    return {"stare": locatie, "parinte": parinte, "g": g}

arad = nod_nou("Arad")
sibiu = nod_nou("Sibiu", arad, 140)
print(sibiu["stare"],sibiu["parinte"], sibiu["g"])


#etapa 5
def copii(nod):
    locatii_adiacente = actiuni(nod["stare"])
    noduri_copii = []
    for locatie in locatii_adiacente:
        noduri_copii.append(nod_nou(locatie, nod, cost(nod["stare"], locatie, locatie)))
    return noduri_copii

print(copii(arad))

#etapa 6 - functie care returneaza lista de orase prin care am trecut ca sa ajungem in nodul dat
def drum(nod):
    orase_vizitate = []
    while(nod != None):
        orase_vizitate.append(nod["stare"])
        nod = nod["parinte"]
    orase_vizitate.reverse()
    return orase_vizitate

def cost_drum(nod):
    cost_total = 0
    while(nod != None):
        cost_total += nod["g"]
        nod = nod["parinte"]
    return cost_total

fagaras = nod_nou("Făgăraș",sibiu, 99)
print("Drum pana la Fagaras:", drum(fagaras))
print("Distanta totala: ", cost_drum(fagaras))

#etapa 7 - BFS
def bfs(start, destinatie):
    noduri_vizitate = set() #set pentru orasele vizitate
    noduri_de_vizitat = [] #frontiera cu optiunile viitoare
    nod_curent = None

    #initializam frontiera cu nodul de start
    noduri_de_vizitat.append(nod_nou(start))

    while len(noduri_de_vizitat) > 0:
        # luam din frontiera urmatorul nod de vizitat
        nod_curent = noduri_de_vizitat.pop(0)

        #adaugam nodul curent la lista oraselor vizitate
        noduri_vizitate.add(nod_curent["stare"])
        #verificam daca am ajuns la destinatie
        if nod_curent["stare"] == destinatie:
            return nod_curent

        #adaugam la frontiera nodurile in care pot ajunge din nodul curent
        # daca nu au mai fost vizitate
        for copil in copii(nod_curent):
            if copil["stare"] not in noduri_vizitate:
                noduri_de_vizitat.append(copil)

    # NU exista drum pana la destinatie
    return None

def dfs(start, destinatie):
    noduri_vizitate = set()
    noduri_de_vizitat = []
    nod_curent = None

    noduri_de_vizitat.append(nod_nou(start))

    while noduri_de_vizitat:
        nod_curent = noduri_de_vizitat.pop()
        noduri_vizitate.add(nod_curent["stare"])

        if nod_curent["stare"] == destinatie:
            return nod_curent

        for copil in copii(nod_curent):
            if copil["stare"] not in noduri_vizitate:
                noduri_de_vizitat.append(copil)
    return None


#test BFS
resetare()
arad_bucuresti = bfs(START, SCOP)    
if(arad_bucuresti == None):
    print("Nu avem drum de la Arad la Bucuresti")
else:
    print("Drum:", drum(arad_bucuresti))
    print("Cost drum:", cost_drum(arad_bucuresti))

#test DFS
resetare()
arad_bucuresti = dfs(START, SCOP)    
if(arad_bucuresti == None):
    print("Nu avem drum de la Arad la Bucuresti")
else:
    print("Drum:", drum(arad_bucuresti))
    print("Cost drum:", cost_drum(arad_bucuresti))