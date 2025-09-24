# Programa: Clasificador de Números

#Crisandro Nuñez Cabrera-Matricula:24-SISN-2-053

# Función que determina si un número es par o impar
# ----------------------------
def clasificar_numero(numero):
    if numero % 2 == 0:
        return f"El número {numero} es PAR."
    else:
        return f"El número {numero} es IMPAR."

def main():
    print("Bienvenido al clasificador de números")
    
    # Usamos un bucle para permitir varias clasificaciones
    while True:
        try:
            # Entrada de datos
            num = int(input("Escribe un número entero: "))
            
            # Uso de la función con condición
            resultado = clasificar_numero(num)
            print(resultado)
        except ValueError:
            print("Debes escribir un número válido.")
            continue
        
        # Preguntar si el usuario quiere continuar
        opcion = input("¿Quieres clasificar otro número? (s/n): ").lower()
        if opcion != "s":
            print("Gracias por usar el clasificador. ¡Hasta luego!")
            break


# ----------------------------
# Punto de entrada del programa
# ----------------------------
main()
