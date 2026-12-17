
#etapa 2 - citirea datelor intr-o lista de dictionare
def citeste_fisier(nume_fisier):
    dosare = []
    with open(nume_fisier, "r") as fisier:
        #prima linie contine numele atributelor
        prima_linie = fisier.readline()
        atribute = prima_linie.split(";")

        for linie in fisier.readlines():
            valori_linie = linie.split(";")

            #procesam doar liniile care au numar de valori = numar atribute
            if len(valori_linie) != len(atribute):
                continue

            dosar = {}
            for i in range(len(atribute)):
                cheie = atribute[i]
                valoare = valori_linie[i]
                dosar[cheie] = valoare
            
            dosare.append(dosar)
    return dosare

#etapa 3 - curatare date
def curatare_date(dosare):
    for dosar in dosare:
        for atribut in dosar.keys():
            dosar[atribut] = dosar[atribut].strip().lower()



dosare = citeste_fisier("laboratories/laborator_12/dosare.txt")
#print(dosare)
print("Nr dosare: ", len(dosare))
curatare_date(dosare)
print(dosare)
