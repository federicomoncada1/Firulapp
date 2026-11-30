# =====================================================================
# archivos.py
# Proyecto: Firulapp - Gestor de PQRS para MEPEGA
# Responsable: Sebastian Cruz Rendón
#
# ¿Qué hay en este archivo?
# Todo lo que tiene que ver con leer y escribir archivos planos (.txt):
#   - Los 4 archivos donde se guardan las PQRS:
#     Peticion.txt, Queja.txt, Reclamo.txt y Sugerencia.txt
#   - El radicado (comprobante) de cada PQRS, de 120 caracteres de ancho.
#   - El archivo con las estadísticas.
#
# ¿Cómo se guarda cada PQRS?
# Cada PQRS ocupa UNA línea del archivo, y sus datos van separados por
# punto y coma (;), como vimos en clase con los archivos CSV. Ejemplo:
#   1;Juan David Pérez Gómez;CC;1037654321;Celular;3001234567;...
# =====================================================================

# Traemos el módulo os (visto en clase) para revisar si un archivo
# existe (os.path.exists) y para armar rutas (os.path.join).
import os

# Lista con los nombres de los campos de cada PQRS, en el mismo orden
# en que se guardan en la línea del archivo.
# Los dos últimos que no están en la lista del enunciado los agregamos
# nosotros:
#   - fecha_registro: fecha y hora en que se ingresó la PQRS al programa.
#     La necesitamos porque el enunciado dice: fecha máxima =
#     fecha de registro + 30 días.
#   - fecha_solucion: el día en que la PQRS pasó a "Solucionada".
#     La necesitamos para la estadística obligatoria (promedio de días).
CAMPOS = [
    'id',
    'nombre_completo',
    'tipo_documento',
    'numero_documento',
    'tipo_telefono',
    'telefono_contacto',
    'correo_electronico',
    'direccion',
    'tipo_solicitud',
    'fecha_radicacion',
    'canal_recepcion',
    'asunto_titulo',
    'descripcion_detallada',
    'tipo_mascota',
    'campus_relacionado',
    'fecha_registro',
    'fecha_maxima_respuesta',
    'estado_peticion',
    'fecha_solucion',
]

# Diccionario que dice en qué archivo se guarda cada tipo de solicitud.
# Los nombres de archivo van sin tilde, tal como los pide el enunciado.
ARCHIVOS = {
    'Petición': 'Peticion.txt',
    'Queja': 'Queja.txt',
    'Reclamo': 'Reclamo.txt',
    'Sugerencia': 'Sugerencia.txt',
}

# Diccionario con las letras que van antes del número del radicado.
# Así el radicado 1 de las peticiones se ve como PET-0001 y el radicado 1
# de las quejas como QUE-0001, y no se confunden entre ellos.
PREFIJOS = {
    'Petición': 'PET',
    'Queja': 'QUE',
    'Reclamo': 'REC',
    'Sugerencia': 'SUG',
}

# Ancho total de cada línea del radicado, como lo pide el enunciado.
ANCHO = 120


def carpeta_datos():
    # Devuelve la ruta de la carpeta "data", donde se guardan los .txt.
    # Si el programa se ejecuta desde la carpeta src, la carpeta data
    # queda un nivel más arriba ('..' significa "la carpeta de arriba").
    # Si se ejecuta desde la carpeta principal del proyecto, data está
    # ahí mismo.
    ruta_arriba = os.path.join('..', 'data')
    if os.path.exists(ruta_arriba):
        return ruta_arriba
    return 'data'


def ruta_archivo(nombre_archivo):
    # Une la carpeta data con el nombre del archivo.
    # Ejemplo: data + Queja.txt -> data/Queja.txt
    return os.path.join(carpeta_datos(), nombre_archivo)


def preparar_archivos():
    # Revisa que exista la carpeta data y que existan los 4 archivos.
    # Si un archivo no existe, lo crea vacío.
    # Devuelve True si todo quedó listo y False si no encontró la
    # carpeta data.
    if not os.path.exists(carpeta_datos()):
        return False

    # Recorremos los 4 nombres de archivo del diccionario ARCHIVOS.
    for tipo in ARCHIVOS:
        ruta = ruta_archivo(ARCHIVOS[tipo])
        if not os.path.exists(ruta):
            # Abrir con 'w' crea el archivo. Como no escribimos nada,
            # queda vacío.
            with open(ruta, 'w', encoding='utf-8') as archivo:
                archivo.write('')
    return True


def leer_registros(tipo):
    # Lee el archivo de un tipo de solicitud y devuelve una lista.
    # Cada elemento de la lista es un diccionario con los datos de una
    # PQRS, por ejemplo: {'id': '1', 'nombre_completo': 'Juan...', ...}
    registros = []
    ruta = ruta_archivo(ARCHIVOS[tipo])

    # Si el archivo no existe, devolvemos la lista vacía.
    if not os.path.exists(ruta):
        return registros

    # Abrimos el archivo en modo lectura ('r').
    with open(ruta, 'r', encoding='utf-8') as archivo:
        # Leemos el archivo línea por línea con un ciclo for.
        for linea in archivo:
            # strip() quita el salto de línea (\n) del final.
            linea = linea.strip()

            # Si la línea está vacía, la saltamos.
            if linea == '':
                continue

            # split(';') parte la línea en una lista con cada dato.
            datos = linea.split(';')

            # Si la línea no tiene la cantidad correcta de datos, está
            # dañada y la saltamos para que el programa no se caiga.
            if len(datos) != len(CAMPOS):
                continue

            # Armamos el diccionario uniendo cada campo con su dato.
            # range(len(CAMPOS)) nos da las posiciones 0, 1, 2, ...
            registro = {}
            for posicion in range(len(CAMPOS)):
                registro[CAMPOS[posicion]] = datos[posicion]

            registros.append(registro)

    return registros


def leer_todos():
    # Junta en una sola lista las PQRS de los 4 archivos.
    # La usamos para las estadísticas y para la alerta de tiempo.
    todos = []
    for tipo in ARCHIVOS:
        # El operador + une dos listas en una sola.
        todos = todos + leer_registros(tipo)
    return todos


def siguiente_id(tipo):
    # Calcula el número de radicado que le toca a la nueva PQRS.
    # Busca el número más alto que ya existe en ese archivo y le suma 1.
    # Si el archivo está vacío, empieza en 1.
    # Cada archivo lleva su propia numeración, como pide el enunciado.
    mayor = 0
    for registro in leer_registros(tipo):
        numero = int(registro['id'])
        if numero > mayor:
            mayor = numero
    return mayor + 1


def registro_a_linea(registro):
    # Convierte el diccionario de una PQRS en una línea de texto,
    # con los datos separados por punto y coma.
    datos = []
    for campo in CAMPOS:
        # str() convierte el dato en texto, por si viene como número.
        datos.append(str(registro[campo]))
    # join() une todos los datos de la lista poniendo ; entre ellos.
    return ';'.join(datos)


def guardar_registro(registro):
    # Agrega una PQRS nueva al final del archivo que le corresponde.
    # Usamos el modo 'a' (append), que escribe al final SIN borrar
    # lo que ya estaba guardado.
    ruta = ruta_archivo(ARCHIVOS[registro['tipo_solicitud']])
    with open(ruta, 'a', encoding='utf-8') as archivo:
        # \n es el salto de línea, para que cada PQRS quede en su línea.
        archivo.write(registro_a_linea(registro) + '\n')


def reescribir_archivo(tipo, registros):
    # Vuelve a escribir el archivo completo con la lista de registros.
    # Usamos el modo 'w' (write), que BORRA lo que había y escribe todo
    # de nuevo. Lo usamos cuando cambiamos el estado de una PQRS.
    ruta = ruta_archivo(ARCHIVOS[tipo])
    with open(ruta, 'w', encoding='utf-8') as archivo:
        for registro in registros:
            archivo.write(registro_a_linea(registro) + '\n')


def actualizar_estado(tipo, numero_id, nuevo_estado, fecha_solucion):
    # Cambia el estado de una PQRS y guarda el cambio en el archivo.
    # Pasos:
    #   1. Leemos todas las PQRS de ese archivo en una lista.
    #   2. Buscamos la que tiene el ID que nos dieron y le cambiamos
    #      el estado (y la fecha de solución, si aplica).
    #   3. Volvemos a escribir el archivo completo con la lista cambiada.
    registros = leer_registros(tipo)
    encontrado = False

    for registro in registros:
        if registro['id'] == str(numero_id):
            registro['estado_peticion'] = nuevo_estado
            registro['fecha_solucion'] = fecha_solucion
            encontrado = True

    if encontrado:
        reescribir_archivo(tipo, registros)

    # Devolvemos True si sí lo encontramos y lo cambiamos.
    return encontrado


def id_formateado(registro):
    # Arma el número de radicado "bonito" para mostrarlo.
    # zfill(4) rellena con ceros a la izquierda hasta tener 4 cifras:
    # '7' -> '0007'. Así el ID 7 de una queja se ve como QUE-0007.
    prefijo = PREFIJOS[registro['tipo_solicitud']]
    return prefijo + '-' + registro['id'].zfill(4)


# ---------------------------------------------------------------------
# RADICADO (COMPROBANTE) DE 120 CARACTERES
# El radicado es un dibujo hecho con texto. Cada línea mide exactamente
# 120 caracteres y está encerrada en un marco hecho con + - |
# ---------------------------------------------------------------------

def linea_borde():
    # Línea de arriba, de abajo o de separación del marco:
    # +----------...----------+
    # Son 118 guiones más los dos + de las puntas = 120 caracteres.
    return '+' + '-' * (ANCHO - 2) + '+'


def linea_centrada(texto):
    # Línea con el texto en la mitad: |      TEXTO      |
    # center(118) pone espacios a los dos lados del texto hasta
    # completar 118 caracteres. Con los dos | quedan 120.
    return '|' + texto.center(ANCHO - 2) + '|'


def partir_texto(texto, ancho):
    # Si un texto es más largo que el ancho permitido, lo parte en
    # varios pedazos para que quepa en varias líneas del radicado.
    # Ejemplo: un asunto muy largo se muestra en 2 líneas.
    pedazos = []
    while len(texto) > ancho:
        # Tomamos los primeros caracteres que caben...
        pedazos.append(texto[:ancho])
        # ...y seguimos con lo que sobró.
        texto = texto[ancho:]
    pedazos.append(texto)
    return pedazos


def lineas_dato(etiqueta, valor):
    # Arma las líneas de un dato, con su etiqueta a la izquierda:
    # | Nombre completo:          Juan David Pérez Gómez          |
    # Dejamos 1 espacio después del | de cada lado, así que el texto
    # tiene 116 caracteres de espacio (120 - 4).
    espacio_texto = ANCHO - 4

    # ljust(28) rellena la etiqueta con espacios hasta 28 caracteres,
    # para que todos los valores queden alineados en la misma columna.
    etiqueta = etiqueta.ljust(28)

    # Lo que queda para el valor después de la etiqueta.
    espacio_valor = espacio_texto - len(etiqueta)

    lineas = []
    pedazos = partir_texto(valor, espacio_valor)
    for posicion in range(len(pedazos)):
        if posicion == 0:
            # La primera línea lleva la etiqueta.
            contenido = etiqueta + pedazos[posicion]
        else:
            # Las siguientes llevan espacios en vez de la etiqueta,
            # para que el texto quede alineado debajo.
            contenido = ' ' * len(etiqueta) + pedazos[posicion]
        lineas.append('| ' + contenido.ljust(espacio_texto) + ' |')
    return lineas


def armar_radicado(registro, fecha_generado):
    # Arma el radicado completo de una PQRS y lo devuelve como una
    # lista de líneas (cada una de 120 caracteres).
    # Lo usamos para imprimirlo en pantalla y para guardarlo en .txt.
    lineas = []

    # Si la persona no dio dirección, mostramos N/A (como pide el
    # enunciado).
    direccion = registro['direccion']
    if direccion == '':
        direccion = 'N/A'

    # --- Encabezado ---
    lineas.append(linea_borde())
    lineas.append(linea_centrada('COMPROBANTE DE RADICACIÓN DE PQRS'))
    lineas.append(linea_centrada('FIRULAPP - Gestión de PQRS de MEPEGA'))
    lineas.append(linea_centrada(
        'Movimiento Estudiantil de Perritos y Gaticos - '
        'Universidad de Antioquia'))
    lineas.append(linea_borde())

    # --- Datos del radicado ---
    # Usamos + para unir la lista que devuelve lineas_dato() con la
    # lista que ya teníamos.
    lineas.append(linea_centrada('DATOS DEL RADICADO'))
    lineas.append(linea_borde())
    lineas = lineas + lineas_dato('Número de radicado:',
                                  id_formateado(registro))
    lineas = lineas + lineas_dato('Fecha de radicación:',
                                  registro['fecha_radicacion'])
    lineas = lineas + lineas_dato('Fecha y hora de registro:',
                                  registro['fecha_registro'])
    lineas = lineas + lineas_dato('Estado:', registro['estado_peticion'])
    lineas = lineas + lineas_dato('Fecha máxima de respuesta:',
                                  registro['fecha_maxima_respuesta'])
    # La fecha de solución solo aparece si la PQRS ya se solucionó.
    if registro['fecha_solucion'] != '':
        lineas = lineas + lineas_dato('Fecha de solución:',
                                      registro['fecha_solucion'])
    lineas.append(linea_borde())

    # --- Datos del solicitante ---
    lineas.append(linea_centrada('DATOS DEL SOLICITANTE'))
    lineas.append(linea_borde())
    lineas = lineas + lineas_dato('Nombre completo:',
                                  registro['nombre_completo'])
    lineas = lineas + lineas_dato(
        'Documento:',
        registro['tipo_documento'] + ' ' + registro['numero_documento'])
    lineas = lineas + lineas_dato(
        'Teléfono de contacto:',
        registro['telefono_contacto'] + ' (' +
        registro['tipo_telefono'] + ')')
    lineas = lineas + lineas_dato('Correo electrónico:',
                                  registro['correo_electronico'])
    lineas = lineas + lineas_dato('Dirección:', direccion)
    lineas.append(linea_borde())

    # --- Clasificación ---
    lineas.append(linea_centrada('CLASIFICACIÓN'))
    lineas.append(linea_borde())
    lineas = lineas + lineas_dato('Tipo de solicitud:',
                                  registro['tipo_solicitud'])
    lineas = lineas + lineas_dato('Canal de recepción:',
                                  registro['canal_recepcion'])
    lineas = lineas + lineas_dato('Tipo de mascota:',
                                  registro['tipo_mascota'])
    lineas = lineas + lineas_dato('Campus:',
                                  registro['campus_relacionado'])
    lineas.append(linea_borde())

    # --- Resumen ---
    # La descripción detallada NO va, para ahorrar espacio (así lo pide
    # el enunciado). Solo va el asunto.
    lineas.append(linea_centrada('RESUMEN'))
    lineas.append(linea_borde())
    lineas = lineas + lineas_dato('Asunto:', registro['asunto_titulo'])
    lineas.append(linea_borde())

    # --- Pie del comprobante ---
    lineas.append(linea_centrada(
        'Toda PQRS tiene máximo 30 días calendario para ser respondida.'))
    lineas.append(linea_centrada('Comprobante generado el ' +
                                 fecha_generado))
    lineas.append(linea_borde())

    return lineas


def guardar_radicado(registro, lineas):
    # Guarda el radicado en su propio archivo .txt dentro de data.
    # El nombre del archivo lleva el número de radicado, por ejemplo:
    # radicado_PET-0001.txt
    nombre = 'radicado_' + id_formateado(registro) + '.txt'
    ruta = ruta_archivo(nombre)
    with open(ruta, 'w', encoding='utf-8') as archivo:
        for linea in lineas:
            archivo.write(linea + '\n')
    # Devolvemos la ruta para avisarle al administrador dónde quedó.
    return ruta


def guardar_estadisticas(lineas):
    # Guarda (exporta) el reporte de estadísticas en data/estadisticas.txt
    # Con 'w' el archivo se reemplaza cada vez, así siempre queda el
    # reporte más reciente.
    ruta = ruta_archivo('estadisticas.txt')
    with open(ruta, 'w', encoding='utf-8') as archivo:
        for linea in lineas:
            archivo.write(linea + '\n')
    return ruta
