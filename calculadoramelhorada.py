

while True:
    operador = str(input("Informe a operação ou digite sair: +, -, *, /, %: "))

    if operador == "sair" :
        print("Encerrando calculadora!")
        break

    if operador not in ["+","-","/","*"]:
        print("Operador invalido!")
        continue

    n1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))

    if operador == "+":
        print("Resultado: ", (n1+n2))

    if operador == "-":
        print("Resultado: ", (n1-n2))

    if operador == "*":
        print("Resultado: ", (n1*n2))

    if operador == "/":
        print("Resultado: ", (n1/n2))

    if operador == "%":
        print("Resultado: ", (n1%n2))