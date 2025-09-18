# Mostramos un mensaje y Leemos el primer numero
num1 = input("Ingresa el primer numero: ")

# Mostramos un mensaje y Leemos el segundo numero
num2 = input("Ingresa el segundo numero: ")

# Hacemos la operacion matematica SUMA
resultado = int(num1) + int(num2)
print (f"El resultado de la suma es: {resultado}")

# Solicitamos dos números y realizamos la resta
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
resultado = int(num1) - int(num2)
print (f"El resultado de la resta es: {resultado}")

# Solicitamos dos números y realizamos la multiplicación
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
resultado = int(num1) * int(num2)
print (f"El resultado de la multiplicacion es: {resultado}")

# Solicitamos dos números y realizamos la división
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
resultado = int(num1) / int(num2)
print (f"El resultado de la division es: {resultado}")

# Solicitamos dos números y calculamos el módulo (residuo de la división)
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
resultado = int(num1) % int(num2)
print (f"El resultado de la modulo es: {resultado}")


# Solicitamos tres números y realizamos la suma de los tres
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
num3 = input("Ingresa el tercer numero: ")
resultado = int(num1) + int(num2) + int(num3)
print(f"El resultado de la suma de los tres numeros es: {resultado}")

# Calculadora que permite elegir la operación a realizar
num1 = input("Ingresa el primer numero: ")
num2 = input("Ingresa el segundo numero: ")
operacion = input("Elige la operacion (+, -, *, /, %): ")

# Se evalúa la operación seleccionada y se realiza el cálculo correspondiente
if operacion == "+":
    resultado = int(num1) + int(num2)
    print(f"El resultado de la suma es: {resultado}")
elif operacion == "-":
    resultado = int(num1) - int(num2)
    print(f"El resultado de la resta es: {resultado}")
elif operacion == "*":
    resultado = int(num1) * int(num2)
    print(f"El resultado de la multiplicacion es: {resultado}")
elif operacion == "/":
    if int(num2) != 0:
        resultado = int(num1) / int(num2)
        print(f"El resultado de la division es: {resultado}")
    else:
        print("Error: No se puede dividir por cero.")
elif operacion == "%":
    if int(num2) != 0:
        resultado = int(num1) % int(num2)
        print(f"El resultado del modulo es: {resultado}")
    else:
        print("Error: No se puede calcular el modulo con divisor cero.")
else:
    print("Operacion no valida.")