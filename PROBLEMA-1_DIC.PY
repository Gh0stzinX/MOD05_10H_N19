dici={"Nome":"Ana",
      "Idade": 17,
      "Curso": "Gpsi"
      }
#Primeira forma de imprimir o dicionário
print(dici)
#Segunda forma de imprimir o dicionário
for chave, valor in dici.items():
    print(chave+":"+str(valor))