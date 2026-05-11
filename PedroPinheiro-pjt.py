import random
usuarios={}
 
# VALIDAÇÕES
 
def validarNumero(msg):
    valor=input(msg)
    while not valor.isdigit():
        print("Erro: apenas números!")
        valor=input(msg)
    return int(valor)
 
def validarTexto(msg):
    texto=input(msg).strip()
    while texto=="":
        print("Erro: não pode estar vazio!")
        texto=input(msg).strip()
    return texto
 
# USUÁRIO
 
def criarUsuario():
    print("\n--- CRIAR USUÁRIO ---")

    nome=validarTexto("Nome de usuário: ")
 
    if nome in usuarios:
        print("Usuário já existe!")
        return
 
    senha=validarTexto("Senha: ")
 
    usuarios[nome]={
        "senha":senha,
        "saldo":0,
        "cartao":None,
        "gastos":[]
    }
 
    print("Usuário criado com sucesso!")
 
def login():
    print("\nLOGUIN")
 
    nome=validarTexto("Usuário: ")
 
    if nome not in usuarios:
        print("Usuário não encontrado!")
        return None
 
    senha=input("Senha: ")
 
    while senha!=usuarios[nome]["senha"]:
        print("Senha incorreta!")
        senha=input("Senha: ")
 
    print("Login feito com sucesso!")
    return nome
 
# OPERAÇÕES
 
def depositar(user):
    valor=validarNumero("Valor: ")
    usuarios[user]["saldo"]+=valor
    print(f"Saldo: {usuarios[user]['saldo']}€")
 
def sacar(user):
    valor=validarNumero("Valor: ")
 
    if valor>usuarios[user]["saldo"]:
        print("Saldo insuficiente!")
    else:
        usuarios[user]["saldo"]-=valor
        print(f"Saldo: {usuarios[user]['saldo']}€")
 
def verSaldo(user):
    print(f"Saldo: {usuarios[user]['saldo']}€")
 
def emprestimo(user):
    valor=validarNumero("Valor do empréstimo: ")
 
    total=valor+valor*0.03 #mudar o valor
    mensal=total/12
 
    usuarios[user]["saldo"]+=valor
 
    print(f"Total a pagar: {total:.2f}€")
    print(f"Mensalidade: {mensal:.2f}€")
 
# CARTÃO
 
def criarCartao(user):
    nome=validarTexto("Nome do titular: ")
    limite=validarNumero("Limite: ")
    senha=random.randint(1000, 9999)
 
    usuarios[user]["cartao"]={
        "titular":nome,
        "limite":limite,
        "senha":senha
    }
 
    print(f"Cartão criado!! A senha é: {senha}")
 
def comprar(user):
    cartao=usuarios[user]["cartao"]
 
    if cartao is None:
        print("Crie um cartão primeiro!")
        return
 
    valor=validarNumero("Valor da compra: ")
 
    senha=validarNumero("Senha do cartão: ")
    while senha!=cartao["senha"]:
        print("Senha incorreta!!")
        senha=validarNumero("Senha do cartão: ")
 
    usuarios[user]["gastos"].append(valor)
    print("Compra realizada!!")
 
def pagarFatura(user):
    gastos=usuarios[user]["gastos"]
 
    if len(gastos)==0:
        print("Sem fatura...")
        return
 
    fatura=sum(gastos)
    print(f"Fatura: {fatura}€")
 
    if usuarios[user]["saldo"]<fatura:
        print("Saldo insuficiente!!!")
    else:
        usuarios[user]["saldo"]-=fatura
        usuarios[user]["gastos"].clear()
        print("Fatura paga")
        print(f"Saldo: {usuarios[user]['saldo']}€")
 
# ------------------ MENU ------------------
 
def menu(user):
    x = True
    while x:
        print("\n---== BANCO ==---")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Ver saldo")
        print("4 - Empréstimo")
        print("5 - Criar cartão")
        print("6 - Comprar")
        print("7 - Pagar fatura")
        print("8 - Sair")
 
        op=input("> ")
 
        if op=="1":
            depositar(user)
        elif op=="2":
            sacar(user)
        elif op=="3":
            verSaldo(user)
        elif op=="4":
            emprestimo(user)
        elif op=="5":
            criarCartao(user)
        elif op=="6":
            comprar(user)
        elif op=="7":
            pagarFatura(user)
        elif op=="8":
            print("Logout")
            x = False
        else:
            print("Opçao invalida!!")
 
# SISTEMA

def sistema():
    y= True
    while y:
        print("\nSISTEMA")
        print("1 - Criar usuario")
        print("2 - Login")
        print("3 - Sair")
 
        op=input("> ")
 
        if op=="1":
            criarUsuario()
        elif op=="2":
            user=login()
            if user:
                menu(user)
        elif op=="3":
            print("Encerrado.")
            y= False
        else:
            print("Inválido")
 
# programa
sistema()