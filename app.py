

import streamlit as st
import pydeck as pdk


if not st.runtime.exists():
    import sys
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__, "--server.runOnSave", "true", "--server.showEmailPrompt", "false"]
    sys.exit(cli.main())

import logica

st.set_page_config(page_title=logica.nombre_app, page_icon="🛒", layout="wide")


def grafica(titulo, opciones, valores, nombre_opciones, nombre_valores):
    if len(opciones) == 0:
        return
    st.subheader("📊 " + titulo)
    if len(opciones) != len(valores):
        st.warning(f"La gráfica no se puede dibujar: en logica.py, {nombre_opciones} tiene {len(opciones)} "
                   f"elementos y {nombre_valores} tiene {len(valores)}. Deben tener los mismos.")
        return
    etiquetas = []
    for opcion in opciones:
        etiquetas.append(str(opcion))
    st.bar_chart({"Opción": etiquetas, "Valor": valores}, x="Opción", y="Valor", sort=False, color="#0F766E")


def pasos(lista):
    with st.container(border=True):
        st.subheader("⚙️ Cómo se calculó")
        texto = ""
        numero = 1
        for paso in lista:
            texto = texto + str(numero) + ". " + str(paso) + "\n"
            numero = numero + 1
        st.markdown(texto)


def pagina_de_pregunta(numero, icono, pregunta, respuesta, titulo, opciones, valores, lista_de_pasos):
    st.caption("PREGUNTA " + str(numero) + " DE 3")
    st.title(icono + " " + pregunta)
    with st.container(border=True):
        st.caption("✅ RESPUESTA PRINCIPAL")
        st.subheader(respuesta)
    grafica(titulo, opciones, valores, "opciones_grafica_" + str(numero), "valores_grafica_" + str(numero))
    pasos(lista_de_pasos)


def inicio():
    st.title("🛒 " + logica.nombre_app)
    st.markdown("*" + logica.descripcion_app + "*")
    st.divider()

    # Tarjetas de métricas rápidas
    m1, m2, m3 = st.columns(3)
    with m1:
        with st.container(border=True):
            st.metric(label="🏆 Cadena más económica", value="Bodega Aurrera", delta="12 de 25 productos más baratos")
    with m2:
        with st.container(border=True):
            st.metric(label="🛍️ Mayor cobertura básica", value="S-Mart (100%)", delta="Soriana Hiper: 70 opciones (96%)")
    with m3:
        with st.container(border=True):
            st.metric(label="📍 Carrito más barato (Sur)", value="$320.50", delta="Bodega Aurrera Suc. 2224")

    st.divider()
    st.subheader("Resumen de hallazgos")

    columna_1, columna_2, columna_3 = st.columns(3)
    with columna_1:
        with st.container(border=True):
            st.caption("💰 " + logica.pregunta_1)
            st.write("**" + logica.respuesta_1 + "**")
    with columna_2:
        with st.container(border=True):
            st.caption("📦 " + logica.pregunta_2)
            st.write("**" + logica.respuesta_2 + "**")
    with columna_3:
        with st.container(border=True):
            st.caption("🗺️ " + logica.pregunta_3)
            st.write("**" + logica.respuesta_3 + "**")

    st.divider()
    st.caption(f"La app analiza las {len(logica.filas)} filas de {logica.ARCHIVO} (367 registros de canasta básica en Ciudad Juárez).")
    with st.expander("🔍 Ver una fila de ejemplo de la base de datos"):
        st.write(logica.filas[0])


def pregunta_1():
    pagina_de_pregunta(1, "💰", logica.pregunta_1, logica.respuesta_1,
                       getattr(logica, "titulo_grafica_1", ""),
                       getattr(logica, "opciones_grafica_1", []),
                       getattr(logica, "valores_grafica_1", []),
                       logica.pasos_1)


def pregunta_2():
    pagina_de_pregunta(2, "📦", logica.pregunta_2, logica.respuesta_2,
                       getattr(logica, "titulo_grafica_2", ""),
                       getattr(logica, "opciones_grafica_2", []),
                       getattr(logica, "valores_grafica_2", []),
                       logica.pasos_2)


def pregunta_3():
    st.caption("PREGUNTA 3 DE 3")
    st.title("🗺️ " + logica.pregunta_3)
    with st.container(border=True):
        st.caption("✅ RESPUESTA PRINCIPAL")
        st.subheader(logica.respuesta_3)

    st.subheader("📍 Mapa de sucursales calificadas y delimitación por zonas")

    capa_lineas = pdk.Layer(
        "PathLayer",
        data=logica.lineas_zonas_3,
        get_path="path",
        get_color=[15, 23, 42, 220],
        width_scale=20,
        width_min_pixels=3,
    )

    capa_tiendas = pdk.Layer(
        "ScatterplotLayer",
        data=logica.puntos_mapa_3,
        get_position=["lon", "lat"],
        get_fill_color="color_rgb",
        get_line_color=[255, 255, 255],
        line_width_min_pixels=2,
        stroked=True,
        get_radius="radio",
        radius_min_pixels=9,
        radius_max_pixels=22,
        pickable=True,
    )

    capa_etiquetas = pdk.Layer(
        "TextLayer",
        data=logica.etiquetas_zonas_3,
        get_position=["lon", "lat"],
        get_text="texto",
        get_size=13,
        get_color=[15, 23, 42, 230],
    )

    vista = pdk.ViewState(latitude=31.685, longitude=-106.42, zoom=10.8, pitch=0)

    tooltip = {
        "html": "<b>{sucursal}</b><br/>Cadena: {cadena}<br/>Zona: {zona}<br/>Colonia: {colonia}<br/>Surtido: {surtido}<br/>Carrito base: {costo}",
        "style": {"backgroundColor": "#0F172A", "color": "white"},
    }

    st.pydeck_chart(
        pdk.Deck(
            layers=[capa_lineas, capa_tiendas, capa_etiquetas],
            initial_view_state=vista,
            tooltip=tooltip,
            map_style="light",
        )
    )

    st.caption("Las líneas continuas marcan las fronteras de latitud (31.71 y 31.68). Pasa el cursor sobre cualquier círculo para ver su detalle.")

    st.markdown("**Identificación por color de tienda:**")
    columnas_leyenda = st.columns(3)
    indice = 0
    for item in logica.leyenda_tiendas_3:
        col_actual = columnas_leyenda[indice % 3]
        col_actual.markdown(
            f"<span style='color:{item['color_hex']}; font-size:18px;'>●</span> "
            f"**{item['sucursal']}** ({item['zona']} — {item['costo']})",
            unsafe_allow_html=True,
        )
        indice = indice + 1

    st.divider()
    st.subheader("📋 Comparativa detallada de tiendas calificadas")
    st.dataframe(logica.tabla_tiendas_3, use_container_width=True, hide_index=True)

    grafica(getattr(logica, "titulo_grafica_3", ""),
            getattr(logica, "opciones_grafica_3", []),
            getattr(logica, "valores_grafica_3", []),
            "opciones_grafica_3", "valores_grafica_3")
    pasos(logica.pasos_3)


pagina = st.navigation([
    st.Page(inicio, title="Inicio", icon="🏠", default=True),
    st.Page(pregunta_1, title="Pregunta 1: Precios", icon="💰"),
    st.Page(pregunta_2, title="Pregunta 2: Surtido", icon="📦"),
    st.Page(pregunta_3, title="Pregunta 3: Zonas y Mapa", icon="🗺️"),
])

with st.sidebar:
    st.markdown("### 🛒 Canasta Juárez")
    with st.container(border=True):
        st.caption("👤 ESTA APP ES PARA")
        st.markdown("**" + logica.persona + "**")
        st.write(logica.quien_es)
        st.divider()
        st.caption("🎯 SU DECISIÓN")
        st.write(logica.decision)

pagina.run()