# Contém exercícios 05 a 07 do Mundo 01

# 05
dia = input('Dia em que nasceu: ')
mes = input('Mês em que nasceu: ')
ano = input('Ano em que nasceu: ')
print(f'Então, seu aniversario é dia {dia} de {mes} de {ano}, né?\n')

# 06
numero_um = input('Digite um número: ') # Atenção: input() retorna texto, então nesse caso ele “junta” os números ao invés de somá-los.
numero_dois = input('Digite outro número: ')
soma = numero_um + numero_dois
print(f'A soma de {numero_um} + {numero_dois} é igual a {soma}?\n') 

# 07 
numero_um = int(input('Digite um valor: ')) # Soma correta com int()
numero_dois = int(input('Digite outro valor: '))
soma = numero_um + numero_dois
print(f'{numero_um} + {numero_dois} é igual a {soma}.\n')
