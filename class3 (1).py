print("Registro de plásticos")

# Contadores
reciclables = 0
no_reciclables = 0

# Pedir cantidad de residuos
total_plasticos = int(input("¿Cuántos residuos plásticos quieres analizar? "))

# Bucle
for i in range(total_plasticos):
    print(f"Plástico {i+1} de {total_plasticos}")
    
    respuesta = input("¿El residuo es reciclable? (sí/no): ").lower()
    
    if respuesta == "sí" or respuesta == "si":
        reciclables += 1
    elif respuesta == "no":
        no_reciclables += 1
    else:
        print("Respuesta no válida")

# Resultados
print("\nResultados:")
print("Total plásticos reciclables:", reciclables)
print("Total plásticos NO reciclables:", no_reciclables)
print("Total plásticos:", total_plasticos)
