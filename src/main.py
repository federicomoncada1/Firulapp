# =====================================================================
# main.py
# Proyecto: Firulapp - Gestor de PQRS para MEPEGA
# Responsable: Jose Federico Moncada Ortega
#
# ¿Qué hay en este archivo?
# Este es el programa principal: el que se ejecuta. Aquí está:
#   - El título grande FIRULAPP y la alerta de tiempo.
#   - El menú con las 5 opciones del enunciado.
#   - Lo que hace cada opción, usando las funciones de los otros
#     archivos:
#       validaciones.py -> revisa que los datos estén bien escritos.
#       archivos.py     -> lee y escribe los .txt y arma el radicado.
#       reportes.py     -> fechas, alerta y estadísticas.
#
# ¿Cómo se ejecuta?
#   En la terminal, desde la carpeta principal del proyecto:
#       python src/main.py
# =====================================================================

# Traemos datetime para saber la fecha y la hora exactas del registro.
from datetime import datetime

# Traemos nuestros propios archivos (módulos), igual que en clase
# importamos random o datetime. Como están en la misma carpeta (src),
# Python los encuentra solo.
import validaciones
import archivos
import reportes

# Título grande del programa, hecho con caracteres (como en la
# Ilustración 1 del enunciado). Las tres comillas permiten escribir
# un texto de varias líneas.
TITULO = """
█████   ███   ████    █   █   █        ███    ████    ████
█        █    █   █   █   █   █       █   █   █   █   █   █
████     █    ████    █   █   █       █████   ████    ████
█        █    █  █    █   █   █       █   █   █       █
█       ███   █   █    ███    █████   █   █   █       █
"""

# Línea para separar las secciones en pantalla.
LINEA = '-' * 70


# ---------------------------------------------------------------------
# FUNCIONES PARA PEDIR DATOS
# Todas usan un ciclo while: se repiten hasta que el dato esté bien.
# Así el programa nunca se cierra por un dato mal escrito; solo avisa
# el error y vuelve a preguntar.
# ---------------------------------------------------------------------

def pedir_opcion(titulo, opciones):
    # Muestra una lista de opciones numeradas y devuelve la POSICIÓN
    # que escogió el administrador (0 para la primera, 1 para la
    # segunda...), para poder usarla con cualquier lista.
    print('\n' + titulo)
    for posicion in range(len(opciones)):
        # Mostramos posicion + 1 porque a las personas les queda más
        # fácil contar desde 1 que desde 0.
        print(f'   {posicion + 1}. {opciones[posicion]}')

    while True:
        respuesta = input('Escriba el número de la opción: ').strip()
        error = validaciones.validar_opcion(respuesta, len(opciones))
        if error == '':
            # Restamos 1 para volver a contar desde 0, como las listas.
            return int(respuesta) - 1
        print('   Error: ' + error)


def pedir_texto(pregunta, tipo_dato):
    # Pide un texto y lo revisa con la validación que le corresponde.
    # Con match / case escogemos cuál función de validaciones.py usar
    # según el tipo de dato que estamos pidiendo.
    while True:
        # strip() quita los espacios que sobren al inicio y al final.
        dato = input(pregunta).strip()

        match tipo_dato:
            case 'nombre':
                error = validaciones.validar_nombre(dato)
            case 'documento':
                error = validaciones.validar_numero_documento(dato)
            case 'telefono':
                error = validaciones.validar_telefono(dato)
            case 'correo':
                error = validaciones.validar_correo(dato)
            case 'direccion':
                error = validaciones.validar_direccion(dato)
            case 'asunto':
                error = validaciones.validar_asunto(dato)
            case 'descripcion':
                error = validaciones.validar_descripcion(dato)
            case 'fecha':
                error = validaciones.validar_fecha(dato)
            case _:
                error = ''

        # Si no hubo error, devolvemos el dato. Si hubo, lo mostramos
        # y el while vuelve a preguntar.
        if error == '':
            return dato
        print('   Error: ' + error)


def pedir_si_no(pregunta):
    # Hace una pregunta de sí o no. Devuelve True si responde "s" y
    # False si responde "n". lower() pasa la letra a minúscula, por si
    # escriben "S" o "N".
    while True:
        respuesta = input(pregunta + ' (s/n): ').strip().lower()
        if respuesta == 's':
            return True
        if respuesta == 'n':
            return False
        print('   Error: responda solo con s o n.')


def pedir_fecha_radicacion():
    # Pregunta si la PQRS llegó hoy. Si sí, usa la fecha de hoy sin
    # que el administrador tenga que escribirla. Si no, se la pide y la
    # valida (que exista y que no sea una fecha futura).
    if pedir_si_no('\n¿La PQRS llegó hoy?'):
        return reportes.fecha_hoy()
    return pedir_texto('Fecha en que llegó la PQRS (AAAA-MM-DD): ', 'fecha')


def pausa():
    # Espera a que el administrador presione Enter antes de volver al
    # menú, para que alcance a leer lo que salió en pantalla.
    input('\nPresione Enter para volver al menú...')


# ---------------------------------------------------------------------
# OPCIÓN 1: REGISTRAR PQRS
# ---------------------------------------------------------------------

def registrar_pqrs():
    print('\n' + LINEA)
    print('REGISTRAR PQRS')
    print(LINEA)
    print('Responda cada pregunta. Si un dato está mal escrito, el '
          'programa le avisa y se lo vuelve a pedir.')

    # --- Información de la PQRS (primero el tipo, porque define el
    # archivo donde se va a guardar) ---
    posicion = pedir_opcion('Tipo de solicitud:',
                            validaciones.TIPOS_SOLICITUD)
    tipo_solicitud = validaciones.TIPOS_SOLICITUD[posicion]

    # --- Datos del solicitante ---
    print('\n>> DATOS DEL SOLICITANTE')
    nombre = pedir_texto('Nombre completo: ', 'nombre')

    posicion = pedir_opcion('Tipo de documento:',
                            validaciones.NOMBRES_DOCUMENTO)
    # En el archivo guardamos solo la sigla (CC, TI, CE, PP o NIT).
    tipo_documento = validaciones.TIPOS_DOCUMENTO[posicion]

    numero_documento = pedir_texto('Número de documento: ', 'documento')

    posicion = pedir_opcion('Tipo de teléfono:', validaciones.TIPOS_TELEFONO)
    tipo_telefono = validaciones.TIPOS_TELEFONO[posicion]

    telefono = pedir_texto('Teléfono de contacto (10 dígitos): ',
                           'telefono')
    correo = pedir_texto('Correo electrónico: ', 'correo')
    direccion = pedir_texto('Dirección (opcional, presione Enter para '
                            'dejarla vacía): ', 'direccion')

    # --- Resto de la información de la PQRS ---
    print('\n>> INFORMACIÓN DE LA PQRS')
    fecha_radicacion = pedir_fecha_radicacion()

    posicion = pedir_opcion('Canal de recepción:', validaciones.CANALES)
    canal = validaciones.CANALES[posicion]

    asunto = pedir_texto('\nAsunto o título: ', 'asunto')
    descripcion = pedir_texto('Descripción detallada (mínimo 20 '
                              'caracteres): ', 'descripcion')

    # --- Información relacionada ---
    print('\n>> INFORMACIÓN RELACIONADA')
    posicion = pedir_opcion('Tipo de mascota:', validaciones.MASCOTAS)
    mascota = validaciones.MASCOTAS[posicion]

    posicion = pedir_opcion('Campus relacionado:', validaciones.CAMPUS)
    campus = validaciones.CAMPUS[posicion]

    # --- Datos que pone el programa solo ---
    # Fecha y hora exactas en que se registra la PQRS en el sistema.
    fecha_registro = datetime.now().strftime('%Y-%m-%d %H:%M')
    # Fecha máxima = fecha de registro + 30 días (fórmula del enunciado).
    fecha_maxima = reportes.calcular_fecha_maxima(fecha_registro)

    # Preguntamos antes de guardar, por si se equivocó en algo.
    if not pedir_si_no('\n¿Desea guardar esta PQRS?'):
        print('La PQRS NO se guardó.')
        pausa()
        return

    # Armamos el diccionario con todos los datos de la PQRS.
    # El ID se calcula justo antes de guardar, para que sea el siguiente
    # número del archivo y nunca se repita.
    registro = {
        'id': str(archivos.siguiente_id(tipo_solicitud)),
        'nombre_completo': nombre,
        'tipo_documento': tipo_documento,
        'numero_documento': numero_documento,
        'tipo_telefono': tipo_telefono,
        'telefono_contacto': telefono,
        'correo_electronico': correo,
        'direccion': direccion,
        'tipo_solicitud': tipo_solicitud,
        'fecha_radicacion': fecha_radicacion,
        'canal_recepcion': canal,
        'asunto_titulo': asunto,
        'descripcion_detallada': descripcion,
        'tipo_mascota': mascota,
        'campus_relacionado': campus,
        'fecha_registro': fecha_registro,
        'fecha_maxima_respuesta': fecha_maxima,
        # Toda PQRS empieza en "Registrada" (valor inicial del enunciado).
        'estado_peticion': 'Registrada',
        # Todavía no se ha solucionado, así que va vacía.
        'fecha_solucion': '',
    }

    # Guardamos la PQRS en su archivo.
    archivos.guardar_registro(registro)

    # Armamos el radicado, lo mostramos y lo guardamos en su .txt.
    lineas = archivos.armar_radicado(registro, fecha_registro)
    print()
    for linea in lineas:
        print(linea)
    ruta = archivos.guardar_radicado(registro, lineas)

    print('\nLa PQRS quedó guardada con el radicado ' +
          archivos.id_formateado(registro) + '.')
    print('El comprobante se guardó en: ' + ruta)
    pausa()


# ---------------------------------------------------------------------
# FUNCIONES QUE USAN LAS OPCIONES 2 Y 3
# ---------------------------------------------------------------------

def mostrar_lista(registros):
    # Muestra una tabla corta con todas las PQRS de un tipo.
    # ljust() rellena con espacios para que las columnas queden derechas.
    print('\n' + 'RADICADO'.ljust(11) + 'ESTADO'.ljust(13) +
          'VENCE'.ljust(12) + 'NOMBRE'.ljust(28) + 'ASUNTO')
    for registro in registros:
        # [:26] corta el texto si es muy largo, para que no dañe la tabla.
        print(archivos.id_formateado(registro).ljust(11) +
              registro['estado_peticion'].ljust(13) +
              registro['fecha_maxima_respuesta'].ljust(12) +
              registro['nombre_completo'][:26].ljust(28) +
              registro['asunto_titulo'][:40])


def escoger_pqrs(titulo):
    # Pasos que comparten las opciones 2 y 3:
    #   1. Escoger el tipo de solicitud.
    #   2. Ver la lista de PQRS de ese tipo.
    #   3. Escribir el número de la que se quiere ver.
    # Devuelve el diccionario de la PQRS escogida, o un diccionario
    # vacío {} si no hay PQRS o si el administrador decide volver.
    print('\n' + LINEA)
    print(titulo)
    print(LINEA)

    posicion = pedir_opcion('¿De qué tipo es la PQRS?',
                            validaciones.TIPOS_SOLICITUD)
    tipo = validaciones.TIPOS_SOLICITUD[posicion]
    registros = archivos.leer_registros(tipo)

    if len(registros) == 0:
        print('\nTodavía no hay PQRS de tipo ' + tipo + '.')
        return {}

    mostrar_lista(registros)

    while True:
        respuesta = input('\nEscriba solo el NÚMERO del radicado (ejemplo: '
                          'para PET-0003 escriba 3), o 0 para volver: ')
        respuesta = respuesta.strip()

        if respuesta == '0':
            return {}

        if validaciones.solo_numeros(respuesta) and respuesta != '':
            # int() y luego str() quitan los ceros de adelante: '003' -> '3'
            numero = str(int(respuesta))
            # Buscamos la PQRS con ese número en la lista.
            for registro in registros:
                if registro['id'] == numero:
                    return registro
            print('   Error: no existe una PQRS con ese número.')
        else:
            print('   Error: escriba solo números.')


# ---------------------------------------------------------------------
# OPCIÓN 2: CONSULTAR PQRS
# ---------------------------------------------------------------------

def consultar_pqrs():
    registro = escoger_pqrs('CONSULTAR PQRS')

    # Si el diccionario está vacío, no hay nada que mostrar.
    if registro == {}:
        pausa()
        return

    # Mostramos la PQRS con el mismo formato del radicado, como pide el
    # enunciado ("usando la misma funcionalidad de imprimir radicado").
    fecha_consulta = datetime.now().strftime('%Y-%m-%d %H:%M')
    print()
    for linea in archivos.armar_radicado(registro, fecha_consulta):
        print(linea)

    # Avisamos cuánto tiempo le queda, si todavía no está solucionada.
    if reportes.esta_abierta(registro):
        print('\nTiempo: ' + reportes.describir(registro))
    pausa()


# ---------------------------------------------------------------------
# OPCIÓN 3: REGISTRAR CAMBIO EN PQRS (cambio de estado)
# ---------------------------------------------------------------------

def registrar_cambio():
    registro = escoger_pqrs('REGISTRAR CAMBIO EN PQRS')

    if registro == {}:
        pausa()
        return

    estado = registro['estado_peticion']
    print('\nLa PQRS ' + archivos.id_formateado(registro) +
          ' está en estado: ' + estado)

    # El estado solo puede avanzar un paso:
    # Registrada -> En proceso -> Solucionada
    match estado:
        case 'Registrada':
            nuevo_estado = 'En proceso'
        case 'En proceso':
            nuevo_estado = 'Solucionada'
        case _:
            # Si ya está Solucionada, no se puede cambiar más.
            print('Esta PQRS ya está solucionada. No se puede cambiar '
                  'su estado.')
            pausa()
            return

    if not pedir_si_no('¿Desea pasarla a "' + nuevo_estado + '"?'):
        print('No se hizo ningún cambio.')
        pausa()
        return

    # Si pasa a Solucionada, guardamos la fecha de hoy como fecha de
    # solución. Si pasa a En proceso, la fecha de solución sigue vacía.
    fecha_solucion = ''
    if nuevo_estado == 'Solucionada':
        fecha_solucion = reportes.fecha_hoy()

    cambio = archivos.actualizar_estado(registro['tipo_solicitud'],
                                        registro['id'], nuevo_estado,
                                        fecha_solucion)
    if cambio:
        print('Listo. La PQRS ' + archivos.id_formateado(registro) +
              ' ahora está en estado: ' + nuevo_estado)
    else:
        print('No se pudo hacer el cambio.')
    pausa()


# ---------------------------------------------------------------------
# OPCIÓN 4: ESTADÍSTICAS
# ---------------------------------------------------------------------

def mostrar_estadisticas():
    # Leemos las PQRS de los 4 archivos juntas.
    registros = archivos.leer_todos()

    # reportes.py arma el reporte como una lista de líneas.
    lineas = reportes.generar_reporte(registros)
    print()
    for linea in lineas:
        print(linea)

    # Lo exportamos a un archivo plano, como pide el objetivo del
    # enunciado.
    ruta = archivos.guardar_estadisticas(lineas)
    print('\nEl reporte también se guardó en: ' + ruta)
    pausa()


# ---------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------

def mostrar_inicio():
    # Muestra el título, el saludo y la alerta de tiempo.
    print(TITULO)
    print('Bienvenido a Firulapp - Gestión de PQRS')
    print(LINEA)
    for linea in reportes.alerta_tiempo(archivos.leer_todos()):
        print(linea)
    print(LINEA)


def main():
    # Antes de empezar, revisamos que exista la carpeta data y que
    # estén los 4 archivos. Si no está la carpeta, avisamos y paramos.
    if not archivos.preparar_archivos():
        print('No se encontró la carpeta "data". Ejecute el programa '
              'desde la carpeta principal del proyecto.')
        return

    opcion = ''
    # El menú se repite hasta que el administrador escoja 5 (Salir).
    while opcion != '5':
        mostrar_inicio()
        print('   1. Registrar PQRS')
        print('   2. Consultar PQRS')
        print('   3. Registrar Cambio en PQRS')
        print('   4. Estadísticas')
        print('   5. Salir')
        opcion = input('\nEscoja una opción: ').strip()

        match opcion:
            case '1':
                registrar_pqrs()
            case '2':
                consultar_pqrs()
            case '3':
                registrar_cambio()
            case '4':
                mostrar_estadisticas()
            case '5':
                print('\nGracias por usar Firulapp. ¡Hasta pronto!')
            case _:
                print('\nEsa opción no existe. Escriba un número del '
                      '1 al 5.')
                pausa()


# Esta línea hace que el programa arranque cuando se ejecuta main.py.
main()
