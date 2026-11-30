# =====================================================================
# validaciones.py
# Proyecto: Firulapp - Gestor de PQRS para MEPEGA
# Responsable: Miguel Ángel Gaviria Aristizábal
#
# ¿Qué hay en este archivo?
# Aquí están todas las funciones que revisan si un dato está bien
# escrito antes de guardarlo: el nombre, el documento, el teléfono,
# el correo, la dirección, el asunto, la descripción y las fechas.
#
# ¿Cómo funcionan?
# Todas siguen la misma idea: reciben el texto que escribió el
# administrador y devuelven (return) un mensaje.
#   - Si el dato está bien, devuelven un texto vacío: ''
#   - Si el dato está mal, devuelven un texto explicando el error.
# Así, en main.py solo preguntamos: ¿el mensaje está vacío? Si sí,
# el dato sirve. Si no, mostramos el error y pedimos el dato otra vez.
# =====================================================================

# Traemos la clase datetime de la librería datetime (igual que en clase)
# para saber cuál es la fecha de hoy.
from datetime import datetime

# Esta es la lista de los números del 0 al 9. La usamos para revisar,
# letra por letra, si un texto tiene solo números.
NUMEROS = '0123456789'

# ---------------------------------------------------------------------
# VALORES PERMITIDOS
# Estas listas tienen las únicas opciones que acepta el programa en
# cada campo, copiadas tal cual del enunciado. En el menú se muestran
# numeradas y el administrador escoge escribiendo el número, así no se
# puede colar un valor mal escrito.
# Las usan main.py (para los menús) y reportes.py (para contar).
# ---------------------------------------------------------------------
TIPOS_SOLICITUD = ['Petición', 'Queja', 'Reclamo', 'Sugerencia']

# En el archivo se guarda solo la sigla (CC, TI...), como pide el
# enunciado. En el menú mostramos también el nombre completo.
TIPOS_DOCUMENTO = ['CC', 'TI', 'CE', 'PP', 'NIT']
NOMBRES_DOCUMENTO = [
    'CC - Cédula de ciudadanía',
    'TI - Tarjeta de identidad',
    'CE - Cédula de extranjería',
    'PP - Pasaporte',
    'NIT - NIT',
]

TIPOS_TELEFONO = ['Celular', 'Fijo', 'Corporativo', 'Otro']

CANALES = ['Presencial', 'Correo electrónico', 'Página web', 'Teléfono',
           'Redes sociales', 'Otro']

MASCOTAS = ['Perro', 'Gato']

CAMPUS = [
    'Campus Medellín - Ciudad Universitaria',
    'Campus Medellín - Ciudadela Robledo',
    'Campus en el Área de la salud',
    'Campus Medellín - Sede de Posgrado',
    'Campus Medellín - Edificio San Ignacio',
    'Campus Medellín - Antigua Escuela de Derecho',
    'Campus Medellín - Edificio Antioquia',
    'Campus Medellín - Casas Patrimoniales',
    'Campus Medellín - Edificio de Extensión',
]

# Los estados van en orden: una PQRS solo puede avanzar al siguiente.
ESTADOS = ['Registrada', 'En proceso', 'Solucionada']


def tiene_punto_y_coma(texto):
    # En los archivos .txt separamos los datos con punto y coma (;).
    # Si alguien escribe un ; dentro de un dato, se dañaría la lectura
    # del archivo, porque el programa creería que ahí empieza otro dato.
    # Por eso revisamos si el texto tiene ese caracter.
    # El operador "in" nos dice si el ; está dentro del texto.
    if ';' in texto:
        return True
    return False


def solo_numeros(texto):
    # Revisa si TODOS los caracteres del texto son números.
    # Recorremos el texto letra por letra con un ciclo for.
    for caracter in texto:
        # Si encontramos un caracter que no está en la lista de números,
        # ya sabemos que el texto no es solo números.
        if caracter not in NUMEROS:
            return False
    # Si el ciclo terminó sin encontrar nada raro, todo eran números.
    return True


def validar_nombre(nombre):
    # Reglas del enunciado para el nombre completo:
    #   - Obligatorio.
    #   - Entre 3 y 100 caracteres.
    #   - Solo letras (con tildes y ñ), espacios, apóstrofes (') y guiones (-).
    #   - No permite números ni otros símbolos.

    # Primero revisamos que no esté vacío.
    if nombre == '':
        return 'El nombre es obligatorio, no lo puede dejar vacío.'

    # len() nos dice cuántos caracteres tiene el texto.
    if len(nombre) < 3 or len(nombre) > 100:
        return 'El nombre debe tener entre 3 y 100 caracteres.'

    # Revisamos letra por letra.
    for caracter in nombre:
        # isalpha() devuelve True si el caracter es una letra.
        # Las letras con tilde (á, é, í, ó, ú) y la ñ también cuentan
        # como letras, así que pasan sin problema.
        if caracter.isalpha():
            continue
        # Si no es letra, solo dejamos pasar el espacio, el apóstrofe
        # y el guion, que son los permitidos en nombres.
        if caracter in " '-":
            continue
        # Si llegamos aquí, es un número o un símbolo no permitido.
        if caracter in NUMEROS:
            return 'El nombre no puede tener números.'
        return 'El nombre tiene un caracter no permitido: ' + caracter

    # Si pasó todas las revisiones, el nombre está bien.
    return ''


def validar_numero_documento(numero):
    # Reglas: obligatorio, solo números, entre 3 y 15 dígitos.
    if numero == '':
        return 'El número de documento es obligatorio.'
    if not solo_numeros(numero):
        return 'El número de documento solo puede tener números.'
    if len(numero) < 3 or len(numero) > 15:
        return 'El número de documento debe tener entre 3 y 15 dígitos.'
    return ''


def validar_telefono(telefono):
    # Reglas: obligatorio, solo números y exactamente 10 dígitos.
    if telefono == '':
        return 'El teléfono es obligatorio.'
    if not solo_numeros(telefono):
        return 'El teléfono solo puede tener números, sin letras ni espacios.'
    if len(telefono) != 10:
        return 'El teléfono debe tener exactamente 10 dígitos.'
    return ''


def validar_correo(correo):
    # Reglas del enunciado para el correo:
    #   - Obligatorio y máximo 254 caracteres.
    #   - Debe tener un único @.
    #   - Debe tener la forma correo@dominio.com (un dominio válido).
    if correo == '':
        return 'El correo es obligatorio.'
    if len(correo) > 254:
        return 'El correo no puede tener más de 254 caracteres.'

    # Un correo no lleva espacios.
    if ' ' in correo:
        return 'El correo no puede tener espacios.'

    # Tampoco puede tener punto y coma, porque es nuestro separador.
    if tiene_punto_y_coma(correo):
        return 'El correo no puede tener punto y coma (;).'

    # count() cuenta cuántas veces aparece un caracter en el texto.
    if correo.count('@') != 1:
        return 'El correo debe tener un solo símbolo @.'

    # split('@') parte el correo en dos pedazos: lo que va antes del @
    # (el usuario) y lo que va después (el dominio).
    partes = correo.split('@')
    usuario = partes[0]
    dominio = partes[1]

    # Antes del @ tiene que haber algo escrito.
    if usuario == '':
        return 'Falta la parte antes del @ (ejemplo: usuario@correo.com).'

    # El dominio tiene que tener por lo menos un punto (ejemplo: correo.com).
    if '.' not in dominio:
        return 'El dominio del correo no es válido (ejemplo: correo.com).'

    # Partimos el dominio por los puntos. Por ejemplo, "udea.edu.co"
    # queda como la lista ['udea', 'edu', 'co'].
    pedazos = dominio.split('.')

    # Ningún pedazo puede quedar vacío. Esto pasa si el dominio empieza
    # o termina en punto, o si tiene dos puntos seguidos (correo..com).
    for pedazo in pedazos:
        if pedazo == '':
            return 'El dominio del correo no es válido (ejemplo: correo.com).'

    # La última parte (com, co, org...) debe tener mínimo 2 letras.
    # Con [-1] tomamos el último elemento de la lista.
    final = pedazos[-1]
    if len(final) < 2 or not final.isalpha():
        return 'El final del correo no es válido (ejemplo: .com o .co).'

    return ''


def validar_direccion(direccion):
    # La dirección es OPCIONAL. Si viene vacía, está bien, y en el
    # radicado se mostrará como "N/A".
    if direccion == '':
        return ''

    # Si la escribieron, debe tener entre 5 y 200 caracteres.
    if len(direccion) < 5 or len(direccion) > 200:
        return 'La dirección debe tener entre 5 y 200 caracteres.'

    # Solo se permiten letras, números, espacios y los caracteres
    # comunes de las direcciones: # - . /
    for caracter in direccion:
        if caracter.isalpha() or caracter in NUMEROS:
            continue
        if caracter in ' #-./':
            continue
        return 'La dirección tiene un caracter no permitido: ' + caracter

    return ''


def validar_asunto(asunto):
    # Reglas: obligatorio, entre 5 y 150 caracteres, y solo letras,
    # números y signos de puntuación básicos.
    if asunto == '':
        return 'El asunto es obligatorio.'
    if len(asunto) < 5 or len(asunto) > 150:
        return 'El asunto debe tener entre 5 y 150 caracteres.'

    # Estos son los signos de puntuación básicos que dejamos usar.
    # No incluimos el punto y coma (;) porque es nuestro separador.
    signos = " .,:¿?¡!()-'\""
    for caracter in asunto:
        if caracter.isalpha() or caracter in NUMEROS:
            continue
        if caracter in signos:
            continue
        return 'El asunto tiene un caracter no permitido: ' + caracter

    return ''


def validar_descripcion(descripcion):
    # Reglas: obligatoria, no puede estar vacía ni tener solo espacios,
    # mínimo 20 y máximo 2000 caracteres. Es texto libre.

    # strip() quita los espacios del inicio y del final. Si después de
    # quitarlos no queda nada, es porque solo había espacios.
    if descripcion.strip() == '':
        return 'La descripción no puede estar vacía ni tener solo espacios.'
    if len(descripcion) < 20:
        return 'La descripción debe tener mínimo 20 caracteres.'
    if len(descripcion) > 2000:
        return 'La descripción no puede pasar de 2000 caracteres.'
    if tiene_punto_y_coma(descripcion):
        return 'La descripción no puede tener punto y coma (;).'
    return ''


def es_bisiesto(anio):
    # Un año es bisiesto (febrero tiene 29 días) si:
    #   - se puede dividir por 4 y NO por 100, o
    #   - se puede dividir por 400.
    # El operador % nos da el residuo de la división. Si el residuo
    # es 0, la división es exacta.
    if anio % 4 == 0 and anio % 100 != 0:
        return True
    if anio % 400 == 0:
        return True
    return False


def validar_fecha(fecha):
    # Revisa que la fecha esté escrita como AAAA-MM-DD (ejemplo:
    # 2026-11-23), que sea una fecha que exista en el calendario y
    # que no sea una fecha futura.

    # La fecha debe tener exactamente 10 caracteres: 2026-11-23
    if len(fecha) != 10:
        return 'La fecha debe escribirse así: AAAA-MM-DD (ej: 2026-11-23).'

    # Los guiones deben estar en las posiciones 4 y 7 (contando desde 0).
    if fecha[4] != '-' or fecha[7] != '-':
        return 'La fecha debe escribirse así: AAAA-MM-DD (ej: 2026-11-23).'

    # Partimos la fecha por los guiones: '2026-11-23' -> ['2026','11','23']
    partes = fecha.split('-')

    # Revisamos que cada parte tenga solo números.
    for parte in partes:
        if not solo_numeros(parte):
            return 'La fecha solo puede tener números y guiones.'

    # Convertimos cada parte a número entero con int().
    anio = int(partes[0])
    mes = int(partes[1])
    dia = int(partes[2])

    # El mes debe estar entre 1 y 12.
    if mes < 1 or mes > 12:
        return 'El mes debe estar entre 01 y 12.'

    # Lista con los días que tiene cada mes, de enero a diciembre.
    dias_por_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # Si el año es bisiesto, febrero (posición 1 de la lista) tiene 29.
    if es_bisiesto(anio):
        dias_por_mes[1] = 29

    # Restamos 1 al mes porque las listas empiezan en la posición 0.
    if dia < 1 or dia > dias_por_mes[mes - 1]:
        return 'Ese día no existe en ese mes.'

    # Por último, revisamos que no sea una fecha futura.
    # Sacamos la fecha de hoy con datetime.today() y la convertimos a
    # texto con strftime(), con el mismo formato AAAA-MM-DD.
    hoy = datetime.today().strftime('%Y-%m-%d')

    # Como las dos fechas están escritas como AAAA-MM-DD, se pueden
    # comparar como texto: una fecha mayor es una fecha más adelante.
    if fecha > hoy:
        return 'La fecha de radicación no puede ser una fecha futura.'

    return ''


def validar_opcion(texto, cantidad_opciones):
    # Revisa que lo que escribió el administrador sea un número de
    # opción válido, por ejemplo entre 1 y 9 si hay 9 campus.
    if texto == '' or not solo_numeros(texto):
        return 'Debe escribir el número de la opción.'
    numero = int(texto)
    if numero < 1 or numero > cantidad_opciones:
        return (f'Esa opción no existe. Escriba un número del 1 al '
                f'{cantidad_opciones}.')
    return ''
