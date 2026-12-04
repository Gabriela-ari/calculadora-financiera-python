#---------------------------------------------------------------------------------------
# Name:        Calculadora financiera
# Purpose:     Calcula interés simple, interés compuesto y valor presente
#              desde un menú en la consola.
#
# Author:      Gabriela-ari
#
# Created:     02/12/2026
# Copyright:   (c) HOME 2026
#---------------------------------------------------------------------------------------


capital = float(input("Bienvenido ingrese el capital\n"))
tasa = float(input("Ahora por favor ingrese la tasa en decimales\n"))
anos = int(input("Por último ingrese la cantidad de años\n"))
inversion_simple = capital * ( 1 + tasa * anos )
inversion_compuesta = capital * (1 + tasa) ** anos
valor_presente = inversion_compuesta / (1 + tasa) ** anos

def mostrar_menu():
    print("\n     MENU PRINCIPAL")
    print("1. Inversion simple")
    print("2. Inversion compuesta")
    print("3. Valor presente")
    print("4. Salir")
def main():
    opcion = 0
    while opcion != 4:
        mostrar_menu()

        try:
            opcion = int(input("Ingrese una opción entre el 1 y el 4\n"))
        except ValueError:
            print("Error. Ingrese un numero válido")
            continue


        if opcion == 1:
            print(f"Si inviertes ${capital: ,.0f} al {tasa :.0%} anual tendrás en {anos} años ${inversion_simple:,.0f}")
        elif opcion == 2:
            print(f"Si inviertes ${capital:,.0f} al {tasa} anual tendrás en {anos} años ${inversion_compuesta:,.0f}")
        elif opcion == 3:
            print(f"el valor futuro capitalizado de ${inversion_compuesta:,.0f} hoy equivale a ${valor_presente:,.0f}")
        elif opcion == 4:
            print("Saliendo del programa")
        else:
            print("Opción no válida intente de nuevo")



if __name__ == '__main__':
    main()
