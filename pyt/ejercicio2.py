print("ingresa 3 notas")

numero1 = int(input(">"))
numero2 = int(input(">"))
numero3 = int(input(">"))

resultado = numero1 + numero2 + numero3

ResultadoFinal = resultado // 3

if ResultadoFinal >= 35:
    print("pasaste la materia")
else:
    print("no pasaste la materia")
print(f"El Promedio es: {ResultadoFinal}") 