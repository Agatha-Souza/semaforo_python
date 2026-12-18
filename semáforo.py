cor = ""

while cor != "verde" and cor != "amarelo" and cor != "vermelho":
  cor = input('Qual é a cor do semaforo? ').strip().lower()
  if cor == "verde":
   print('Pode Atravessar')

  elif cor == "amarelo": 
   print('Atenção!')

  elif cor == "vermelho":
   print('Pare!')

  else:
   print('Cor inválida. Por favor, insira verde, amarelo ou vermelho.')
