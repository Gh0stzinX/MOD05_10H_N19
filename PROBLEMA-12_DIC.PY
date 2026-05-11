agenda={}
def adicionarN():
    nome=input("Nome:")
    numero=input(f"Telefone de {nome}:")
    if nome in agenda:
        troca=input("Este nome ja tem um telefone salvo, deseja atualizar?: (s/n)").lower()  
        if troca=="s":
            agenda.setdefault(nome,numero)
        elif troca=="n":
            agenda[nome]=numero
            print("Contacto adicionado com sucesso ")
        else:
            print("A opção selecionada esta errada!!")
    else:
        agenda[nome]=numero
    
def procurarN():
    nome=input("Nome:")
    print(agenda.get(f"{nome}, não encontrado"))
    
def mostraN():
    print(agenda)
      
def menu(menu):
    print("-= MENU =-\n1 - Adicionar contacto\n2 - Procurar contacto\n3 - Mostrar todos os contactos\n4 - Sair")
    
    opcao=(input("Selecione a opção de 1 a 4"))
    if opcao=="1":
        adicionarN()
    elif opcao=="2":
        procurarN()
    elif opcao=="3":
        mostraN()

        
        

    

