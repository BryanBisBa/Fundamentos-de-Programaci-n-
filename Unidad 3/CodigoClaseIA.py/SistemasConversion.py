ultimos5 = 0
Tipo1 = ""
Tipo2 = ""
Tipo3 = ""
Tipo4 = ""
Tipo5 = ""

while True:
    print("Menu de Conversiones")
    print("1. Convertir a binario")
    print("2. Convertir a octal")
    print("3. Convertir a hexadecimal")
    print("4. Salir")

    opcion = int(input("Selecciona una opcion: "))

    if opcion == 1:
        numero = float(input("Escriba un numero decimal: "))

        if numero == int(numero) and numero > 0:
            numero = int(numero)
            resultado = ""

            while numero > 0:
                residuo = numero % 2
                resultado = str(residuo) + resultado
                numero = numero // 2

            print("Resultado en binario:", resultado)

            ultimos5 += 1

            if ultimos5 == 1:
                Tipo1 = resultado
            elif ultimos5 == 2:
                Tipo2 = resultado
            elif ultimos5 == 3:
                Tipo3 = resultado
            elif ultimos5 == 4:
                Tipo4 = resultado
            elif ultimos5 == 5:
                Tipo5 = resultado
                ultimos5 = 0

        else:
            print("Este numero es invalido")

    elif opcion == 2:
        numero = float(input("Escriba un numero decimal: "))

        if numero == int(numero) and numero > 0:
            numero = int(numero)
            resultado = ""

            while numero > 0:
                residuo = numero % 8
                resultado = str(residuo) + resultado
                numero = numero // 8

            print("Resultado en octal:", resultado)

            ultimos5 += 1

            if ultimos5 == 1:
                Tipo1 = resultado
            elif ultimos5 == 2:
                Tipo2 = resultado
            elif ultimos5 == 3:
                Tipo3 = resultado
            elif ultimos5 == 4:
                Tipo4 = resultado
            elif ultimos5 == 5:
                Tipo5 = resultado
                ultimos5 = 0

        else:
            print("Este numero es invalido")

    elif opcion == 3:
        numero = float(input("Escriba un numero decimal: "))

        if numero == int(numero) and numero > 0:
            numero = int(numero)
            resultado = ""

            while numero > 0:
                residuo = numero % 16

                if residuo < 10:
                    resultado = str(residuo) + resultado
                elif residuo == 10:
                    resultado = "A" + resultado
                elif residuo == 11:
                    resultado = "B" + resultado
                elif residuo == 12:
                    resultado = "C" + resultado
                elif residuo == 13:
                    resultado = "D" + resultado
                elif residuo == 14:
                    resultado = "E" + resultado
                else:
                    resultado = "F" + resultado

                numero = numero // 16

            print("Resultado en hexadecimal:", resultado)

            ultimos5 += 1

            if ultimos5 == 1:
                Tipo1 = resultado
            elif ultimos5 == 2:
                Tipo2 = resultado
            elif ultimos5 == 3:
                Tipo3 = resultado
            elif ultimos5 == 4:
                Tipo4 = resultado
            elif ultimos5 == 5:
                Tipo5 = resultado
                ultimos5 = 0

        else:
            print("Este numero es invalido")

    elif opcion == 4:
        break

    else:
        print("Opcion invalida")

print("\nUltimas 5 conversiones:")
print(Tipo1)
print(Tipo2)
print(Tipo3)
print(Tipo4)
print(Tipo5)