# listas
lista_nova = []
nomes = ["Kevin, Erick, Guilerme, Junior"]
print(nomes[0]) # primeiro item da lista

nomes.append("Zé") # adiciona informações na lista
print(nomes)

# dicionario

# dicionario = {chave: valor, chave: valor}
idades = {"Kevin": 19, "Erick": 19, "Guilerme":18, "Junior":38}
print(idades["Kevin"]) # pega informação no dicionario -> diicionario[chave]
idades["Zé"] = 19 # adicionando uma informação
idades["Kevin"] = 19 # editando

# role = quemé o usuario
# content = conteudo da mensagem
mensagem1 = {"usuario": "IA", "texto": "Bora aprender Python"}
mensagem2 = {"usuario": "IA", "texto": "Bora sim, aprender Python"}
mensagem3 = {"usuario": "IA", "texto": "Então vamos aprender Python"}

lista_mensagens = [mensagem1, mensagem2, mensagem3]

nova_mensagem = {"role": "user","content": "opa, agora nora botar Python pro jogo"}
lista_mensagens.append(nova_mensagem)

print(lista_mensagens)