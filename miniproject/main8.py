"""
a = int(input("Første Tall: "))
b = int(input("Andre Tall: "))
print("summen er ", a+b)
print("produktet er ", a*b)


stor
middels
liten
liten

A
B
E

when writing a "def" do not use print, use return

"""

def karakter (x):
    if x >= 90:
        return"A"
    elif x >= 80:
        return"B"
    elif x >= 60:
        return"C"
    elif x >= 50:
        return"D"
    elif x>= 40:
        return"E"
    else:
        return"F"


"""
4
0
10




"""
def inngang (alder, medlem):
    if 67 > alder >=6 and not medlem:
        return False
    else:
        return True


def inngang (alder, medlem):
    return not(67 > alder >= 6 and not medlem)

teller = 3
while teller > 0:
    print(teller)
    teller = teller - 1
print("Start!")


def sum_partall (n):
    total = 0
    for tall in range(1, n+1):
        if tall % 2 == 0:
            total += tall
    return total


def fakultet (n):
    esultat = 1
    for i in range(1, n + 1):
        resultat = resultat * i
    return resultat



navn = ["ali", "siri", "john"]
mal = [3, 5, 4]

for i in range(len(navn)):
    print(navn[i] + ": " + str(mal[i]))

par = []
for i in range(len(navn)):
    par.append([navn[i], mal[i]])
print(navn)
print(mal)
print(par)


def lag_par (navn, mal):
    par = []
    for i in range(len(navn)):
        par.append([navn[i], mal[i]])
    return (par)

def toppscorer (navn, mal):
    beste = 0
    for i in range(len(mal)):
        if mal[i] > mal[beste]:
            beste = i
    return navn[beste]

def mal_for_utvalgte (navn, mal, utvalgte):
    total = 0
    for i in range(len(navn)):
        if navn[i] in utvalgte:
            total += mal[i]
    return total







    