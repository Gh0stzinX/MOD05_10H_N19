notas={
    "Português" : 14,
    "Matematica" : 12,
    "Ingles" : 16,
    "Programação" : 13
}
disciplina=input("Qual a discilplina desejas verificar??")
if disciplina in notas:
    print(notas.values())
else:
    print("Materia não encotrada")