import random
senha_cartão=random.randint(1000,9999)
total_gasto=[]
saldo_cartao=0
def menuPT():
    print("-= MENU EM PT =-")
    print("1 - Saque de dinheiro")
    print("2 - Deposito de dinheiro")
    print("3 - Ver saldo bancario")
    print("4 - Empréstimo de dinheiro")
    print("5 - Criar cartão")
    print("6 - Compra com cartão")
    print("7 - Pagar fatura")
    print("8 - Sair do programa")
def menuEN():
    print("-= MENU IN EN =-")
    print("1 - Cash withdrawal")
    print("2 - Cash deposit")
    print("3 - Check bank balance")
    print("4 - Money loan")
    print("5 - Creat card")
    print("6 - Purchase with card")
    print("7 - Pay invoice")
    print("8 - Exit the program")
def menuES():
    print("-= MENÚ EN ES =-")
    print("1 - Retiro de dinero")
    print("2 - Depósito de dinero")
    print("3 - Ver saldo bancario")
    print("4 - Préstamo de dinero")
    print("5 - Crear tarjeta")
    print("6 - Compra con trajeta")
    print("7 - Pagar factura")
    print("8 - Salir del programa")
def criar_cartao():
    titular=input("Qual o primeiro e ultimo nome do titular?:")
    limite=int(input("Qual o limite desejado do cartão?:"))
    saldo_cartao=limite
    print(f"Essa e a senha do seu cartão -={senha_cartão}=-")
    dados_cartao={"Titular":f"{titular}","Limite":f"{limite}","Senha":f"{senha_cartão}"}
    print("CARTÃO CRIA COM SUCESSO!!")
    print(f"Os dados do cartão são: {dados_cartao}")
def compra():
    valor=int(input("Qual o valor da compra??"))
    if valor <=0:
        print("Valor da compra invalido")
        while valor <= 0:
            valor=int(input("Qual o valor da compra??"))
            print("Valor da compra invalido")
    else:
        total_gasto.append(valor)
        verificação_senha=int(input("Qual a senha do cartão para prosseguir com a compra??"))
        if verificação_senha!=senha_cartão:
            print("Senha invalida, tente novamente!!")
            verificação_senha=int(input("Qual a senha do cartão para prosseguir com a compra??"))
        if verificação_senha==senha_cartão:
            print("SENHA CORRETA!!")
    print(total_gasto)
def pagar():
    fatura=sum(total_gasto)
    print(f"A fatura do cartao e de {fatura} €")
    if saldo_bancario < fatura:
        print("Vc não possui saldo o suficiente para efeturar o pagamento da fatura!!")
    else:
        saldo_final=saldo_bancario - fatura
        print(f"FATURA PAGA COM SUCESSO!! -- Seu saldo final e de {saldo_final}")
        print(f"O saldo bancario atual e de {saldo_final} €")
def adicionar_usuario():
    nome=input("Qual seu nome de usuario?:")
    senha=input("Qual sua senha?:")
    saldo_bancario=int(input("Qual seu saldo bancario?:"))
    saldo=saldo_bancario
    senha_cadastro=senha
    dados={"nome":f"{nome}","senha":f"{senha}"}
    print("Otimo cadastro completo, seu dados são:",dados)
    verificacao=(input("Qual a senha de acesso??"))
    while verificacao != senha:
        print("-= SENHA INCORRETA =-")
        verificacao=(input("Qual a senha de acesso??"))
     
print("-= BEM VINDO AO BANCO MUNDIAL =-")
print("-= VAMOS COMEÇAR COM O SEU CADASTRO =-")

adicionar_usuario()

lingua=input("Qual lingua deseja ser atendido? -- In which language would you like to be assisted? -- ¿En qué idioma desea ser atendido? -- [PT - EN - ES]").upper()
x=True
if lingua=="PT":

    while x:
        print("-= Olá, sou a inteligencia por tras do funcionamento é atendimentos dos clientes do banco, eu o ajudarei em todos seu processo de atendimento, qualquer ajuda estarei disponivel =-")
        menuPT()
        Opcao=int(input("Qual operação deseja realizar?:"))
        
        if Opcao == 1:
            saque=int(input("Quanto deseja sacar??"))
            if saque > saldo:
                print("Você não possui saldo o suficiente!!")
            else:
                saldo= saldo - saque
                print(f"Seu salto final apos a relização da operação e de {saldo}")
    
        if Opcao == 2:
            deposito=int(input("Qual o valor que deseja depositar??"))
            saldo= saldo + deposito
            print(f"Seu saldo final apos a realizaçao da operaçao e de {saldo}")
            
        if Opcao == 3:
            print(f"Seu saldo bancario e de {saldo}")
            
        if Opcao == 4:
            print("Nosso banco aplica um taxa de iof de 0,38%")
            emprestimo=int(input("Qual valor seja pegar emprestado?:"))
            valor_pagar= emprestimo+emprestimo * 0.038
            valor_mensal=valor_pagar/12
            saldo= saldo+valor_pagar
            print(f"No final do perio de empréstimo de dinheiro o valor a pagar e de {valor_pagar}, com um valor mensal a pagar de {valor_mensal}")
        
        if Opcao == 5:
            criar_cartao() 
        if Opcao == 6:
            compra()
        if Opcao == 7:
            pagar() 
        if Opcao == 8:
            print("O PROGRAMA ENCERROU")
            x=False   

y=True
if lingua== "EN":
    while y: 
        print("Hello, I am the intelligence behind the operation and customer service of the bank, I will help you in your entire service process, I will be available for any assistance.")
        menuEN()
        Opcao=int(input("Which operation do you want to perform?"))
        
        if Opcao == 1:
            saque=int(input("How much do you want to withdraw?"))
            if saque > saldo:
                print("You do not have enough balance!!")
            else:
                saldo= saldo - saque
                print(f"Your final jump after carrying out the operation is of {saldo}")
        
        if Opcao == 2:
            deposito=int(input("What amount do you want to deposit??"))
            saldo= saldo + deposito
            print(f"Your final balance after completing the transaction is {saldo}")
            
        if Opcao == 3:
            print(f"Your bank balance is {saldo}")
            
        if Opcao == 4:
            print("Our bank applies an IOF rate of 0.38%")
            emprestimo=int(input("What amount is to borrow?:"))
            valor_pagar= emprestimo+emprestimo * 0.038
            valor_mensal=valor_pagar/12
            saldo= saldo+valor_pagar
            print(f"At the end of the money loan period, the amount to be paid is {valor_pagar}, with a monthly amount to pay of {valor_mensal}")          

        if Opcao == 5:
            criar_cartao() 
        if Opcao == 6:
            compra()
        if Opcao == 7:
            pagar() 
        if Opcao == 8:
            print("THE PROGRAM ENDED") 
            y=False

z=True        
if lingua== "ES":
    while z:
        print("Hola, soy la inteligencia detrás de la operación y el servicio al cliente del banco, te ayudaré en todo tu proceso de servicio, estaré disponible para cualquier asistencia.")
        menuES()
        Opcao=int(input("¿Qué operación desea realizar?"))
        
        if Opcao == 1:
            saque=int(input("¿Cuánto quieres retirar??"))
            if saque > saldo:
                print("No tienes suficiente saldo!!")
            else:
                saldo= saldo - saque
                print(f"Tu salto final después de realizar la operación es de {saldo}")
                
        if Opcao == 2:
            deposito=int(input("¿Qué cantidad quieres depositar?"))
            saldo= saldo + deposito
            print(f"Su saldo final después de completar la transacción es {saldo}")
            
        if Opcao == 3:
            print(f"Tu saldo bancario es {saldo}")
            
        if Opcao == 4:
            print("Nuestro banco aplica una tasa de IOF del 0,38%")
            emprestimo=int(input("¿Qué cantidad se va a pedir prestada?"))
            valor_pagar= emprestimo+emprestimo * 0.038
            valor_mensal=valor_pagar/12
            saldo= saldo+valor_pagar
            print(f"Al final del período del préstamo de dinero, la cantidad a pagar es {valor_pagar}, con un monto mensual a pagar de {valor_mensal}")

        if Opcao == 5:
            criar_cartao() 
        if Opcao == 6:
            compra()
        if Opcao == 7:
            pagar() 
        if Opcao == 8:
            print("EL PROGRAMA HA FINALIZADO") 
            z=False 

    
