cidade = input("Digite o nome da cidade: ").strip()# o .strip() remove os espaços em branco no início e no final da string
print(cidade[:5].upper() == "SANTO") # o .upper() transforma a string em maiúscula, e o [:5] pega os 5 primeiros caracteres da string.
# O == compara se os 5 primeiros caracteres da string são iguais a "SANTO" e retorna True ou False.