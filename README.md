# atividade.py

Estruturas Utilizadas
while

O jogo utiliza um loop while True: para continuar pedindo palpites ao usuário até que ele acerte o número ou decida sair. O while é adequado aqui porque o número de tentativas é indefinido.

break e continue

break foi usado para encerrar o jogo quando o usuário acerta o número secreto ou decide sair digitando "sair".

continue foi usado para pular o restante do código e reiniciar o loop caso a entrada do usuário seja inválida (ex.: texto vazio ou número fora do intervalo).

Validação de Entrada

Antes de converter o input do usuário em inteiro, o programa verifica:

Se o usuário digitou "sair" para encerrar.

Se o input não está vazio.

Se o input é um número inteiro (isdigit()).

Se o número está dentro do intervalo permitido (1 a 20).

Essas validações garantem que o programa não quebre com entradas inválidas.

Estruturas de Decisão (if, elif, else)

O programa organiza suas decisões da seguinte forma:

if chute == numero_secreto: → Verifica se o usuário acertou.

elif chute < numero_secreto: → Informa que o número secreto é maior.

else: → Informa que o número secreto é menor.

Outros if separados lidam com validação de entrada.