temperaturas = [27.5, 30.2, 25.0, 28.3, 29.1]

def agregar_temperatura():
    temperatura = float(input("Ingrese una temperatura: "))
    temperaturas.append(temperatura)
    print("Temperatura agregada.")

def ver_temperaturas():
    for temperatura in temperaturas:
        print(temperatura)

def calcular_promedio():
    suma = 0

    for temperatura in temperaturas:
        suma = suma + temperatura

    if len(temperaturas) > 0:
        promedio = suma / len(temperaturas)
        print("El promedio es:", promedio)
    else:
        print("No hay temperaturas.")

def buscar_mayor():
    if len(temperaturas) > 0:
        mayor = temperaturas[0]

        for temperatura in temperaturas:
            if temperatura > mayor:
                mayor = temperatura

        print("La mayor temperatura es:", mayor)
    else:
        print("No hay temperaturas.")

def buscar_menor():
    if len(temperaturas) > 0:
        menor = temperaturas[0]

        for temperatura in temperaturas:
            if temperatura < menor:
                menor = temperatura

        print("La menor temperatura es:", menor)
    else:
        print("No hay temperaturas.")

def contar_temperatura():
    buscada = float(input("Ingrese la temperatura que desea contar: "))
    contador = 0

    for temperatura in temperaturas:
        if temperatura == buscada:
            contador = contador + 1

    print("Se repite", contador, "veces.")

def ordenar_temperaturas():
    for i in range(len(temperaturas)):
        for j in range(len(temperaturas) - 1):
            if temperaturas[j] > temperaturas[j + 1]:
                auxiliar = temperaturas[j]
                temperaturas[j] = temperaturas[j + 1]
                temperaturas[j + 1] = auxiliar

    print("Temperaturas ordenadas.")
