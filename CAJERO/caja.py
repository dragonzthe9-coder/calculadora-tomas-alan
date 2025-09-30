from configuracion import (
    obtener_clave,
    establecer_clave,
    obtener_saldo,
    actualizar_saldo
)

def mostrar_menu():
    print("\nOpciones:")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Hacer un pago")
    print("4. Salir")
    return input("Selecciona una opción: ")

def main():
    if obtener_clave() is None:
        print("No hay clave configurada.")
        nueva_clave = input("Crea una clave nueva: ")
        establecer_clave(nueva_clave)
        print("Clave guardada con éxito.\n")

    clave_ingresada = input("Ingresa tu clave: ")

    if clave_ingresada != obtener_clave():
        print("Clave incorrecta.")
        return

    print("Acceso concedido.")

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            print("Tu saldo actual es:", obtener_saldo())
        elif opcion == "2":
            monto = float(input("¿Cuánto deseas retirar? "))
            saldo_actual = obtener_saldo()
            if monto <= saldo_actual:
                actualizar_saldo(saldo_actual - monto)
                print("Retiro exitoso. Nuevo saldo:", obtener_saldo())
            else:
                print("Saldo insuficiente.")
        elif opcion == "3":
            monto = float(input("¿Cuánto deseas pagar? "))
            saldo_actual = obtener_saldo()
            if monto <= saldo_actual:
                actualizar_saldo(saldo_actual - monto)
                print("Pago realizado. Nuevo saldo:", obtener_saldo())
            else:
                print("Saldo insuficiente para realizar el pago.")
        elif opcion == "4":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
