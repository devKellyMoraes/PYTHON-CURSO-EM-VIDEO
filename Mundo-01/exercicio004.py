# Formatação de strings com alinhamento

# 01 - Alinhamento básico
num = input('Digite um número: ')

print('|{}|'.format(num))         # Sem formatação
# Espaço de 20 caracteres (alinhado à direita por padrão)
print('|{:20}|'.format(num))
print('|{:>20}|'.format(num))     # Alinhado à direita (20 caracteres)
print('|{:<20}|'.format(num))     # Alinhado à esquerda (20 caracteres)
print('|{:^20}|'.format(num))     # Centralizado (20 caracteres)
print('|{:*^20}|'.format(num))    # Centralizado com preenchimento por *

print()  # Linha em branco para separar

# Quebra e junção de texto

# 01 - Quebrando o texto com \n
print('Eu estou estudando\nPython!\n')  # \n quebra a linha

# 02 - Juntando texto com end=''
print('Eu estou estudando', end=' ')   # end=' ' evita quebra de linha
print('Python')
