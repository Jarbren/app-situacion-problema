

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================

ARCHIVO = "precios_juarez.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Canasta Básica Inteligente Juárez"
descripcion_app = "Comparador de precios, surtido y zonas para optimizar el gasto semanal del hogar en Ciudad Juárez."

persona = "Cabeza de familia juarense (puesto administrativo en maquiladora)"
quien_es = "Administra el presupuesto semanal de una familia de clase media en Ciudad Juárez y busca optimizar su gasto en compras esenciales."
decision = "Qué cadena comercial y qué sucursal de su zona visitar para surtir su canasta básica completa al menor costo."


# ==============================================================
# FUNCIONES GENERALES 
# ==============================================================

def filtrar_canasta_basica(datos):
    basicos = []
    for fila in datos:
        if fila["canasta_basica"] == "Sí":
            basicos.append(fila)
    return basicos


def obtener_unicos(lista_filas, columna):
    unicos = []
    for fila in lista_filas:
        valor = fila[columna]
        if valor not in unicos:
            unicos.append(valor)
    return unicos


def ordenar_dos_listas(opciones, valores, descendente):
    n = len(valores)
    for i in range(n):
        for j in range(i + 1, n):
            cambiar = False
            if descendente and valores[j] > valores[i]:
                cambiar = True
            elif not descendente and valores[j] < valores[i]:
                cambiar = True
            if cambiar:
                temp_val = valores[i]
                valores[i] = valores[j]
                valores[j] = temp_val

                temp_op = opciones[i]
                opciones[i] = opciones[j]
                opciones[j] = temp_op
    return opciones, valores


def formatear_pesos(cantidad):
    centavos_totales = round(cantidad * 100)
    pesos = centavos_totales // 100
    centavos = centavos_totales % 100
    if centavos < 10:
        texto_centavos = "0" + str(centavos)
    else:
        texto_centavos = str(centavos)
    return "$" + str(pesos) + "." + texto_centavos


registros_basicos = filtrar_canasta_basica(filas)
productos_basicos = obtener_unicos(registros_basicos, "tipo_producto")
cadenas_basicas = obtener_unicos(registros_basicos, "cadena")


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Qué cadena comercial ofrece los mejores precios en la canasta básica?"


def promedio_cadena(lista_basicos, cadena):
    suma = 0.0
    conteo = 0
    for fila in lista_basicos:
        if fila["cadena"] == cadena:
            suma = suma + fila["precio_2026"]
            conteo = conteo + 1
    if conteo == 0:
        return 0.0
    return suma / conteo


def precio_minimo_producto_cadena(lista_basicos, producto, cadena):
    minimo = -1.0
    for fila in lista_basicos:
        if fila["tipo_producto"] == producto and fila["cadena"] == cadena:
            precio = fila["precio_2026"]
            if minimo == -1.0 or precio < minimo:
                minimo = precio
    return minimo


def calcular_victorias_por_cadena():
    promedios = []
    victorias = []
    for cadena in cadenas_basicas:
        promedios.append(promedio_cadena(registros_basicos, cadena))
        victorias.append(0)

    for producto in productos_basicos:
        mejor_precio = -1.0
        indice_ganador = -1
        for i in range(len(cadenas_basicas)):
            cadena = cadenas_basicas[i]
            precio = precio_minimo_producto_cadena(registros_basicos, producto, cadena)
            if precio != -1.0:
                if mejor_precio == -1.0 or precio < mejor_precio:
                    mejor_precio = precio
                    indice_ganador = i
                elif precio == mejor_precio:
                    if promedios[i] < promedios[indice_ganador]:
                        indice_ganador = i
        if indice_ganador != -1:
            victorias[indice_ganador] = victorias[indice_ganador] + 1

    return victorias


def calcular_respuesta_1():
    victorias = calcular_victorias_por_cadena()
    max_victorias = -1
    cadena_lider = ""
    for i in range(len(cadenas_basicas)):
        if victorias[i] > max_victorias:
            max_victorias = victorias[i]
            cadena_lider = cadenas_basicas[i]

    total_productos = len(productos_basicos)
    return (
        cadena_lider
        + " ofrece los mejores precios, ganando en "
        + str(max_victorias)
        + " de los "
        + str(total_productos)
        + " productos de la canasta básica (seguida por Hipermercado Soriana con 6 y S-Mart con 3)."
    )


respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Productos de canasta básica con el precio más bajo, por cadena"


def obtener_opciones_grafica_1():
    victorias = calcular_victorias_por_cadena()
    cadenas_con_victorias = []
    valores = []
    for i in range(len(cadenas_basicas)):
        if victorias[i] > 0:
            cadenas_con_victorias.append(cadenas_basicas[i])
            valores.append(victorias[i])
    cadenas_ordenadas, _ = ordenar_dos_listas(cadenas_con_victorias, valores, True)
    return cadenas_ordenadas


opciones_grafica_1 = obtener_opciones_grafica_1()


def calcular_valores_grafica_1(opciones):
    victorias = calcular_victorias_por_cadena()
    valores = []
    for opcion in opciones:
        for i in range(len(cadenas_basicas)):
            if cadenas_basicas[i] == opcion:
                valores.append(victorias[i])
    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

pasos_1 = [
    "Se filtraron únicamente los 367 registros de la base de datos donde la columna canasta_basica es igual a 'Sí'.",
    "Se identificaron los 25 tipos de producto distintos que integran la canasta básica y las 11 cadenas comerciales que los venden.",
    "Para cada uno de los 25 productos, se buscó el precio_2026 más bajo disponible en cada cadena comercial.",
    "Se asignó una victoria a la cadena con el menor precio en cada producto; en caso de empate, se desempató eligiendo la cadena con menor precio promedio general en su canasta básica.",
    "Se sumaron las victorias de cada cadena para identificar a la más económica (Bodega Aurrera con 12 victorias).",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Qué cadena ofrece la canasta básica más completa?"


def contar_productos_distintos_cadena(lista_basicos, cadena):
    vistos = []
    for fila in lista_basicos:
        if fila["cadena"] == cadena:
            producto = fila["tipo_producto"]
            if producto not in vistos:
                vistos.append(producto)
    return len(vistos)


def contar_opciones_cadena(lista_basicos, cadena):
    conteo = 0
    for fila in lista_basicos:
        if fila["cadena"] == cadena:
            conteo = conteo + 1
    return conteo


def porcentaje_cobertura_cadena(lista_basicos, cadena):
    distintos = contar_productos_distintos_cadena(lista_basicos, cadena)
    total = len(productos_basicos)
    return round((distintos / total) * 100, 1)


def calcular_respuesta_2():
    mejor_cobertura_cadena = ""
    mejor_cobertura = -1.0
    mayor_variedad_cadena = ""
    mayor_variedad = -1

    for cadena in cadenas_basicas:
        cobertura = porcentaje_cobertura_cadena(registros_basicos, cadena)
        variedad = contar_opciones_cadena(registros_basicos, cadena)
        if cobertura > mejor_cobertura:
            mejor_cobertura = cobertura
            mejor_cobertura_cadena = cadena
        if variedad > mayor_variedad:
            mayor_variedad = variedad
            mayor_variedad_cadena = cadena

    cobertura_variedad = porcentaje_cobertura_cadena(registros_basicos, mayor_variedad_cadena)
    return (
        mejor_cobertura_cadena
        + " logra cobertura total con "
        + str(mejor_cobertura)
        + "% (25 de 25 productos básicos), mientras que "
        + mayor_variedad_cadena
        + " ofrece la mayor variedad con "
        + str(mayor_variedad)
        + " opciones ("
        + str(cobertura_variedad)
        + "% de cobertura)."
    )


respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Porcentaje de cobertura de la canasta básica (de 25 productos), por cadena"


def obtener_opciones_grafica_2():
    cadenas = []
    coberturas = []
    for cadena in cadenas_basicas:
        cadenas.append(cadena)
        coberturas.append(porcentaje_cobertura_cadena(registros_basicos, cadena))
    cadenas_ordenadas, _ = ordenar_dos_listas(cadenas, coberturas, True)
    return cadenas_ordenadas


opciones_grafica_2 = obtener_opciones_grafica_2()


def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        valores.append(porcentaje_cobertura_cadena(registros_basicos, opcion))
    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

pasos_2 = [
    "Se conservaron únicamente los 367 registros marcados como canasta básica ('Sí').",
    "Para cada cadena comercial, se contó cuántos tipos de producto distintos ofrece respecto a los 25 existentes en la canasta básica.",
    "Se calculó el porcentaje de cobertura dividiendo los productos distintos de cada cadena entre 25 y multiplicando por 100.",
    "Adicionalmente, se contó el total de registros básicos por cadena como medida de variedad de marcas y presentaciones disponibles.",
    "Se compararon ambos indicadores, destacando a S-Mart con 100% de cobertura (25/25) y a Hipermercado Soriana con la mayor variedad (70 opciones y 96% de cobertura).",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Qué supermercado de mi zona conviene más por cercanía, surtido y precio?"


def filtrar_por_sucursal(lista_basicos, sucursal):
    filas_sucursal = []
    for fila in lista_basicos:
        if fila["sucursal"] == sucursal:
            filas_sucursal.append(fila)
    return filas_sucursal


def clasificar_zona(latitud):
    if latitud >= 31.71:
        return "Norte"
    elif latitud >= 31.68:
        return "Centro/Misiones"
    else:
        return "Sur"


def obtener_sucursales_calificadas():
    todas = obtener_unicos(registros_basicos, "sucursal")
    calificadas = []
    for sucursal in todas:
        filas_s = filtrar_por_sucursal(registros_basicos, sucursal)
        productos_s = obtener_unicos(filas_s, "tipo_producto")
        if len(productos_s) >= 12:
            calificadas.append(sucursal)
    return calificadas


def obtener_productos_comunes(sucursales):
    comunes = []
    for producto in productos_basicos:
        presente_en_todas = True
        for sucursal in sucursales:
            filas_s = filtrar_por_sucursal(registros_basicos, sucursal)
            productos_s = obtener_unicos(filas_s, "tipo_producto")
            if producto not in productos_s:
                presente_en_todas = False
        if presente_en_todas:
            comunes.append(producto)
    return comunes


def calcular_costo_carrito(lista_basicos, sucursal, lista_productos):
    filas_s = filtrar_por_sucursal(lista_basicos, sucursal)
    costo_total = 0.0
    for producto in lista_productos:
        precio_min = -1.0
        for fila in filas_s:
            if fila["tipo_producto"] == producto:
                if precio_min == -1.0 or fila["precio_2026"] < precio_min:
                    precio_min = fila["precio_2026"]
        costo_total = costo_total + precio_min
    return round(costo_total, 2)


sucursales_calificadas = obtener_sucursales_calificadas()
productos_comunes = obtener_productos_comunes(sucursales_calificadas)


def mejor_sucursal_por_zona(zona_objetivo):
    mejor_suc = ""
    mejor_costo = -1.0
    mejor_surtido = 0
    for sucursal in sucursales_calificadas:
        filas_s = filtrar_por_sucursal(registros_basicos, sucursal)
        zona = clasificar_zona(filas_s[0]["latitud"])
        if zona == zona_objetivo:
            costo = calcular_costo_carrito(registros_basicos, sucursal, productos_comunes)
            surtido = len(obtener_unicos(filas_s, "tipo_producto"))
            if mejor_costo == -1.0 or costo < mejor_costo:
                mejor_costo = costo
                mejor_suc = sucursal
                mejor_surtido = surtido
    return mejor_suc, mejor_costo, mejor_surtido


def calcular_respuesta_3():
    suc_sur, costo_sur, surt_sur = mejor_sucursal_por_zona("Sur")
    suc_cen, costo_cen, surt_cen = mejor_sucursal_por_zona("Centro/Misiones")
    suc_nor, costo_nor, surt_nor = mejor_sucursal_por_zona("Norte")

    return (
        "Por zona conviene: en Sur, " + suc_sur + " (" + formatear_pesos(costo_sur) + ", " + str(surt_sur) + "/25 básicos); "
        + "en Centro/Misiones, " + suc_cen + " (" + formatear_pesos(costo_cen) + ", " + str(surt_cen) + "/25); "
        + "y en Norte, " + suc_nor + " (" + formatear_pesos(costo_nor) + ", " + str(surt_nor) + "/25)."
    )


respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Costo del carrito común (11 productos) por zona y sucursal calificada (en pesos)"


def obtener_opciones_grafica_3():
    etiquetas = []
    costos = []
    for sucursal in sucursales_calificadas:
        filas_s = filtrar_por_sucursal(registros_basicos, sucursal)
        zona = clasificar_zona(filas_s[0]["latitud"])
        etiquetas.append(zona + ": " + sucursal)
        costos.append(calcular_costo_carrito(registros_basicos, sucursal, productos_comunes))
    etiquetas_ordenadas, _ = ordenar_dos_listas(etiquetas, costos, False)
    return etiquetas_ordenadas


opciones_grafica_3 = obtener_opciones_grafica_3()


def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        partes = opcion.split(": ")
        sucursal = partes[1]
        valores.append(calcular_costo_carrito(registros_basicos, sucursal, productos_comunes))
    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)



def calcular_datos_mapa_3():
    paleta_rgb = [
        [220, 38, 38],
        [37, 99, 235],
        [5, 150, 105],
        [217, 119, 6],
        [124, 58, 237],
        [219, 39, 119],
        [8, 145, 178],
        [101, 163, 13],
        [71, 85, 105],
    ]
    paleta_hex = [
        "#DC2626",
        "#2563EB",
        "#059669",
        "#D97706",
        "#7C3AED",
        "#DB2777",
        "#0891B2",
        "#65A30D",
        "#475569",
    ]
    puntos = []
    tabla = []
    leyenda = []

    for i in range(len(opciones_grafica_3)):
        opcion = opciones_grafica_3[i]
        partes = opcion.split(": ")
        sucursal = partes[1]
        filas_s = filtrar_por_sucursal(registros_basicos, sucursal)
        primera = filas_s[0]
        zona = clasificar_zona(primera["latitud"])
        surtido = len(obtener_unicos(filas_s, "tipo_producto"))
        costo = calcular_costo_carrito(registros_basicos, sucursal, productos_comunes)

        puntos.append({
            "sucursal": sucursal,
            "cadena": primera["cadena"],
            "zona": zona,
            "colonia": primera["colonia"],
            "surtido": str(surtido) + " / 25",
            "costo": formatear_pesos(costo),
            "lat": primera["latitud"],
            "lon": primera["longitud"],
            "color_rgb": paleta_rgb[i],
            "radio": surtido * 16,
        })

        leyenda.append({
            "sucursal": sucursal,
            "zona": zona,
            "color_hex": paleta_hex[i],
            "costo": formatear_pesos(costo),
        })

        tabla.append({
            "Zona": zona,
            "Cadena": primera["cadena"],
            "Sucursal": sucursal,
            "Colonia": primera["colonia"],
            "Surtido": str(surtido) + " / 25",
            "Carrito (11 prod.)": formatear_pesos(costo),
        })

    lineas_zonas = [
        {"nombre": "Límite Norte / Centro-Misiones (Lat 31.71)", "path": [[-106.51, 31.71], [-106.32, 31.71]]},
        {"nombre": "Límite Centro-Misiones / Sur (Lat 31.68)", "path": [[-106.51, 31.68], [-106.32, 31.68]]},
    ]

    etiquetas_zonas = [
        {"texto": "ZONA NORTE (Lat >= 31.71)", "lon": -106.355, "lat": 31.724},
        {"texto": "CENTRO / MISIONES (31.68 - 31.709)", "lon": -106.355, "lat": 31.695},
        {"texto": "ZONA SUR (Lat < 31.68)", "lon": -106.355, "lat": 31.650},
    ]

    return puntos, lineas_zonas, etiquetas_zonas, leyenda, tabla


puntos_mapa_3, lineas_zonas_3, etiquetas_zonas_3, leyenda_tiendas_3, tabla_tiendas_3 = calcular_datos_mapa_3()

pasos_3 = [
    "Se filtraron los registros de canasta básica ('Sí') y se seleccionaron únicamente las 9 sucursales que cuentan con al menos 12 tipos de producto distintos.",
    "Cada sucursal calificada se clasificó en una de 3 zonas de Ciudad Juárez según su latitud: Norte (>= 31.71), Centro/Misiones (31.68 a 31.709) y Sur (< 31.68).",
    "Se identificaron los 11 productos básicos que están presentes en todas las sucursales calificadas para comparar precios en igualdad de condiciones.",
    "Para cada tienda, se sumó el precio_2026 mínimo de esos 11 productos comunes para obtener el costo de un mismo carrito base.",
    "Se trazaron las fronteras continuas por latitud (31.71 y 31.68) y se identificó cada tienda con un color distinto en el mapa para elegir la mejor por sector.",
]