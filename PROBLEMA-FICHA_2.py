Dias_semana={1: "Domingo",
             2: "Segunda",
             3: "Terça",
             4: "Quarta",
             5: "Quinta",
             6: "Sexta",
             7: "Sabado"}
meses_ano={
    1:'janeiro',
    2:'fevereiro', 
    3:'março', 
    4:'april', 
    5:'maio', 
    6:'junho', 
    7:'julho',
    8:'agosto',
    9:'setembro',
    10:'outubro',
    11:'novembro',
    12:'dezembro'
}

erro=True
while erro:
    data=input('data em formato DS/DM/M/A: ').split("/")
    if len(data)!=4:
        print('formato da data invalida')
    else:
        data=list(map(int,data)) # só funciona se os valores da lista data forem inteiros 
        if data[0]<1 or data[0]>7:
            print("dia da semana invalida")
        elif data[1]<1 or data[1]>31:
            print("dia do mes invalido")
        elif data[2]<1 or data[2]>12:
            print("numero do mes invalido")
        elif data[3]<1:
            print("Ano invalido")
        else:
            print(f'{Dias_semana[data[0]]},{data[1]} de {meses_ano[data[2]]} de {data[3]}')