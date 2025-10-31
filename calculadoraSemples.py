n1= float(input("Digite o primeiro numero: "))
operador= str(input("Informe a operação: +, -, *, /, %: "))
n2= float(input("Digite o segundo numero: "))

if operador == "+":
    print("Resultado: ", n1 + n2)
elif operador == "-":
    print("Resultado: ", n1 - n2)
elif operador == "*":
    print("Resultado: ", n1 * n2)
elif operador == "/":
    print("Resultado: ", n1 / n2)
elif operador == "%":
    print("Resultado: ", n1 % n2)
