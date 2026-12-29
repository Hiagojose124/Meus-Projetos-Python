#Calculadora de Media - projeto Proprio
#Feito por: Hiago josé da costa araujo
#Data: 30/11/2026


nota1 = float(input('Digite o primeiro valor: '))
nota2 = float(input('Digite o segundo valor: '))
media = (nota1 + nota2) / 2
if media < 7:
    print('Você esta REPROVADO!!')
else:
    print('Você está APROVADO!!')
print('A nota final foi de {}'.format(media))


