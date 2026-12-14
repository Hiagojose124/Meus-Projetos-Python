# Projeto: Calculadora de Desconto
# Descrição: Programa que recebe o preço de um produto e calcula o valor final com 10% de desconto
#Desenvolvedor: Hiago josé
#Data: 14/12/2026

preco = float(input('Digite um preço R$'))
disconto = (preco * 10/100)
final = preco - disconto
print('O produto custa R${:.2f} com o desconto fica R${:.2f}'.format(preco, final))
