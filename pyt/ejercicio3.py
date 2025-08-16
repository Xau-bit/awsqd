total_comida = int(input("ingrese El Costo Total de la Comida-)"))

porsentaje_de_propinas = float(input("De cuanto le gustaria dar de propina"))

cuantas_personas = int(input("en esta mesa cuantos son >"))

resultado = (total_comida + ((porsentaje_de_propinas/100) * total_comida))/ cuantas_personas

print("en total el pago es de ", resultado)