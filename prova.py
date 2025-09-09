imc=print("calculo de IMC")

nome=input('digite o nome:')
peso_kg=float(input('digite o peso em quilograma:'))
altura=float(input('digite sua altura:'))

resultado = peso_kg / (altura*altura)

if resultado <= 18.5:
    print(nome,'seu IMC é igual a', resultado, 'esta abaixo do peso')

elif resultado > 18.5 and resultado < 24.9:
    print(nome,'seu IMC é igual a', resultado, 'esta com peso normal')

elif resultado > 25.0 and resultado < 29.9:
    print(nome,'seu IMC é igual a', resultado, 'esta sobrepeso')     

elif resultado > 30.0 and resultado < 34.9:
    print(nome,'seu IMC é igual a', resultado, 'esta em nivel de obesidade grau 1') 

elif resultado > 35.0 and resultado < 39.9:
    print(nome,'seu IMC é igual a', resultado, 'esta em nivel de obesidade grau 2')

else:
    print(nome,'seu IMC é igual a', resultado, 'esta em nivel de obesidade grau 3') 