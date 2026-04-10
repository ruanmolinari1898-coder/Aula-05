numero = int(input('Informe o número: '))

match numero:
    case numero if numero < 0:        
        print('Negativo')
    case numero if numero > 0:
        print('Positivo')
    case _:
        print('Neutro')

        