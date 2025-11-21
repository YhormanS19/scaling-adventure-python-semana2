""" def calcular_edad(nombre, anio_nacimiento):
    edad_actual = 2025 - anio_nacimiento
    print(f"calculando para {nombre}...")
    
    return edad_actual

print("Programa para calcular edades")

edad_juan = calcular_edad("Juan", 1990)
print(f"La edad de Juan es: {edad_juan} años.") """


def signo_zodiacal(dia, mes):
    if (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
        return "Acuario"
    elif (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20):
        return "Piscis"
    elif (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19):
        return "Aries"
    elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
        return "Tauro"
    elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20):
        return "Géminis"
    elif (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22):
        return "Cáncer"
    elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
        return "Leo"
    elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
        return "Virgo"
    elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
        return "Libra"
    elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
        return "Escorpio"
    elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
        return "Sagitario"
    else:
        return "Capricornio"
print("Programa para determinar el signo zodiacal")
dia = int(input("Ingrese el día de nacimiento (1-31): "))
mes = int(input("Ingrese el mes de nacimiento (1-12): "))
signo = signo_zodiacal(dia, mes)
print(f"Su signo zodiacal es: {signo}") 