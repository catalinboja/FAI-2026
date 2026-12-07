
dosare = {
"D01": {"venit": 6000, "rata": 1500, "vechime": 24, "restante": False},
"D02": {"venit": 3000, "rata": 1500, "vechime": 36, "restante": False},
"D03": {"venit": 8000, "rata": 1500, "vechime": 72, "restante": True},
"D04": {"venit": 6000, "rata": 1500, "vechime": 5, "restante": False},
"D05": {"venit": 4500, "rata": 1500, "vechime": 12, "restante": False},
"D06": {"venit": 2000, "rata": 1000, "vechime": 6, "restante": True}
}

print("Venit D02: ",dosare["D02"]["venit"])
print("Vechime D05: ",dosare["D05"]["vechime"])


#etapa 2

# NU asa
# def evaluare(dosar):
#     #if regula 1

#     #if regula 2

#definim cate o functie pentru fiecare regula
def regula_restanta_r1(dosar):
    if(dosar["restante"]  == True):
        return ("respins", "R1: are restante")
    return None

def regula_venit_r2(dosar):
    if dosar["venit"] < 3* dosar["rata"]:
        return ("respins", "R2: venit insuficient")
    return None

def regula_aprobare_r3(dosar):
    if dosar["venit"] >= 3* dosar["rata"] and dosar["vechime"] >= 12 and dosar["restante"] == False:
        return ("aprobat", "R3: conditii indeplinite")
    return None

#etapa 3

# definimi lista de reguli a sistemului expert
# baza de cunostinte
# ordinea CONTEAZA
lista_reguli = [regula_restanta_r1, regula_venit_r2, regula_aprobare_r3]

#etapa 4
# motorul de inferenta - aplicam regulile

def decide(dosar, reguli):
    for regula in reguli:
        decizie = regula(dosar)
        if decizie is not None:
            return decizie
    return ("analiza manuala", "Nicio regula aplicabila")

print("Decizie D03", decide(dosare["D03"], lista_reguli))
print("Decizie D01", decide(dosare["D01"], lista_reguli))
print("Decizie D02", decide(dosare["D02"], lista_reguli))
print("Decizie D04", decide(dosare["D04"], lista_reguli))

#etapa 5 - analizam toate dosarele
for id_dosar in dosare:
    print(f"Decizie dosar {id_dosar}: {decide(dosare[id_dosar], lista_reguli)}")