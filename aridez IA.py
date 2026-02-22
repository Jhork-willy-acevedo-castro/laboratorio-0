P = float(input("Ingrese la precipitación (mm): "))
T = float(input("Ingrese la temperatura (°C): "))

I = P / (T + 10)

print("Índice de aridez:", round(I, 2))

if I < 10:
    print("Clima muy árido")
elif I < 20:
    print("Clima árido")
elif I < 30:
    print("Clima semiárido")
elif I < 60:
    print("Clima subhúmedo")
else:
    print("Clima húmedo")
