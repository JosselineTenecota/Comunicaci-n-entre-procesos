from xmlrpc.server import SimpleXMLRPCServer
from datetime import datetime

lista_historial = []
def calcular_imc(peso_kg, altura_m):
    if peso_kg <= 0 or altura_m <= 0:
        return "Error: El peso y la altura deben ser positivos"
    
    imc = peso_kg / (altura_m ** 2)
    categoria = ""
    
    if imc < 18.5: categoria = "Bajo peso"
    elif imc < 25: categoria = "Normal"
    elif imc < 30: categoria = "Sobrepeso"
    else: categoria = "Obesidad"
    
    resultado = f"IMC: {imc:.2f} - Categoría: {categoria}"
    
    timestamp = datetime.now().strftime('%H:%M:%S')
    lista_historial.append(f"[{timestamp}] {resultado}")
    if len(lista_historial) > 5:
        lista_historial.pop(0)
    return resultado

def historial():
    if not lista_historial:
        return ["No hay cálculos en el historial."]
    return lista_historial
server = SimpleXMLRPCServer(("localhost", 8080), logRequests=True)
server.register_function(calcular_imc, "calcular_imc")
server.register_function(historial, "historial")
print("Servidor RPC de IMC escuchando en :8080")
server.serve_forever()