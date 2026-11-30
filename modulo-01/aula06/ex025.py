nome = str(input("Digite seu nome completo: ")).strip() # o .strip() remove os espaços em branco no início e no final da string
print("Analisando seu nome...")
print(f"Seu nome tem silva? {'silva' in nome.lower()}") # o .lower() transforma a string em minúscula, e o in verifica se a palavra "silva" está na string. Retorna True ou False.