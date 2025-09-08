def calculadora():
    # Se solicita al usuario ingresar el primer número
    num_uno = int (input ("Ingrese el primer número: "))

    # Se solicita al usuario la operación
    print("Las operaciones a realizar son las siguientes: 0.Suma, 1.Resta, 2.Dividir, 3.Multiplicar")
    operator = input("Seleccione la operación a realizar indicando su número correspondiente: ")

    # Se solicita al usuario ingresar el segundo número
    num_dos = int(input("Ingrese el segundo número: "))

    if operator == '0':
        return num_uno + num_dos
    
    elif operator == '1':
        return num_uno - num_dos
    
    elif operator == '2':
        if num_dos == 0:
            return "No se pudo realziar la accion, no es posible dividir entre 0"
        else:
            return num_uno / num_dos
        
    elif operator == '3':
        return num_uno * num_dos

    else:
        return "No se pudo realizar la operación"
resultado = calculadora()
print("El resultado es: ", resultado)