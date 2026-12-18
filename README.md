# Semáforo em Python

Programa que pergunta a cor do semáforo e responde com a ação
correta. _Feito para praticar os fundamentos de Python._

## O que ele faz

- Pergunta a cor do semáforo ao usuário
- Aceita verde, amarelo ou vermelho (Verde, VERDE, VeRdE,   verde  ...)
- Se a entrada for inválida, avisa e pergunta de novo, até receber uma cor válida
- Depois de validar, mostra a mensagem correspondente à cor

## Exemplo de uso

-----
Qual é a cor do semáforo? Verde
Pode atravessar!

Qual é a cor do semáforo? azul
Cor inválida. Por favor, insira verde, amarelo ou vermelho.
Qual é a cor do semáforo?   VERMELHO
Pare!

-----


## Conceitos praticados

- Laço while True com 'break' (Na v1 só o While)
- Condicionais if / elif (Na v1 usava 'else')
- Entrada de dados com input()
- Tratamento de texto com .strip() e .lower()
- Operador in para checar se um valor está em uma lista de opções
- Separação entre validação da entrada e resposta do programa

## Evolução do projeto

 Na versão 1, o while tinha uma condição composta
_(cor != "verde" and cor != "amarelo" and ...)_ e o if/elif/else ficava
dentro do laço. Na v2, separei a validação da resposta, deixando o código
mais limpo e fácil de ler.

## Próximo passo

- Trocar o if/elif por um dicionário de mensagens
- Ter alerta pra se tiver entrada vazia

