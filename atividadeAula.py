print("NOSSA PRIMEIRA CALCULADORA") # O comando print imprime na tela um texto predefinido ou um valor de uma variavel

numero01 = float(input("Insira o primeiro número: ")) # O comando input coleta um valor dado pelo usuario e o atribui a variavel dada, no caso ambos numeros 1 e 2
numero02 = float(input("Insira o segundo número: "))

resultadoSoma = numero01 + numero02 # Soma dos valores enviados pelo usuario
print(f"O resultado da soma é: {resultadoSoma}")

resultadoSubtracao = numero01 - numero02 # Subtração dos valores enviados pelo usuario
print(f"O resultado da subtração é: {resultadoSubtracao}")

resultadoMultiplicacao = numero01 * numero02 # Multiplicação dos valores envidados pelo usuario
print(f"O resultado da multiplicação é: {resultadoMultiplicacao}")

resultadoDivisao = numero01 / numero02 # Divisão dos valores enviados pelo usuario
print(f"O resultado da divisão é: {resultadoDivisao}")