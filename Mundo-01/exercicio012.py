from random import randint
from time import sleep

# 41
computador = randint(0,20)
print('Vou pensar em um número entre 0 e 20. Tente adivinhar... ')
jogador = int(input('Em que número eu estou pensando? '))
print('PROCESSANDO...')
sleep(3)
if jogador == computador:
    print(f'Parabéns, você acertou! O número que eu estou pensando é o {computador}.')
else:
    print(f'Que pena, você errou! Meu número não é {jogador}, e sim o {computador}.\n')

# 42
vel = float(input('Qual é a velocidade do carro? '))
if vel <=80:
    print('Você está dentro da velocidade permitida!')
else:
    multa = (vel - 80) * 7
    print(f'Você foi multado em R$ {multa:.2f} reais.\n')

# 43
n1 = int(input('Digite um número: '))
resultado = n1 % 2
if resultado == 0:
    print(f'Que legal! O número {n1} é PAR.')
else:
    print(f'Que bacana! O número {n1} é ÍMPAR.\n')

# 44
distancia = float(input('Digite a distância da sua viagem: '))
print(f'Você está prestes a começar uma viagem de {distancia}km.')
if distancia <=200:
    preco = distancia * 0.50
    print(f'Você vai pagar R$ {preco:.2f} ')
else:
    preco = distancia * 0.45
    print(f'E você recebeu um desconto e vai pagar apenas R$ {preco:.2f} \n')

# 45
from datetime import date # importa a data atual do computador
ano = int(input('Que ano você quer analisar? Coloque 0 para analisar o ano atual: '))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 !=0 or ano % 400 == 0:
    print(f'{ano} é um ano bissexto!')
else:
    print(f'{ano} é um ano comum!\n')

# 46
nume1 = int(input('Digite um primeiro número: '))
nume2 = int(input('Digite um segundo número: '))
nume3 = int(input('Digite um terceiro número: '))

menor = nume1 # Verificando quem é o menor
if nume2<nume1 and nume2<nume3:
    menor = nume2
if nume3<nume1 and nume3<nume2:
    menor = nume3

maior = nume1 # Verificando quem é o maior
if nume2>nume1 and nume2>nume3:
    maior = nume2
if nume3>nume1 and nume3>nume2:
    maior = nume3

print(f'O menor valor digitado foi {menor}!')
print(f'O maior valor digitado foi {maior}!\n')

# 47
salario_funcionario = float(input('Digite seu sálario: '))
if salario_funcionario <= 1250:
    novo = salario_funcionario + (salario_funcionario * 15 / 100)
else:
    novo = salario_funcionario + (salario_funcionario * 10 / 100)
print(f'Quem ganhava R$ {salario_funcionario:.2f} reais, passa a ganhar R$ {novo:.2f} reais.\n')

# 48
r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima PODEM FORMAR triângulo!')
else:
    print('Os segmentos acima NÃO FORMAM triângulo!')
