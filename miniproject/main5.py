def kan_klatre (hoyde, vekt):
    if hoyde >= 120 and vekt <= 100:
        return True
    else:
        return False


def alle_kan_klatre (gruppe):
    for person in gruppe:
        if not kan_klatre(person[0], person[1]):
            return False
    return True


def ny_kan_klatre (hoyde, vekt):
    gruppa = []
    for i in range(len(hoyde)):
        gruppa.append(hoyde[i], vekt[i])

    return alle_kan_klatre(gruppa)

def sjekk_vekt (hoyde, vekt, maks_total_vekt):
    sum_vekt = 0
    for i in range(len(hoyde)):
        if kan_klatre(hoyde[i], vekt[i]):
            sum_vekt += vekt[i]

    if sum_vekt <= maks_total_vekt:
        return True
    else:
        return False
    