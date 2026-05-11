nome=input("Nome da disciplina: ").strip().lower().capitalize()
nota=int(input("Nota da disciplina: "))
nota[nome]=nota
print(nota)