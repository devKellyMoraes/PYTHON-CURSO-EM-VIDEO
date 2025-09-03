# 08: Operações Matemáticas
num1 = float(input('Digite um número: '))
num2 = float(input('Digite outro número: '))

print('=== RESULTADO ===\n')
adi = num1 + num2
sub = num1 - num2
mul = num1 * num2
div = num1 / num2
pot = num1 ** num2
div_int = num1 // num2
res_da_div = num1 % num2
print(f'Adição: {adi}\nSubtração: {sub}\nMultiplicação: {mul}\nDivisão: {div:.3f}\nPotência: {pot:.3f}\nDivisão Inteira: {div_int}\nResto da Divisão: {res_da_div}\n')

# 09
n1 = float(input('Digite um número: '))
n2 = float(input('Digite outro número: '))
soma1 = n1 + n2
print(f'A soma dos números digitados é {soma1}, sendo assim, o sucessor é {soma1+1} e o antecessor é {soma1-1}\n')

# 10
valor = float(input('Digite um valor: '))
print(f'O número digitado é {valor}, sendo assim, o dobro é {valor*2}, o triplo é {valor*3} e a raiz quadrada é {valor**(1/2):.3f}.\n')


# 11
prova1 = float(input('Primeiro dia de prova: '))
prova2 = float(input('Segundo dia de prova: '))
media = (prova1 + prova2) / 2
print(f'Dia 1: {prova1} pontos.\nDia 2: {prova2} pontos.\nMédia: {media:.2f} pontos.\n')

# 12
metros = float(input('Informe quantos metros tem a sua parede: '))
cm = metros*100
mm = metros*1000
print(f'A parede mede {metros}m, convertido dá {cm}cm e {mm}mm\n')

# 13
n1 = int(input('Digite um número, e abaixo vai ser informado a tabuada dele: '))
print(f'\n>>> TABUADA DE {n1} <<<')
print(f'{n1} x {1:2} = {n1*1}')
print(f'{n1} x {2:2} = {n1*2}')
print(f'{n1} x {3:2} = {n1*3}')
print(f'{n1} x {4:2} = {n1*4}')
print(f'{n1} x {5:2} = {n1*5}')
print(f'{n1} x {6:2} = {n1*6}')
print(f'{n1} x {7:2} = {n1*7}')
print(f'{n1} x {8:2} = {n1*8}')
print(f'{n1} x {9:2} = {n1*9}')
print(f'{n1} x {10} = {n1*10}\n')

# 14
carteira = float(input('Quantos reais você tem na carteira? R$ '))
print(f'Com base na sua carteira, e na cotação do dia 02/08/2025, você pode comprar:\n'
      f'DOLAR US${carteira / 5.54:.5f} | EURO €{carteira / 6.42:.5f} | IENE ¥{carteira / 0.037:.5f} | BITCOIN ₿{carteira / 628095.49:.5f}\n')

# 15
largura = float(input('Qual é a largura da parede: '))
altura = float(input('Qual é a altura da parede: '))
area = largura * altura
tinta = area / 2
print(f'Dimensão: {largura:.2f} x {altura:.2f}\nÁrea: {area:.2f}m²\nQuantidade de tinta: {tinta:.2f}\n')

# 16
preco = float(input('Valor do produto: R$ '))
porcentagem = 5
desconto = preco * (porcentagem / 100)
total_liquido = preco - desconto
print(f'Desconto: R$ {desconto:.2f}\nValor liquido: R$ {total_liquido:.2f}\n')

# 17
salario = float(input('Informe o seu salário atual: R$ '))
porcentagem = 15
aumento = salario * (porcentagem / 100)
salario_liquido = salario + aumento
print(f'Você recebeu um aumento de: {porcentagem}%\nPassará a receber: R$ {salario_liquido}\n')

# 18
celsius = float(input('Informe a temperatura atual em ºC: '))
fahrenheit = (celsius * 9) / 5 + 32
print(f'A temperatura de {celsius:.2f}ºC, corresponde a {fahrenheit:.2f}ºF\n')

# 19
dia = int(input('Quantos dias o carro foi alugado? '))
km = float(input('Quantos KM foram rodados? '))
custo = (dia * 60) + (km * 0.15)
print(f'O total a pagar é de R$ {custo:.2f}!\n')
