# Fase 5 - Evaluación Final POA - Problema 1: Compromiso de sesiones de clientes
# Fundamentos de Programación (213022) - UNAD
# Autor: Héctor Ronaldo Suesca García


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración (s) y el número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Matriz de sesiones: [ID del cliente, duración en segundos, número de clics]
sesiones = [
    [101, 200, 10],
    [102, 45, 12],
    [103, 120, 5],
    [104, 300, 2],
    [105, 181, 9],
    [106, 180, 8],
    [107, 90, 3],
]

print("INFORME DE COMPROMISO POR SESIÓN")
print("-" * 36)
print(f"{'ID Cliente':<12}{'Compromiso':<12}")
print("-" * 36)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<12}{nivel:<12}")

print("-" * 36)
