import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")
try:
    print("Cálculo de IMC")
    print(f"Prueba 1: {proxy.calcular_imc(70, 1.75)}")
    print(f"Prueba 2: {proxy.calcular_imc(85, 1.80)}")
    print(f"Prueba 3: {proxy.calcular_imc(50, 1.60)}")
    print(f"Prueba 4: {proxy.calcular_imc(-5, 1.60)}")
    print(f"Prueba 5: {proxy.calcular_imc(110, 1.75)}")
    print(f"Prueba 6: {proxy.calcular_imc(95, 1.85)}")
    print(f"Prueba 7: {proxy.calcular_imc(65, 0)}")
    print("\nHistorial")
    registros = proxy.historial()
    for r in registros:
        print(r)

except Exception as e:
    print(f"Error de conexión: {e}")