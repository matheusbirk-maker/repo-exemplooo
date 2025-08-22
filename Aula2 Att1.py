print ("Ligando...")
resposta = input("Ligação Atendida (s/n)?  ") 
while resposta == "n":
    resposta = input("Ligação Atendida (s/n)?  ")
    if resposta == "s":
        break
print ("Convide a pessoa para uma refeição.")
resposta = input("A pessoa aceitou o convite (s/n)?  ")
if resposta == "s":
    print("Ótimo! Comece uma amizade.")
else:
    print("Convide a pessoa para uma bebida")
    resposta = input("A pessoa aceitou o convite (s/n)?  ")
if resposta == "s":
    print("Ótimo! Peça se ela prefere café, chá ou chocolate")
    print("Comece uma amizade!")
else:
    for x in range(3):
        print("Pergunte interesse em algum assunto em comum")
        resposta = input("A pessoa gostou(s/n)?")
        if resposta == "s":
            print("Ótimo! Comece uma amizade.")
            break
    else:
        print("Não foi possível iniciar uma amizade.")