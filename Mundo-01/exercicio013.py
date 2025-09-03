# CORES: style, text, back

print('\033[0;30;47mOlá Mundo!\033[m') #\033[m no final corta a cor
print('\033[4;31;46mOlá Mundo!\033[m')
print('\033[1;32;45mOlá Mundo!\033[m')
print('\033[7;33;44mOlá Mundo!\033[m')
print('\033[0;34;43mOlá Mundo!\033[m')
print('\033[4;35;42mOlá Mundo!\033[m')
print('\033[1;36;41mOlá Mundo!\033[m')
print('\033[7;37;40mOlá Mundo!\033[m')
print('\033[37mOlá Mundo!\033[m\n')
# STYLE (ESTILO DE FONTE)
# TEXT (MUDA A COR DO TEXTO)
# BACK (REALÇA O FUNDO DO TEXTO)

# Exemplos
print('\033[0;31;40mOlá, Kelly!\033[m') # texto todo
print('Que saudades, \033[4;36;40mKelly\033[m!') # apenas uma parte do texto
print(f'Continue os estudos, \033[0;30;41mKelly\033[m!\n') # usando f-string

nome = str(input('Digite seu nome: '))
cores = {'limpa':'\033[m',
         'cor_ciano':'\033[36m',
         'fundo_branco':'\033[30;47m'}

print(f'Espero que você consiga ser alguém, {cores["cor_ciano"]}{nome}{cores["limpa"]}!')