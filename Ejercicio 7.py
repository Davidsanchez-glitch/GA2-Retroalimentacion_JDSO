#JDSO
peso = input("¿Cual es tu peso en kg?")
estatura = input("¿Cual es tu estatura en metros?")
imc = round(float(peso)/float(estatura)**2,2)
print("Tu índice de masa corporal es", str(imc))
