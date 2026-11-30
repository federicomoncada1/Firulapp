# =====================================================================
# reportes.py
# Proyecto: Firulapp - Gestor de PQRS para MEPEGA
# Responsable: Diego Andrés Landinez Álvarez
#
# ¿Qué hay en este archivo?
#   1. Las cuentas con fechas: calcular la fecha máxima de respuesta
#      (+30 días) y saber cuántos días faltan o pasaron.
#   2. La alerta de tiempo que sale al abrir el programa.
#   3. Las estadísticas:
#      - La obligatoria: promedio de días que toma responder una PQRS.
#      - Las 4 que pide MEPEGA en el enunciado.
#      - Las 5 adicionales que escogimos como equipo.
#
# Las PQRS llegan aquí como una lista de diccionarios (la que arma
# archivos.py), y las recorremos con ciclos for y condicionales if.
# =====================================================================

# De la librería datetime (la que pide el enunciado para las fechas)
# traemos dos cosas:
#   - datetime: para manejar fechas.
#   - timedelta: para sumar días a una fecha (la usamos para los +30).
from datetime import datetime, timedelta

# Traemos nuestros otros archivos para usar sus listas y funciones.
import validaciones
import archivos

# Una PQRS se considera "a punto de vencer" cuando le quedan 5 días o
# menos para su fecha máxima de respuesta. Este número lo escogimos
# nosotros, porque el enunciado no lo dice.
DIAS_ALERTA = 5

# Línea de separación para que el reporte se vea ordenado.
SEPARADOR = '=' * 70


# ---------------------------------------------------------------------
# 1. CUENTAS CON FECHAS
# Las fechas se guardan en los archivos como texto (ejemplo:
# '2026-11-23'). Para poder sumar o restar días, primero hay que
# convertir ese texto en una fecha de verdad.
# ---------------------------------------------------------------------

def texto_a_fecha(texto):
    # strptime() hace lo contrario de strftime() (que vimos en clase):
    #   - strftime() convierte una fecha en texto.
    #   - strptime() convierte un texto en fecha.
    # Usamos el mismo formato '%Y-%m-%d' (año-mes-día).
    # texto[:10] toma solo los primeros 10 caracteres, por si el texto
    # trae también la hora (ejemplo: '2026-11-23 15:40').
    return datetime.strptime(texto[:10], '%Y-%m-%d')


def fecha_hoy():
    # Devuelve la fecha de hoy como texto: '2026-11-23'
    return datetime.today().strftime('%Y-%m-%d')


def calcular_fecha_maxima(fecha_registro):
    # Fórmula del enunciado: fecha máxima = fecha de registro + 30 días.
    # timedelta(days=30) representa "30 días", y al sumarlo a una fecha
    # nos da la fecha 30 días después (el calendario se encarga de los
    # cambios de mes y de año).
    fecha = texto_a_fecha(fecha_registro) + timedelta(days=30)
    # La devolvemos como texto para guardarla en el archivo.
    return fecha.strftime('%Y-%m-%d')


def dias_entre(fecha_inicio, fecha_fin):
    # Cuenta cuántos días hay entre dos fechas.
    # Al restar dos fechas, Python nos da la diferencia, y .days nos
    # dice cuántos días son.
    # Si la fecha final es anterior a la inicial, el resultado sale
    # negativo.
    diferencia = texto_a_fecha(fecha_fin) - texto_a_fecha(fecha_inicio)
    return diferencia.days


def dias_restantes(registro):
    # Cuántos días le quedan a una PQRS para su fecha máxima.
    #   - Positivo: todavía tiene tiempo.
    #   - 0: vence hoy.
    #   - Negativo: ya se venció.
    return dias_entre(fecha_hoy(), registro['fecha_maxima_respuesta'])


def esta_abierta(registro):
    # Una PQRS sigue "abierta" (pendiente) mientras no esté solucionada.
    return registro['estado_peticion'] != 'Solucionada'


# ---------------------------------------------------------------------
# 2. BÚSQUEDAS QUE USAN LA ALERTA Y LAS ESTADÍSTICAS
# ---------------------------------------------------------------------

def buscar_por_vencer(registros):
    # Devuelve las PQRS abiertas a las que les quedan entre 0 y 5 días.
    resultado = []
    for registro in registros:
        if esta_abierta(registro):
            dias = dias_restantes(registro)
            if dias >= 0 and dias <= DIAS_ALERTA:
                resultado.append(registro)
    return resultado


def buscar_vencidas(registros):
    # Devuelve las PQRS abiertas que ya pasaron su fecha máxima.
    resultado = []
    for registro in registros:
        if esta_abierta(registro) and dias_restantes(registro) < 0:
            resultado.append(registro)
    return resultado


def buscar_mas_antiguas(registros):
    # Busca la(s) PQRS sin solucionar que llevan más tiempo esperando.
    # Puede ser más de una si se registraron el mismo día.

    # Paso 1: buscamos la fecha de registro más vieja entre las abiertas.
    fecha_mas_vieja = ''
    for registro in registros:
        if esta_abierta(registro):
            fecha = registro['fecha_registro'][:10]
            # Como las fechas están como AAAA-MM-DD, la más vieja es la
            # "menor" al compararlas como texto.
            if fecha_mas_vieja == '' or fecha < fecha_mas_vieja:
                fecha_mas_vieja = fecha

    # Paso 2: juntamos todas las abiertas que tienen esa fecha.
    resultado = []
    for registro in registros:
        if esta_abierta(registro):
            if registro['fecha_registro'][:10] == fecha_mas_vieja:
                resultado.append(registro)
    return resultado


def alerta_tiempo(registros):
    # Arma el mensaje de alerta que sale debajo del título del programa.
    # Devuelve una lista de líneas de texto.
    por_vencer = buscar_por_vencer(registros)
    vencidas = buscar_vencidas(registros)

    lineas = []
    if len(por_vencer) == 0 and len(vencidas) == 0:
        lineas.append('Todo al día: no hay PQRS por vencer ni vencidas.')
    else:
        lineas.append('¡ALERTA DE TIEMPO!')
        lineas.append(f'  PQRS a punto de vencer ({DIAS_ALERTA} días o '
                      f'menos): {len(por_vencer)}')
        for registro in por_vencer:
            lineas.append('    - ' + describir(registro))
        lineas.append(f'  PQRS vencidas sin respuesta: {len(vencidas)}')
        for registro in vencidas:
            lineas.append('    - ' + describir(registro))
    return lineas


def describir(registro):
    # Arma una línea corta con los datos principales de una PQRS, para
    # mostrarla en las listas de la alerta y de las estadísticas.
    dias = dias_restantes(registro)
    if dias < 0:
        # Los días vienen negativos; multiplicamos por -1 para mostrarlos
        # como un número positivo (ejemplo: -3 -> 3).
        tiempo = f'vencida hace {dias * -1} día(s)'
    elif dias == 0:
        tiempo = 'vence HOY'
    else:
        tiempo = f'le quedan {dias} día(s)'
    return (archivos.id_formateado(registro) + ' | ' +
            registro['nombre_completo'] + ' | ' +
            registro['estado_peticion'] + ' | vence ' +
            registro['fecha_maxima_respuesta'] + ' (' + tiempo + ')')


# ---------------------------------------------------------------------
# 3. ESTADÍSTICAS
# ---------------------------------------------------------------------

def contar_por_campo(registros, campo, opciones):
    # Cuenta cuántas PQRS hay de cada opción de un campo.
    # Ejemplo: contar_por_campo(registros, 'tipo_mascota', ['Perro', 'Gato'])
    # devuelve {'Perro': 7, 'Gato': 4}

    # Empezamos con un diccionario con todas las opciones en 0.
    conteo = {}
    for opcion in opciones:
        conteo[opcion] = 0

    # Recorremos las PQRS y le sumamos 1 a la opción que tenga cada una.
    for registro in registros:
        valor = registro[campo]
        if valor in conteo:
            conteo[valor] = conteo[valor] + 1
    return conteo


def porcentaje(parte, total):
    # Calcula qué porcentaje es "parte" de "total".
    # Si el total es 0, devolvemos 0 para no dividir por cero.
    if total == 0:
        return 0
    return parte / total * 100


def promedio_dias_respuesta(registros):
    # ESTADÍSTICA OBLIGATORIA:
    # Promedio de días (en números enteros) que toma responder una PQRS.
    # Solo se pueden tener en cuenta las PQRS solucionadas, porque son
    # las únicas que ya tienen respuesta.
    # Los días se cuentan desde la fecha de registro (que es desde donde
    # corre el plazo de 30 días) hasta la fecha de solución.
    suma_dias = 0
    cantidad = 0
    for registro in registros:
        if registro['estado_peticion'] == 'Solucionada':
            suma_dias = suma_dias + dias_entre(registro['fecha_registro'],
                                               registro['fecha_solucion'])
            cantidad = cantidad + 1

    # Si no hay ninguna solucionada, no se puede calcular el promedio.
    if cantidad == 0:
        return -1, 0

    # int() se queda con la parte entera del resultado, porque el
    # enunciado pide el promedio en valores enteros.
    promedio = int(suma_dias / cantidad)
    # Devolvemos dos valores: el promedio y cuántas PQRS se usaron.
    return promedio, cantidad


def respondidas_a_tiempo(registros):
    # Cuenta cuántas PQRS solucionadas se respondieron antes de su fecha
    # máxima (o el mismo día). Devuelve las a tiempo y el total.
    a_tiempo = 0
    solucionadas = 0
    for registro in registros:
        if registro['estado_peticion'] == 'Solucionada':
            solucionadas = solucionadas + 1
            # Si se solucionó el mismo día de la fecha máxima o antes,
            # la diferencia es 0 o positiva.
            if dias_entre(registro['fecha_solucion'],
                          registro['fecha_maxima_respuesta']) >= 0:
                a_tiempo = a_tiempo + 1
    return a_tiempo, solucionadas


def lineas_conteo(titulo, conteo, total):
    # Convierte un conteo en líneas de texto, con cantidad y porcentaje.
    # Ejemplo:   Perro ............ 7  (63.6%)
    lineas = [titulo]
    for opcion in conteo:
        cantidad = conteo[opcion]
        lineas.append(f'   {opcion.ljust(46, ".")} {cantidad}  '
                      f'({porcentaje(cantidad, total):.1f}%)')
    return lineas


def lineas_lista(titulo, lista):
    # Convierte una lista de PQRS en líneas de texto para el reporte.
    lineas = [titulo]
    if len(lista) == 0:
        lineas.append('   No hay ninguna.')
    for registro in lista:
        lineas.append('   - ' + describir(registro))
    return lineas


def generar_reporte(registros):
    # Arma el reporte completo de estadísticas como una lista de líneas.
    # main.py lo muestra en pantalla y archivos.py lo guarda en
    # data/estadisticas.txt
    total = len(registros)
    lineas = []

    lineas.append(SEPARADOR)
    lineas.append('ESTADÍSTICAS DE PQRS - FIRULAPP (MEPEGA)')
    lineas.append('Fecha del reporte: ' +
                  datetime.now().strftime('%Y-%m-%d %H:%M'))
    lineas.append(f'Total de PQRS registradas: {total}')
    lineas.append(SEPARADOR)

    # Si no hay PQRS, no hay nada que calcular.
    if total == 0:
        lineas.append('Todavía no hay PQRS registradas.')
        lineas.append(SEPARADOR)
        return lineas

    # ----- Estadística obligatoria -----
    promedio, cantidad = promedio_dias_respuesta(registros)
    lineas.append('ESTADÍSTICA OBLIGATORIA')
    lineas.append('Promedio de días que toma dar respuesta a una PQRS:')
    if cantidad == 0:
        lineas.append('   Todavía no hay PQRS solucionadas para calcularlo.')
    else:
        lineas.append(f'   {promedio} día(s), calculado con {cantidad} '
                      f'PQRS solucionada(s).')
    lineas.append(SEPARADOR)

    # ----- Las 4 que pide MEPEGA en el enunciado -----
    lineas.append('ESTADÍSTICAS QUE PIDE MEPEGA')
    lineas.append('')
    lineas = lineas + lineas_conteo(
        'A. Cantidad de PQRS por tipo de solicitud:',
        contar_por_campo(registros, 'tipo_solicitud',
                         validaciones.TIPOS_SOLICITUD), total)
    lineas.append('')
    lineas = lineas + lineas_conteo(
        'B. Cantidad de PQRS para perros y gatos:',
        contar_por_campo(registros, 'tipo_mascota',
                         validaciones.MASCOTAS), total)
    lineas.append('')
    lineas = lineas + lineas_lista(
        'C. PQRS más antigua(s) sin solucionar:',
        buscar_mas_antiguas(registros))
    lineas.append('')
    lineas = lineas + lineas_lista(
        f'D. PQRS a punto de vencer ({DIAS_ALERTA} días o menos):',
        buscar_por_vencer(registros))
    lineas.append(SEPARADOR)

    # ----- Las 5 adicionales que escogimos -----
    lineas.append('ESTADÍSTICAS ADICIONALES')
    lineas.append('')
    lineas = lineas + lineas_lista(
        '1. PQRS vencidas sin respuesta:',
        buscar_vencidas(registros))
    lineas.append('')
    lineas = lineas + lineas_conteo(
        '2. Cantidad de PQRS por canal de recepción:',
        contar_por_campo(registros, 'canal_recepcion',
                         validaciones.CANALES), total)
    lineas.append('')
    lineas = lineas + lineas_conteo(
        '3. Cantidad de PQRS por campus:',
        contar_por_campo(registros, 'campus_relacionado',
                         validaciones.CAMPUS), total)
    lineas.append('')
    lineas = lineas + lineas_conteo(
        '4. Cantidad de PQRS por estado:',
        contar_por_campo(registros, 'estado_peticion',
                         validaciones.ESTADOS), total)
    lineas.append('')
    a_tiempo, solucionadas = respondidas_a_tiempo(registros)
    lineas.append('5. Porcentaje de PQRS respondidas a tiempo '
                  '(dentro de los 30 días):')
    if solucionadas == 0:
        lineas.append('   Todavía no hay PQRS solucionadas para calcularlo.')
    else:
        lineas.append(f'   {a_tiempo} de {solucionadas} solucionada(s) '
                      f'({porcentaje(a_tiempo, solucionadas):.1f}%)')
    lineas.append(SEPARADOR)

    return lineas
