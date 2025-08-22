# Declara las imágenes
image bg_room = "images/bg_room.png"
image bg_street_night = "images/bg_street_night.png"
image bg_luxurious_room = "images/bg_luxurious_room.png"
image bg_dark_alley = "images/bg_dark_alley.png"
image bg_warehouse_night = "images/bg_warehouse_night.png"
image buenos_aires = "images/buenos_aires.png"

image gian_marco = "images/gian_marco_neutral.png"
image gian_marco_smile = "images/gian_marco_sonriendo.png"
image don_costello = "images/don_costello.png"
image figura_misteriosa = "images/figura_misteriosa.png"
image hombre_corpulento = "images/hombre_corpulento.png"
image cantinero = "images/cantinero.png"
image flaco_ariel = "images/flaco_ariel.png"
image flaco_ariel_2 = "images/flaco_ariel_2.png"
image hombre_de_traje = "images/hombre_de_traje.png"
image moretti_1 = "images/moretti_1.png"
image moretti_2 = "images/moretti_2.png"
image viejo_moretti = "images/viejo_moretti.png"
image sombra = "images/sombra.png"

# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:
define narrator = Character(None)
define e = Character("Gian Marco", image="gian_marco")
define e_smile = Character("Gian Marco", image="gian_marco_smile")
define f = Character("Figura Misteriosa", image="figura_misteriosa")
define c = Character("Don Costello", image="don_costello")
define h2 = Character("Hombre de Traje", image="hombre_de_traje")
define fa = Character("El Flaco Ariel", image="flaco_ariel")
define fa_2 = Character("El Flaco Ariel", image="flaco_ariel_2")
define db = Character("Dueño del bar", image="cantinero")
define m1 = Character("Moretti", image="moretti_1")
define m2 = Character("Moretti", image="moretti_2")
define vm = Character("Viejo Moretti", image="viejo_moretti")
define s = Character("Sombra", image="sombra")
define h = Character("Hombre Corpulento")
define parca = Character("La Parca", image="parca")

# Define las estadísticas del jugador con rangos más detallados
default lealtad = 0          # -100 a +100 (Lealtad a la familia)
default respeto = 0          # -100 a +100 (Respeto en las calles)
default karma = 0            # -100 a +100 (Bondad vs Maldad)
default salud = 100          # 0 a 100 (Salud física)
default astucia = 0          # 0 a 100 (Inteligencia y planificación)
default influencia = 0       # -50 a +50 (Influencia en la ciudad)
default dinero = 0           # 0 a 10000 (Dinero disponible)

# Funciones para validar y ajustar estadísticas
init python:
    def ajustar_estadistica(stat, valor, min_valor=-100, max_valor=100):
        """Ajusta una estadística dentro de rangos válidos"""
        if stat == "lealtad":
            store.lealtad = max(min_valor, min(max_valor, store.lealtad + valor))
        elif stat == "respeto":
            store.respeto = max(min_valor, min(max_valor, store.respeto + valor))
        elif stat == "karma":
            store.karma = max(min_valor, min(max_valor, store.karma + valor))
        elif stat == "salud":
            store.salud = max(0, min(100, store.salud + valor))
        elif stat == "astucia":
            store.astucia = max(0, min(100, store.astucia + valor))
        elif stat == "influencia":
            store.influencia = max(-50, min(50, store.influencia + valor))
        elif stat == "dinero":
            store.dinero = max(0, min(10000, store.dinero + valor))
    
    def obtener_rango_estadistica(valor):
        """Retorna el rango descriptivo de una estadística"""
        if valor >= 80:
            return "Excelente"
        elif valor >= 60:
            return "Alto"
        elif valor >= 40:
            return "Medio"
        elif valor >= 20:
            return "Bajo"
        elif valor >= 0:
            return "Muy Bajo"
        elif valor >= -20:
            return "Negativo"
        elif valor >= -40:
            return "Muy Negativo"
        elif valor >= -60:
            return "Crítico"
        else:
            return "Desastroso"
    
    # Sistema de Reputación y Progresión
    def calcular_reputacion_total():
        """Calcula la reputación total basada en múltiples factores"""
        # Base de reputación
        base_reputacion = (store.respeto + store.influencia * 2) / 2
        
        # Modificadores
        if store.astucia > 50:
            base_reputacion += 10
        if store.lealtad > 0:
            base_reputacion += 5
        if store.karma < -50:
            base_reputacion -= 10
        
        # Bonus por dinero (indica éxito)
        if store.dinero > 5000:
            base_reputacion += 15
        elif store.dinero > 2000:
            base_reputacion += 10
        elif store.dinero > 500:
            base_reputacion += 5
        
        return max(-100, min(100, base_reputacion))
    
    def obtener_escala_reputacion():
        """Retorna la escala de reputación actual del jugador"""
        reputacion = calcular_reputacion_total()
        
        if reputacion >= 90:
            return "CAPI DI TUTTI CAPI"
        elif reputacion >= 75:
            return "DON"
        elif reputacion >= 60:
            return "COSIGLIERI"
        elif reputacion >= 45:
            return "JEFE"
        elif reputacion >= 30:
            return "MATON"
        elif reputacion >= 15:
            return "NOVATO"
        else:
            return "DESCONOCIDO"
    
    def obtener_requisitos_siguiente_nivel():
        """Retorna los requisitos para el siguiente nivel de reputación"""
        escala_actual = obtener_escala_reputacion()
        
        if escala_actual == "DESCONOCIDO":
            return {"reputacion": 15, "dinero": 100, "descripcion": "Para convertirte en NOVATO"}
        elif escala_actual == "NOVATO":
            return {"reputacion": 30, "dinero": 500, "descripcion": "Para convertirte en MATON"}
        elif escala_actual == "MATON":
            return {"reputacion": 45, "dinero": 1500, "descripcion": "Para convertirte en JEFE"}
        elif escala_actual == "JEFE":
            return {"reputacion": 60, "dinero": 3000, "descripcion": "Para convertirte en COSIGLIERI"}
        elif escala_actual == "COSIGLIERI":
            return {"reputacion": 75, "dinero": 6000, "descripcion": "Para convertirte en DON"}
        elif escala_actual == "DON":
            return {"reputacion": 90, "dinero": 10000, "descripcion": "Para convertirte en CAPI DI TUTTI CAPI"}
        else:
            return {"reputacion": 100, "dinero": 10000, "descripcion": "Ya has alcanzado el máximo nivel"}
    
    def verificar_victoria():
        """Verifica si el jugador ha alcanzado la victoria"""
        if obtener_escala_reputacion() == "CAPI DI TUTTI CAPI":
            renpy.jump("victoria_final")
    
    def mostrar_estado_actual():
        """Muestra el estado actual del jugador"""
        return True

# El juego comienza aquí.

label start:
    # Mostrar estadísticas en pantalla
    show screen stats_display

    play music "audio/Melodia_de_Arrabal.mp3" fadein 1.0

    show gian_marco at right

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" or "bg room.jpg" para que se muestre aquí.

    scene buenos_aires

    # Presenta las líneas del diálogo.

    narrator "Las calles de Buenos Aires guardaban secretos tan antiguos como las piedras que las pavimentaban."

    narrator "Entre sus callejones, donde el eco de los pasos se perdía entre los muros de piedra vieja, nacía la historia de Gian Marco Rossi, un joven cuyo destino estaba escrito mucho antes de que él mismo lo supiera"

    narrator "Gian Marco creció en las calles porteñas, donde la lealtad es más valiosa que el dinero."
    
    narrator "Desde joven aprendió que cada elección tiene un peso, y que algunas deudas se pagan con sangre."
    
    narrator "Ahora, una noche brumosa, una figura emerge de las sombras, presentándole una oferta que podría cambiar su vida para siempre."

    scene bg_street_night

    hide gian_marco
    show figura_misteriosa at right

    f "Gian Marco Rossi. Te he estado observando. Tenes talento, pero lo desperdicias en trabajos menores."

    f "Te ofrezco un lugar en mi familia. Lealtad, poder, respeto... todo lo que siempre has deseado."

    f "Pero la lealtad se demuestra. Y tu primera prueba de lealtad está al otro lado de esa puerta."

    menu:
        "Aceptar la oferta y entrar por la puerta.":
            hide figura_misteriosa
            jump aceptar_oferta
        "Rechazar la oferta y seguir su propio camino.":
            hide figura_misteriosa
            jump rechazar_oferta
        "Preguntar más detalles antes de decidir.":
            hide figura_misteriosa
            jump preguntar_detalles

# Nueva rama: Preguntar detalles
label preguntar_detalles:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("respeto", 3)
    
    show gian_marco at right
    e "Antes de decidir, necesito saber más. ¿Qué tipo de trabajo sería? ¿Cuáles son las reglas?"
    
    hide gian_marco
    show figura_misteriosa at right
    f "Inteligente. No te precipitas. Eso me gusta."
    f "El trabajo es simple: entregas paquetes, cobras deudas, mantenes la boca cerrada."
    f "Las reglas son tres: lealtad, silencio, y nunca traicionar a la familia."
    
    menu:
        "¿Y qué pasa si me arrepiento después?":
            jump preguntar_arrepentimiento
        "¿Cuánto pagan por este tipo de trabajo?":
            jump preguntar_pago
        "¿Quién es el jefe? ¿Puedo conocerlo antes?":
            jump preguntar_jefe
        "Ahora entiendo. Acepto la oferta.":
            jump aceptar_oferta_detallada
        "Gracias por la información, pero prefiero mantenerme independiente.":
            jump rechazar_oferta_detallada

label preguntar_arrepentimiento:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("karma", 2)
    
    f "Una vez dentro, no hay vuelta atrás. La familia te protege..."
    f "Pero si cumplis bien tu trabajo, tendrás todo lo que necesites."
    
    menu:
        "Eso suena como una prisión dorada. No gracias.":
            jump rechazar_oferta_detallada
        "Entiendo los riesgos. Acepto.":
            jump aceptar_oferta_detallada
        "¿Y si solo quiero probar por un tiempo?":
            jump probar_temporalmente

label preguntar_pago:
    $ ajustar_estadistica("astucia", 2)
    $ ajustar_estadistica("dinero", 100)
    
    f "El dinero es lo de menos. Te pagamos bien, pero el verdadero valor está en la protección y el respeto."
    f "Además, tendrás acceso a información valiosa y conexiones que te abrirán muchas puertas."
    
    menu:
        "Eso suena bien. Acepto.":
            jump aceptar_oferta_detallada
        "¿Y si solo quiero el dinero? ¿Puedo trabajar por mi cuenta?":
            jump trabajo_independiente
        "Necesito pensarlo más. ¿Puedo contactarte después?":
            jump contactar_despues

label preguntar_jefe:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("lealtad", 2)
    
    f "Don Costello es el jefe. Un hombre de palabra y honor."
    f "Si queres conocerlo, podes venir conmigo ahora. Pero una vez que entras por esa puerta, no hay vuelta atrás."
    
    menu:
        "Don Costello... he oído hablar de él. Es un hombre respetado.":
            jump aceptar_oferta_detallada
        "¿Y si no me gusta lo que veo?":
            jump preguntar_escape
        "Perfecto. Quiero conocerlo.":
            jump conocer_costello

label preguntar_escape:
    $ ajustar_estadistica("astucia", 3)
    
    f "Si no te gusta, puedes irte. Pero recuerda: lo que veas aquí, se queda aquí."
    f "Y en esta ciudad, la información es poder. Poder que puede usarse en tu contra."
    
    menu:
        "Entiendo. Acepto el riesgo.":
            jump aceptar_oferta_detallada
        "Eso suena como una amenaza. No gracias.":
            jump rechazar_oferta_detallada

label probar_temporalmente:
    $ ajustar_estadistica("lealtad", -5)
    $ ajustar_estadistica("respeto", -3)
    
    f "No hay 'probar' en esta familia. O eres uno de nosotros, o no lo eres."
    f "La indecisión es una debilidad que no podemos permitir."
    
    menu:
        "Entiendo. Entonces acepto completamente.":
            jump aceptar_oferta_detallada
        "Si no hay flexibilidad, prefiero mantenerme independiente.":
            jump rechazar_oferta_detallada

label trabajo_independiente:
    $ ajustar_estadistica("lealtad", -10)
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("karma", 3)
    
    f "Trabajar por tu cuenta en este territorio... es peligroso."
    f "Pero si insistes, te daré un consejo: mantén la cabeza baja y no interfieras con nuestros asuntos."
    
    jump rechazar_oferta_detallada

label contactar_despues:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("respeto", 2)
    
    f "La oferta no estará disponible por mucho tiempo. Las oportunidades como esta no se repiten."
    f "Pero si necesitas pensarlo, puedes encontrarme en el bar 'El Rincón' en San Telmo."
    f "Ten en cuenta que mientras más esperes, más difícil será entrar."
    
    menu:
        "Entiendo. Iré al bar mañana.":
            jump ir_al_bar
        "No, mejor decido ahora. Acepto.":
            jump aceptar_oferta_detallada
        "Gracias, pero creo que no es para mí.":
            jump rechazar_oferta_detallada

label conocer_costello:
    $ ajustar_estadistica("lealtad", 3)
    $ ajustar_estadistica("respeto", 2)
    
    f "Perfecto. Don Costello aprecia a los hombres que quieren ver las cosas por sí mismos."
    f "Sígueme. Pero recuerda: una vez dentro, eres uno de nosotros."
    
    jump aceptar_oferta_detallada

label aceptar_oferta_detallada:
    $ ajustar_estadistica("lealtad", 8)
    $ ajustar_estadistica("respeto", 3)
    $ ajustar_estadistica("karma", -5)
    
    narrator "Gian Marco ha demostrado inteligencia al hacer preguntas antes de decidir. Su cautela será valorada por la familia."
    
    jump aceptar_oferta

label rechazar_oferta_detallada:
    $ ajustar_estadistica("respeto", 8)
    $ ajustar_estadistica("karma", 5)
    $ ajustar_estadistica("salud", -3)
    
    narrator "Gian Marco ha demostrado que no se deja intimidar fácilmente. Su independencia le ha ganado respeto, pero también enemigos."
    
    jump rechazar_oferta

label ir_al_bar:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("dinero", -50)
    
    narrator "Gian Marco decide tomarse su tiempo para pensar. Mañana visitará el bar 'El Rincón' para encontrar más información."
    narrator "Pero mientras tanto, la noche continúa y las calles de Buenos Aires guardan más secretos..."
    
    scene bg_street_night2
    
    narrator "En el camino a casa, Gian Marco reflexiona sobre la oferta. Las calles parecen diferentes ahora, llenas de posibilidades y peligros ocultos."
    
    menu:
        "Ir directamente a casa a descansar.":
            jump ir_a_casa
        "Dar una vuelta por el barrio para pensar.":
            jump dar_vuelta_barrio
        "Visitar a un amigo para pedir consejo.":
            jump visitar_amigo

label ir_a_casa:
    $ ajustar_estadistica("salud", 5)
    $ ajustar_estadistica("astucia", 2)
    
    narrator "Gian Marco decide ir a casa a descansar. Mañana será un día importante."
    narrator "En casa, su madre lo espera con preocupación. '¿Estás bien, hijo?'"
    
    show gian_marco at right
    e "Sí, mamá. Solo necesito pensar en algunas cosas."
    
    narrator "La noche pasa lentamente. Gian Marco no puede dormir, su mente llena de posibilidades y miedos."
    
    jump ir_al_bar_manana

label dar_vuelta_barrio:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("respeto", 2)
    $ ajustar_estadistica("salud", -2)
    
    narrator "Gian Marco decide dar una vuelta por el barrio. Las calles están más vivas de lo que recordaba."
    narrator "En una esquina, ve a un grupo de jóvenes jugando al fútbol. En otra, un anciano vendiendo empanadas."
    
    menu:
        "Acercarse a los jóvenes para distraerse.":
            jump jugar_futbol
        "Comprar una empanada y conversar con el anciano.":
            jump conversar_anciano
        "Seguir caminando y observar.":
            jump observar_barrio

label visitar_amigo:
    $ ajustar_estadistica("respeto", 3)
    $ ajustar_estadistica("astucia", 2)
    
    narrator "Gian Marco decide visitar a su amigo de la infancia, Carlos. Siempre ha sido bueno para dar consejos."
    
    scene bg_room
    
    narrator "Carlos vive en un departamento pequeño en el barrio. La música de tango suena suavemente desde su radio."
    
    define carlos = Character("Carlos")
    
    carlos "¡Gian Marco! ¿Qué te trae por aquí a esta hora?"
    
    show gian_marco at right
    e "Necesito consejo, Carlos. Algo importante."
    
    carlos "Siéntate. Te preparo un café."
    
    menu:
        "Contarle todo sobre la oferta de la mafia.":
            jump confesar_carlos
        "Ser vago sobre los detalles.":
            jump ser_vago_carlos
        "Pedirle consejo general sobre decisiones importantes.":
            jump consejo_general

label jugar_futbol:
    $ ajustar_estadistica("salud", 3)
    $ ajustar_estadistica("respeto", 2)
    
    narrator "Gian Marco se une al partido de fútbol. Por un momento, olvida sus preocupaciones."
    narrator "Los jóvenes lo reciben bien. '¡Vení, pibe! Te necesitamos como delantero.'"
    
    narrator "Después de una hora de juego, se siente más relajado y con las ideas más claras."
    
    jump ir_al_bar_manana

label conversar_anciano:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("karma", 2)
    
    narrator "Gian Marco se acerca al anciano vendedor de empanadas."
    
    define anciano = Character("Anciano")
    
    anciano "¿Una empanada, joven? Son caseras, como las hacía mi madre."
    
    show gian_marco at right
    e "Sí, por favor. ¿Cuánto cuestan?"
    
    anciano "Para un joven que se toma el tiempo de conversar, solo 5 pesos."
    
    narrator "Mientras come, el anciano le cuenta historias del barrio de hace 50 años."
    narrator "Historias de familias, lealtades y traiciones que suenan extrañamente familiares."
    
    anciano "En esta ciudad, joven, las apariencias engañan. Y la lealtad es más valiosa que el oro."
    
    jump ir_al_bar_manana

label observar_barrio:
    $ ajustar_estadistica("astucia", 4)
    
    narrator "Gian Marco decide solo observar. Ve cómo la vida del barrio continúa, indiferente a sus dilemas."
    narrator "Observa patrones: quién habla con quién, qué negocios prosperan, qué calles se evitan."
    narrator "La información que recopila le será útil para tomar su decisión final."
    
    jump ir_al_bar_manana

label confesar_carlos:
    $ ajustar_estadistica("lealtad", -5)
    $ ajustar_estadistica("respeto", 3)
    
    carlos "¿La mafia? Gian Marco, ¿estás loco?"
    carlos "Esos tipos no perdonan. Una vez dentro, no hay vuelta atrás."
    
    menu:
        "¿Crees que debería rechazarla?":
            jump carlos_recomienda_rechazar
        "Pero ¿y si es mi única oportunidad?":
            jump carlos_entendiendo
        "Tienes razón, es muy peligroso.":
            jump carlos_confirmando

label ser_vago_carlos:
    $ ajustar_estadistica("astucia", 3)
    
    carlos "Algo te preocupa, ¿verdad? Puedo verlo en tu cara."
    carlos "Solo recuerda: las decisiones importantes requieren tiempo y reflexión."
    
    jump ir_al_bar_manana

label consejo_general:
    $ ajustar_estadistica("astucia", 4)
    
    carlos "Las decisiones importantes... bueno, siempre pienso en tres cosas:"
    carlos "¿Qué gano? ¿Qué pierdo? ¿Puedo vivir con las consecuencias?"
    
    jump ir_al_bar_manana

label carlos_recomienda_rechazar:
    $ ajustar_estadistica("karma", 3)
    
    carlos "Sí, definitivamente. No vale la pena arriesgar tu vida por dinero."
    carlos "Además, tu madre te necesita. ¿Qué pasaría si algo te ocurre?"
    
    jump ir_al_bar_manana

label carlos_entendiendo:
    $ ajustar_estadistica("lealtad", 2)
    
    carlos "Entiendo que estés desesperado. Pero hay otras formas de ganar dinero."
    carlos "¿Has pensado en estudiar? O en buscar trabajo en otro lado?"
    
    jump ir_al_bar_manana

label carlos_confirmando:
    $ ajustar_estadistica("karma", 2)
    
    carlos "Me alegra que lo veas así. Eres más inteligente de lo que pensaba."
    carlos "Mañana será un día mejor. Lo prometo."
    
    jump ir_al_bar_manana

label ir_al_bar_manana:
    narrator "La mañana llega con nuevas posibilidades. Gian Marco se dirige al bar 'El Rincón' en San Telmo."
    narrator "El bar está en una calle lateral, discreto pero no oculto. Un lugar donde los negocios se hacen en voz baja."
    
    scene bg_street_night2
    
    narrator "Al entrar, el olor a café y tabaco lo envuelve. El lugar está medio vacío, solo algunos clientes regulares."
    
    show cantinero at right
    
    db "¿Qué te trae por aquí, joven? ¿Un café?"
    
    show gian_marco at left
    e "Sí, por favor. Y... busco información sobre una oportunidad de trabajo."
    
    db "¿Oportunidad de trabajo? En este barrio, las oportunidades vienen con precio."
    
    menu:
        "¿Conoces a alguien llamado Don Costello?":
            jump preguntar_costello_bar
        "¿Hay trabajos disponibles aquí en el bar?":
            jump preguntar_trabajo_bar
        "Solo quiero el café por ahora.":
            jump solo_cafe

label preguntar_costello_bar:
    $ ajustar_estadistica("lealtad", 3)
    $ ajustar_estadistica("respeto", 2)
    
    db "Don Costello... ese nombre no se menciona en voz alta aquí."
    db "Pero si estás buscando trabajo, puedo presentarte a alguien que sí contrata."
    
    menu:
        "¿Quién es?":
            jump conocer_contratador
        "Prefiero esperar a Don Costello.":
            jump esperar_costello
        "Gracias, pero creo que me equivoqué de lugar.":
            jump salir_bar

label preguntar_trabajo_bar:
    $ ajustar_estadistica("respeto", 2)
    
    db "Aquí siempre necesitamos ayuda. Limpieza, cocina, atención al público."
    db "¿Te interesa algo así?"
    
    menu:
        "Sí, podría funcionar.":
            jump aceptar_trabajo_bar
        "No, busco algo más... emocionante.":
            jump rechazar_trabajo_bar
        "Déjame pensarlo.":
            jump pensar_trabajo_bar

label solo_cafe:
    $ ajustar_estadistica("astucia", 2)
    
    narrator "Gian Marco decide ser discreto y solo tomar su café."
    narrator "Mientras bebe, observa a los otros clientes, buscando pistas sobre la familia Costello."
    
    jump esperar_costello

label conocer_contratador:
    $ ajustar_estadistica("respeto", 3)
    
    db "El Flaco Ariel. Un hombre de negocios... variados."
    db "Si quieres, puedo llamarlo. Está en el barrio."
    
    menu:
        "Sí, me gustaría conocerlo.":
            jump conocer_flaco_ariel
        "No, creo que mejor espero.":
            jump esperar_costello

label esperar_costello:
    narrator "Gian Marco decide esperar. Quizás Don Costello aparezca, o quizás la figura misteriosa regrese."
    narrator "El tiempo pasa lentamente. El café se enfría."
    
    menu:
        "Esperar un poco más.":
            jump esperar_mas
        "Irse y volver más tarde.":
            jump volver_mas_tarde
        "Buscar en otro lugar.":
            jump buscar_otro_lugar

label rechazar_trabajo_bar:
    $ ajustar_estadistica("respeto", -5)
    
    narrator "Gian Marco rechaza el trabajo del cantinero."
    narrator "No está interesado en trabajos tan simples."
    
    jump esperar_costello

label pensar_trabajo_bar:
    $ ajustar_estadistica("astucia", 3)
    
    narrator "Gian Marco se toma su tiempo para pensar."
    narrator "Es importante considerar todas las opciones."
    
    menu:
        "Acepto el trabajo.":
            jump aceptar_trabajo_bar
        "Lo rechazo.":
            jump rechazar_trabajo_bar
        "Necesito más información.":
            jump preguntar_trabajo_bar

label conocer_flaco_ariel:
    $ ajustar_estadistica("influencia", 5)
    $ ajustar_estadistica("respeto", 3)
    
    narrator "El cantinero hace una llamada."
    narrator "Unos minutos después, entra un hombre delgado y nervioso."
    
    show flaco_ariel at center
    
    fa "¿Vos sos el pibe que pregunta por trabajo?"
    fa "Tengo algunos trabajitos... pero no son para cualquiera."
    
    narrator "El Flaco Ariel mira a Gian Marco de arriba abajo, evaluándolo."
    
    fa "Si estás interesado, podemos hablar afuera."
    
    menu:
        "Acepto hablar con él.":
            jump rechazar_oferta  # Va a la rama solitaria
        "Prefiero esperar a Don Costello.":
            jump esperar_costello
        "No me interesa.":
            jump salir_bar

label esperar_mas:
    $ ajustar_estadistica("astucia", 2)
    
    narrator "Gian Marco espera pacientemente."
    narrator "El bar se llena lentamente de clientes habituales."
    narrator "Pero Don Costello no aparece."
    
    menu:
        "Seguir esperando":
            jump volver_mas_tarde
        "Irse ya":
            jump salir_bar

label volver_mas_tarde:
    narrator "Gian Marco decide que es mejor volver más tarde."
    narrator "Quizás Don Costello aparezca en otro momento."
    
    jump ir_a_casa

label buscar_otro_lugar:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Gian Marco decide buscar en otros lugares."
    narrator "Buenos Aires es grande, debe haber más oportunidades."
    
    jump dar_vuelta_barrio

label salir_bar:
    narrator "Gian Marco sale del bar sin conseguir nada."
    narrator "Las calles lo esperan."
    
    jump dar_vuelta_barrio

label aceptar_trabajo_bar:
    $ ajustar_estadistica("dinero", 200)
    $ ajustar_estadistica("respeto", 5)
    
    db "Perfecto. Empiezas mañana a las 8. Te pago 200 pesos por día."
    db "Es un trabajo honesto, sin complicaciones."
    
    narrator "Gian Marco ha encontrado un trabajo honesto. Quizás no sea lo que buscaba originalmente, pero es un comienzo."
    
    return

# Sistema de Misiones Secundarias
label misiones_secundarias:
    narrator "Gian Marco puede realizar misiones secundarias para ganar dinero y reputación."
    narrator "Estas misiones están disponibles en diferentes momentos del juego."
    
    menu:
        "Misión: Entregar un paquete urgente":
            jump mision_paquete_urgente
        "Misión: Resolver un conflicto entre comerciantes":
            jump mision_conflicto_comerciantes
        "Misión: Recuperar una deuda perdida":
            jump mision_deuda_perdida
        "Misión: Proteger un evento del barrio":
            jump mision_proteccion_evento
        "Misión: Infiltrarse en una reunión rival":
            jump mision_infiltracion
        "Volver al juego principal":
            return

label mision_paquete_urgente:
    $ ajustar_estadistica("dinero", 150)
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("astucia", 3)
    
    narrator "MISIÓN: Entregar un paquete urgente"
    narrator "Un comerciante necesita que entregues un paquete importante antes del amanecer."
    narrator "El pago es bueno, pero el tiempo es limitado."
    
    menu:
        "Aceptar la misión":
            jump ejecutar_mision_paquete
        "Rechazar la misión":
            jump rechazar_mision

label ejecutar_mision_paquete:
    $ ajustar_estadistica("salud", -5)
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(150)
    
    narrator "Gian Marco acepta la misión y se apura a entregar el paquete."
    narrator "Corre por las calles de Buenos Aires, evitando patrullas de policía."
    narrator "Finalmente llega a tiempo y recibe su pago: 150 pesos."
    
    narrator "MISIÓN COMPLETADA: +150 dinero, +5 respeto, +3 astucia"
    
    # Verificar muerte por salud
    $ verificar_salud_lealtad()
    
    jump verificar_victoria_mision

label mision_conflicto_comerciantes:
    $ ajustar_estadistica("dinero", 200)
    $ ajustar_estadistica("respeto", 10)
    $ ajustar_estadistica("influencia", 5)
    
    narrator "MISIÓN: Resolver un conflicto entre comerciantes"
    narrator "Dos comerciantes del barrio están en guerra por un territorio."
    narrator "Necesitan que alguien medie en el conflicto."
    
    menu:
        "Mediar pacíficamente":
            jump mediacion_pacifica
        "Imponer una solución":
            jump imposicion_solucion

label mediacion_pacifica:
    $ ajustar_estadistica("karma", 5)
    $ ajustar_estadistica("astucia", 5)
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(200)
    $ registrar_aliado()
    
    narrator "Gian Marco decide mediar pacíficamente entre los comerciantes."
    narrator "Usa su astucia para encontrar una solución que beneficie a ambos."
    narrator "Los comerciantes están agradecidos y le pagan 200 pesos."
    
    narrator "MISIÓN COMPLETADA: +200 dinero, +10 respeto, +5 influencia, +5 karma, +5 astucia"
    
    jump verificar_victoria_mision

label imposicion_solucion:
    $ ajustar_estadistica("respeto", 15)
    $ ajustar_estadistica("karma", -5)
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(200)
    $ registrar_enemigo()
    
    narrator "Gian Marco impone una solución por la fuerza."
    narrator "Los comerciantes no tienen más remedio que aceptar."
    narrator "Recibe 200 pesos y mucho respeto, pero su karma disminuye."
    
    narrator "MISIÓN COMPLETADA: +200 dinero, +15 respeto, +5 influencia, -5 karma"
    
    jump verificar_victoria_mision

label mision_deuda_perdida:
    $ ajustar_estadistica("dinero", 300)
    $ ajustar_estadistica("respeto", 8)
    $ ajustar_estadistica("salud", -10)
    
    narrator "MISIÓN: Recuperar una deuda perdida"
    narrator "Un prestamista necesita que recuperes una deuda de 500 pesos."
    narrator "Te dará 300 pesos por el trabajo, pero el deudor es peligroso."
    
    menu:
        "Aceptar la misión":
            jump ejecutar_mision_deuda
        "Rechazar la misión":
            jump rechazar_mision

label ejecutar_mision_deuda:
    $ ajustar_estadistica("astucia", 5)
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(300)
    
    narrator "Gian Marco acepta la misión y busca al deudor."
    narrator "Después de una persecución peligrosa, logra recuperar el dinero."
    narrator "Recibe su pago de 300 pesos, pero sufre algunas heridas."
    
    narrator "MISIÓN COMPLETADA: +300 dinero, +8 respeto, +5 astucia, -10 salud"
    
    # Verificar muerte por salud
    $ verificar_salud_lealtad()
    
    jump verificar_victoria_mision

label mision_proteccion_evento:
    $ ajustar_estadistica("dinero", 400)
    $ ajustar_estadistica("respeto", 12)
    $ ajustar_estadistica("influencia", 8)
    
    narrator "MISIÓN: Proteger un evento del barrio"
    narrator "Un festival del barrio necesita protección contra vándalos."
    narrator "El pago es excelente: 400 pesos por una noche de trabajo."
    
    menu:
        "Aceptar la misión":
            jump ejecutar_mision_proteccion
        "Rechazar la misión":
            jump rechazar_mision

label ejecutar_mision_proteccion:
    $ ajustar_estadistica("salud", -5)
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(400)
    $ registrar_aliado()
    
    narrator "Gian Marco acepta la misión y protege el festival."
    narrator "Logra evitar varios incidentes y mantiene la paz."
    narrator "Los organizadores están muy agradecidos y le pagan 400 pesos."
    
    narrator "MISIÓN COMPLETADA: +400 dinero, +12 respeto, +8 influencia, -5 salud"
    
    # Verificar muerte por salud
    $ verificar_salud_lealtad()
    
    jump verificar_victoria_mision

label mision_infiltracion:
    $ ajustar_estadistica("dinero", 500)
    $ ajustar_estadistica("astucia", 10)
    $ ajustar_estadistica("influencia", 15)
    $ ajustar_estadistica("salud", -15)
    
    narrator "MISIÓN: Infiltrarse en una reunión rival"
    narrator "Necesitamos información sobre los planes de una familia rival."
    narrator "Es muy peligroso, pero el pago es excelente: 500 pesos."
    
    menu:
        "Aceptar la misión":
            jump ejecutar_mision_infiltracion
        "Rechazar la misión":
            jump rechazar_mision

label ejecutar_mision_infiltracion:
    $ registrar_dia_mafia()
    $ registrar_mision_completada()
    $ registrar_dinero_obtenido(500)
    
    narrator "Gian Marco acepta la misión más peligrosa."
    narrator "Se infiltra en la reunión rival disfrazado de camarero."
    narrator "Obtiene información valiosa, pero sufre heridas al escapar."
    narrator "Recibe su pago de 500 pesos y mucha información útil."
    
    narrator "MISIÓN COMPLETADA: +500 dinero, +10 astucia, +15 influencia, -15 salud"
    
    # Verificar muerte por salud
    $ verificar_salud_lealtad()
    
    jump verificar_victoria_mision

label rechazar_mision:
    $ ajustar_estadistica("respeto", -2)
    
    narrator "Gian Marco rechaza la misión."
    narrator "Pierde algo de respeto por no estar disponible cuando lo necesitan."
    
    jump misiones_secundarias

label verificar_victoria_mision:
    $ verificar_victoria()
    
    narrator "Misión completada exitosamente."
    narrator "Gian Marco ha ganado dinero y reputación."
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Tomar otra misión":
            jump misiones_secundarias
        "Volver al juego principal":
            return

# Sistema de Comercio y Negocios
label sistema_comercio:
    narrator "Gian Marco puede invertir su dinero en diferentes negocios para generar ingresos pasivos."
    narrator "Cada negocio tiene diferentes niveles de riesgo y retorno."
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Invertir en un bar del barrio (Bajo riesgo, bajo retorno)":
            jump invertir_bar
        "Comprar un camión para transporte (Medio riesgo, medio retorno)":
            jump comprar_camion
        "Establecer un casino clandestino (Alto riesgo, alto retorno)":
            jump casino_clandestino
        "Comprar propiedades para alquiler (Bajo riesgo, retorno estable)":
            jump comprar_propiedades
        "Volver al juego principal":
            return

label invertir_bar:
    if dinero >= 1000:
        $ ajustar_estadistica("dinero", -1000)
        $ ajustar_estadistica("influencia", 10)
        
        narrator "Gian Marco invierte 1000 pesos en un bar del barrio."
        narrator "El bar genera 100 pesos por semana de ingresos pasivos."
        narrator "Es una inversión segura que le da influencia en el barrio."
        
        jump verificar_victoria_comercio
    else:
        narrator "No tienes suficiente dinero para esta inversión."
        narrator "Necesitas al menos 1000 pesos."
        
        jump sistema_comercio

label comprar_camion:
    if dinero >= 2000:
        $ ajustar_estadistica("dinero", -2000)
        $ ajustar_estadistica("influencia", 15)
        
        narrator "Gian Marco compra un camión por 2000 pesos."
        narrator "El camión genera 200 pesos por semana transportando mercancías."
        narrator "Es una inversión sólida que expande su negocio de transporte."
        
        jump verificar_victoria_comercio
    else:
        narrator "No tienes suficiente dinero para esta inversión."
        narrator "Necesitas al menos 2000 pesos."
        
        jump sistema_comercio

label casino_clandestino:
    if dinero >= 5000:
        $ ajustar_estadistica("dinero", -5000)
        $ ajustar_estadistica("influencia", 25)
        $ ajustar_estadistica("karma", -10)
        
        narrator "Gian Marco establece un casino clandestino por 5000 pesos."
        narrator "El casino genera 500 pesos por semana, pero es muy arriesgado."
        narrator "La policía podría cerrarlo en cualquier momento."
        
        jump verificar_victoria_comercio
    else:
        narrator "No tienes suficiente dinero para esta inversión."
        narrator "Necesitas al menos 5000 pesos."
        
        jump sistema_comercio

label comprar_propiedades:
    if dinero >= 3000:
        $ ajustar_estadistica("dinero", -3000)
        $ ajustar_estadistica("influencia", 20)
        
        narrator "Gian Marco compra propiedades por 3000 pesos."
        narrator "Las propiedades generan 300 pesos por semana en alquileres."
        narrator "Es la inversión más segura y estable."
        
        jump verificar_victoria_comercio
    else:
        narrator "No tienes suficiente dinero para esta inversión."
        narrator "Necesitas al menos 3000 pesos."
        
        jump sistema_comercio

label verificar_victoria_comercio:
    $ verificar_victoria()
    
    narrator "Inversión realizada exitosamente."
    narrator "Gian Marco ahora tiene una fuente de ingresos pasivos."
    
    # Registrar progreso
    $ registrar_dia_mafia()
    $ registrar_territorio()
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Hacer otra inversión":
            jump sistema_comercio
        "Volver al juego principal":
            return



# Menú Principal del Juego
label menu_principal:
    narrator "=== MENÚ PRINCIPAL ==="
    narrator "¿Qué quieres hacer, Gian Marco?"
    
    $ mostrar_estado_actual()
    
    menu:
        "Continuar con la historia principal":
            jump continuar_historia
        "Realizar misiones secundarias":
            jump misiones_secundarias
        "Invertir en negocios":
            jump sistema_comercio
        "Ver estadísticas detalladas":
            jump estadisticas_detalladas
        "Descansar y recuperar salud":
            jump descansar_recuperar
        "Salir del juego":
            return

label continuar_historia:
    narrator "Continuando con la historia principal..."
    
    # Aquí puedes añadir un menú para elegir qué rama continuar
    menu:
        "Continuar rama de lealtad":
            jump oportunidades_crecimiento
        "Continuar rama solitaria":
            jump crecimiento_independiente
        "Volver al menú principal":
            jump menu_principal

label estadisticas_detalladas:
    narrator "=== ESTADÍSTICAS DETALLADAS ==="
    narrator "Lealtad: [lealtad] ([obtener_rango_estadistica(lealtad)])"
    narrator "Respeto: [respeto] ([obtener_rango_estadistica(respeto)])"
    narrator "Karma: [karma] ([obtener_rango_estadistica(karma)])"
    narrator "Salud: [salud] ([obtener_rango_estadistica(salud)])"
    narrator "Astucia: [astucia] ([obtener_rango_estadistica(astucia)])"
    narrator "Influencia: [influencia] ([obtener_rango_estadistica(influencia)])"
    narrator "Dinero: $[dinero]"
    narrator ""
    narrator "Reputación Total: [calcular_reputacion_total()]"
    narrator "Escala Actual: [obtener_escala_reputacion()]"
    
    $ requisitos = obtener_requisitos_siguiente_nivel()
    narrator ""
    narrator "Próximo Nivel: [requisitos['descripcion']]"
    narrator "Requisitos: Reputación [requisitos['reputacion']], Dinero $[requisitos['dinero']]"
    narrator "================================"
    
    jump menu_principal

label descansar_recuperar:
    if dinero >= 100:
        $ ajustar_estadistica("dinero", -100)
        $ ajustar_estadistica("salud", 25)
        
        narrator "Gian Marco paga 100 pesos por una noche en un hotel decente."
        narrator "Descansa bien y recupera 25 puntos de salud."
        narrator "El descanso es importante para mantener la eficiencia en el trabajo."
    else:
        $ ajustar_estadistica("salud", 10)
        
        narrator "Gian Marco duerme en un banco del parque."
        narrator "No es muy cómodo, pero recupera 10 puntos de salud."
        narrator "Necesita más dinero para un descanso decente."
    
    jump menu_principal

# Etiqueta de Victoria Final
label victoria_final:
    $ renpy.sound.stop()
    
    scene buenos_aires
    
    narrator "🎉 ¡FELICITACIONES! 🎉"
    narrator ""
    narrator "Gian Marco Rossi ha alcanzado la cima del poder."
    narrator "Ahora es el CAPI DI TUTTI CAPI de Buenos Aires."
    narrator ""
    narrator "Desde las humildes calles del barrio hasta la cumbre del crimen organizado..."
    narrator "Su ascenso ha sido extraordinario."
    
    show gian_marco_smile at center
    
    narrator "La ciudad que una vez lo desafió ahora yace a sus pies."
    narrator "Controla territorios, familias, y negocios por toda Buenos Aires."
    narrator ""
    narrator "Pero el poder absoluto viene con responsabilidades absolutas."
    narrator "Cada decisión que tome afectará a miles de personas."
    narrator ""
    narrator "¿Será un líder justo o un tirano despiadado?"
    narrator "Esa historia... será para otro día."
    
    jump puntuacion_final