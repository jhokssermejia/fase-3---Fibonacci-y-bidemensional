#Definición de variables
inicio = 0
num_2 = 1
resultado = 1
contador = 1
print("Número Fibonacci")
#Usuario ingresa el número a mostrar
numeroUsuario = float(input("Por favor ingresa un número mayor que 0 -> "))
#Condicional para verificar que el número ingresado por el usuario sea positivo
if numeroUsuario > 0:
    #
    while contador <= numeroUsuario:
        
        resultado = inicio + num_2 
        num_2 = inicio
        inicio = resultado
        contador = contador +1
    
        
        print("->", resultado)
else:
    print("Valor inválido")
    