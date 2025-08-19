import re

from win32comext.adsi.adsicon import ADS_EXT_MINEXTDISPID

while True:
    entrada = input('Digite o seu nome completo, idade e altura (ex: Maria Clara 25 1.65): ').split()

    try:
        # Verifica se há pelo menos 3 partes na entrada
        if len(entrada) < 3:
            raise IndexError

        idade = int(entrada[-2])
        altura = float(entrada[-1])
        nome = " ".join(entrada[:-2])

         # Valida se o nome contém apenas letras e espaços
        if not re.fullmatch(r'[A-Za-zÀ-ÿ\s]+', nome):
            print('❌ Nome inválido. Use apenas letras e espaços, sem números ou símbolos como ".", ",", "@" etc.\n')
            continue

        # Valida a idade
        if not (0 <= idade <= 120):
            print('Idade inválida. Digite uma idade entre 0 e 120 anos.\n')
            continue

        # Valida a altura
        if not (0.5 <= altura <= 2.5):
            print('Altura inválida. Digite uma altura entre 0.5 m e 2.5 m.\n')
            continue

        # Exibe resultado final
        print(f'\n Meu nome é {nome.upper()}, tenho {idade} anos de idade e minha altura é {altura:.2f} m.')
        break  # Finaliza o loop se tudo estiver válido

    except (IndexError, ValueError):
        print('Entrada inválida! Digite no formato: nome completo, idade e altura (ex: João da Silva 30 1.75)\n')
