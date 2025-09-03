# Import diversificados
import random
import emoji  # pode instalar módulos pelo python.org

# 29
n1 = random.randint(1, 200)
print(f'Gerador de número aleatório: {n1}\n')

# 30
print('Sorteio da escola!')
alu1 = input('Aluno 01: ')
alu2 = input('Aluno 02: ')
alu3 = input('Aluno 03: ')
alu4 = input('Aluno 04: ')
alu5 = input('Aluno 05: ')
opcoes = [alu1, alu2, alu3, alu4, alu5]
aleatorio = random.choice(opcoes)
print(f'O vencedor é: {aleatorio}\n')

# 31
print('A ordem dos ganhadores!')
fin1 = input('Finalista 01: ')
fin2 = input('Finalista 02: ')
fin3 = input('Finalista 03: ')
fin4 = input('Finalista 04: ')
fin5 = input('Finalista 05: ')
lis = [fin1, fin2, fin3, fin4, fin5]
random.shuffle(lis)  # Posso importar shuffle e não precisar mais usar random
print(f'Primeiro: {lis[0]} | Segundo: {lis[1]} | Terceiro: {lis[2]} | Quarto: {lis[3]} | Quinto: {lis[4]}\n')

# 32
print(emoji.emojize('Você gosta de emojis?\n:ghost: :grinning_cat: :black_cat: :panda: :pizza: :rocket: :rainbow:\n'))