# Pedir ao usuario a quantidade de Km percorrido e o consumo de gasolina
# Gasolina: Valor em Km/l -- Etanol: 70% em comparação a Gasolina Valor em km/l

print("---Atividade de IPE--- \nCalculadora de consumo de Gasolina \nE logo em seguida consumo de Etanol")

quilometro = float(input("Informe quantos Quilometros foram percorridos: ")) # Pede o valor de Km
gasolina = float(input("Informe quanta Gasolina foi gasta neste percurso: ")) # Pede o valor de L
resultadoGasolina = quilometro / gasolina # Efetua Km/L

print(f"Consumo da Gasolina: {resultadoGasolina} Km/l.") # Devolve o resultado ao usuario

resultadoEtanol = resultadoGasolina * 0.7 # Etanol equivale a 70% da Gasolina

print(f"Consumo do Etanol: {resultadoEtanol} Km/l.")