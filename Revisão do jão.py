numero = int(input("Digite um número:"))
nome = input("Insira seu nome:")

if numero > 2:
    x = 0
    while x < numero:
      print("Olá" + nome + "Seu número é maior que 2 ")
      x += 1
else:
      print("Seu número é menor que 2")