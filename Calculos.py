# funcion con parametros y con retorno
def es_surfeable(altura):
    return altura >= 1.5
# Funcion con parametros y sin retorno
def alertar_viento_peligrosos(nudos_vientos):
    if nudos_vientos > 20:
        print("\n[ALERTA CRITICA]: Vientos peligroso, peligro de corriente")
    else:
        print("\nCondiciones de vientos dentro del limite")

# Funcion sin parametros y con retorno
def obtener_temperatura_limite_traje():
    temperatura_limite = 13
    return temperatura_limite

#funcion sin parametros y sin retorno
def mostrar_advertencia_marejada():
    print("---------------------------------------------")
    print("    AVISO DE LA ARMADA: MAREJADAS ACTIVAS    ")
    print("---------------------------------------------")