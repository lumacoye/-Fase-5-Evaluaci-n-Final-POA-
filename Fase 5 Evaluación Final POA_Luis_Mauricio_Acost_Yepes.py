# Luis Mauricio Acosta Yepes #
# Grupo: 213022_664 #
# Programa: Ingeniería en telecomunicaciones #
# Código fuente: autoría propia + investigación #
# Este código da solución al problema 1, de la evaluación final del curso Fundamentos de programación#
# 
# Matriz de datos:
# [ID_Cliente, Duración en segundos, Clics]

sesiones = [
    [101, 210, 12],
    [102, 45, 2],
    [103, 150, 5],
    [104, 120, 15],
    [105, 70, 100]
]

# Función para clasificar el compromiso
def clasificar(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"



print("===== INFORME =====")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar(duracion, clics)

    print(f"Cliente {id_cliente}: {clasificacion}")