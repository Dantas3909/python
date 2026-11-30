frase = str(input("Digite uma frase: ")).strip() # o .strip() remove os espaços em branco no início e no final da string

print(f"A letra A aparece {frase.lower().count('a')} vezes.") # o .lower() transforma a string em minúscula, e o .count() conta quantas vezes a letra "a" aparece na string. Retorna um número inteiro.

print(f"A primeira letra A apareceu na posição {frase.lower().find('a') + 1}.") # o .lower() transforma a string em minúscula, e o .find() encontra a posição da primeira letra "a" na string. Retorna um número inteiro. Adicionamos +1 para que a contagem comece do 1 ao invés do 0.

print(f"A última letra A apareceu na posição {frase.lower().rfind('a') + 1}.") # o .lower() transforma a string em minúscula, e o .rfind() encontra a posição da última letra "a" na string. Retorna um número inteiro. Adicionamos +1 para que a contagem comece do 1 ao invés do 0.