while True:
    cor = input("Qual é a cor do semáforo? ").strip().lower()
    if cor in ("verde", "amarelo", "vermelho"):
        break
    print("Cor inválida. Por favor, insira verde, amarelo ou vermelho.")

if cor == "verde":
    print("Pode Atravessar!")
elif cor == "amarelo":
    print("Atenção!")
elif cor == "vermelho":
    print("Pare !")