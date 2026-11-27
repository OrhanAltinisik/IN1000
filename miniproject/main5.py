def gyldig_bil (lengde, bredde):
    gyldig = True


    if lengde < 6:
        gyldig = True
    else:
        gyldig = False
        return gyldig
    
    if bredde < 3:
        gyldig = True
    else:
        gyldig = False
        return gyldig
        
    return(gyldig)

print(gyldig_bil(5.5, 2.9))   # should print True
print(gyldig_bil(6.0, 2.0))   # should print False