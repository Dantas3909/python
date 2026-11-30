nome = input("Qual é o seu nome? ")
print("Analisando seu nome...")
print(f"seu nome em maiúsculas é {nome.upper()}")
print(f"seu nome em minúsculas é {nome.lower()}")
print(f"O total de letras do seu primeiro nome é {len(nome.split()[3])}")
#Como o Python executa a linha 5 (de dentro para fora):
# 1. nome.split() -> divide o texto pelos espaços e cria uma lista de palavras (ex: ["Ana", "Maria"])
# 2. [0]-> pega o primeiro item dessa lista, pois o índice começa em 0 (ex: "Ana")
# 3. len(...)-> conta quantos caracteres/letras tem esse primeiro nome (ex: 3)
# 4. f"..." -> f-string que insere o resultado da contagem dentro do texto
# 5. print(...)-> exibe a mensagem final no terminal