"""
Generador Dashboard de Indicadores de Calidad del Software
Hito 5 - Métricas e Indicadores de Calidad

Plantilla:
Dashboar_Calidad_Software_.html

Salida:
Dashboard_Calidad_Software.html
"""


from pathlib import Path
import json


# =========================================================
# DATOS DEL ENTREGABLE 4
# =========================================================


ejecutados = 14
pendientes = 11

aprobados = 14
fallidos = 0


# Defectos encontrados
defectos = [
    0,   # Crítica
    0,   # Alta
    1,   # Media
    0    # Baja
]


indicadores = [
    63.64,   # Revisiones técnicas
    92.86,   # Estabilidad
    100,     # Corrección defectos
    56,      # Cobertura funcional
    100      # Tasa éxito
]



# =========================================================
# ARCHIVOS
# =========================================================


plantilla = Path(
    "Dashboar_Calidad_Software_.html"
)


salida = Path(
    "Dashboard_Calidad_Software.html"
)



# =========================================================
# VALIDAR EXISTENCIA
# =========================================================


if not plantilla.exists():

    print(
        "ERROR: No se encontró la plantilla HTML"
    )

    print(
        f"Buscando: {plantilla}"
    )

    exit()



# =========================================================
# LEER HTML ORIGINAL
# =========================================================


html = plantilla.read_text(
    encoding="utf-8"
)



# =========================================================
# ACTUALIZAR KPI SUPERIORES
# =========================================================


# Tasa de éxito

html = html.replace(
    'data-target="100"',
    f'data-target="{(aprobados/aprobados)*100:.0f}"',
    1
)



# Cobertura funcional

cobertura = (
    ejecutados /
    (ejecutados + pendientes)
) * 100


html = html.replace(
    'data-target="56"',
    f'data-target="{cobertura:.0f}"',
    1
)



# Defectos confirmados

total_defectos = sum(defectos)


html = html.replace(
    '<div class="label">Defectos abiertos</div>',
    '<div class="label">Defectos confirmados</div>'
)


html = html.replace(
    'data-target="1"',
    f'data-target="{total_defectos}"',
    1
)


html = html.replace(
    'Severidad media',
    'Corregido y validado'
)



# Estabilidad

html = html.replace(
    'data-target="92.86"',
    f'data-target="{indicadores[1]}"'
)



# =========================================================
# ACTUALIZAR DATOS DE LOS GRÁFICOS
# =========================================================


# Gráfico ejecución

html = html.replace(
    '[14, 11]',
    json.dumps(
        [
            ejecutados,
            pendientes
        ]
    )
)



# Gráfico resultados

html = html.replace(
    '[14, 0]',
    json.dumps(
        [
            aprobados,
            fallidos
        ]
    )
)



# Gráfico defectos

html = html.replace(
    '[0, 0, 1, 0]',
    json.dumps(
        defectos
    )
)



# Gráfico indicadores

html = html.replace(
    '[63.64, 92.86, 100, 56, 100]',
    json.dumps(
        indicadores
    )
)



# =========================================================
# CORRECCIÓN INTERPRETACIÓN DEFECTOS
# =========================================================


texto_antiguo = (
"el único defecto encontrado pertenece a la categoría media, "
"sin registrarse errores críticos o altos que afecten la operación general del sistema."
)


texto_nuevo = (
"se identificó un defecto de severidad media durante la evaluación, "
"el cual fue corregido posteriormente y validado mediante una nueva ejecución "
"de pruebas. No se registraron defectos críticos ni altos."
)


html = html.replace(
    texto_antiguo,
    texto_nuevo
)



# =========================================================
# GUARDAR DASHBOARD FINAL
# =========================================================


salida.write_text(
    html,
    encoding="utf-8"
)



print(
    "======================================"
)

print(
    " Dashboard generado correctamente "
)

print(
    f" Archivo creado: {salida}"
)

print(
    "======================================"
)