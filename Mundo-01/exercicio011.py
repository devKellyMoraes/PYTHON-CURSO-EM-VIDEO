# Condição com operador ternário (forma simplificada)
idade = int(input('Quantos anos você tem? '))
print('Menor de idade!' if idade <= 17 else 'Maior de idade!')
print('--FIM--\n')

# 39
nome = input('Qual é o seu nome: ').strip().capitalize()
if nome == 'Goku':
    print('Que nome lindo você tem!', end=' ')
else:
    print('Seu nome é tão comum!', end=' ')
print(f'Bom dia, {nome}!\n')

# 40
n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2) / 2
print(f'A sua média foi {m:.1f} pontos')
if m >= 6.0:
    print('A sua média foi boa! PARABÉNS!')
else:
    print('A sua média foi ruim! ESTUDE MAIS!')
