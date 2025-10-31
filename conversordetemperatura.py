def fahr_to_celsius(temp):
    """
    Função que recebe como argumento uma temperatura
    em Fahrenheit e converte ela para Celsius
    """
    return ((temp - 32) * (5/9))

print(fahr_to_celsius(10))
print(fahr_to_celsius(90))
print(fahr_to_celsius(45))

