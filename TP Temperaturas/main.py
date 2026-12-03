from funciones import *

while True:
    print("\n--- MENU TEMPERATURAS ---")
    print("1. Agregar temperaturas")
    print("2. Ver temperaturas")
    print("3. Calcular promedio")
    print("4. Buscar mayor")
    print("5. Buscar menor")
    print("6. Contar temperatura")
    print("7. Ordenar temperaturas")
    print("8. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        agregar_temperatura()

    elif opcion == "2":
        ver_temperaturas()

    elif opcion == "3":
        calcular_promedio()

    elif opcion == "4":
        buscar_mayor()

    elif opcion == "5":
        buscar_menor()

    elif opcion == "6":
        contar_temperatura()

    elif opcion == "7":
        ordenar_temperaturas()

    elif opcion == "8":
        print("Programa finalizado.")
        break

    else:
        print("Opcion incorrecta.")
