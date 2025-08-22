init python:
    def check_health():
        if store.salud <= 0:
            renpy.jump("limbo")

    def check_stats():
        """Verifica y ajusta las estadísticas para mantener coherencia"""
        global lealtad, respeto, karma, salud, astucia, influencia, dinero
        
        # Asegurar que las estadísticas estén en rangos válidos
        lealtad = max(-100, min(100, lealtad))
        respeto = max(-100, min(100, respeto))
        karma = max(-100, min(100, karma))
        salud = max(0, min(100, salud))
        astucia = max(0, min(100, astucia))
        influencia = max(-50, min(50, influencia))
        dinero = max(0, min(10000, dinero))
    
    def calculate_reputation():
        """Calcula la reputación general basada en las estadísticas"""
        global lealtad, respeto, karma, salud, astucia, influencia
        
        # Reputación basada en respeto e influencia
        reputation = (respeto + influencia * 2) / 2
        
        # Modificadores basados en otras estadísticas
        if astucia > 50:
            reputation += 10
        if lealtad > 0:
            reputation += 5
        if karma < -50:
            reputation -= 10
        
        return max(-100, min(100, reputation))
    
    def get_status_effects():
        """Retorna efectos de estado basados en las estadísticas"""
        effects = []
        
        if salud < 20:
            effects.append("Herido crítico")
        elif salud < 50:
            effects.append("Herido")
        
        if lealtad < -50:
            effects.append("Traidor")
        elif lealtad > 50:
            effects.append("Leal")
        
        if respeto < -50:
            effects.append("Despreciado")
        elif respeto > 50:
            effects.append("Respetado")
        
        if karma < -50:
            effects.append("Malvado")
        elif karma > 50:
            effects.append("Bueno")
        
        if astucia > 80:
            effects.append("Genio")
        elif astucia < 20:
            effects.append("Ingenuo")
        
        if influencia < -30:
            effects.append("Marginado")
        elif influencia > 30:
            effects.append("Influyente")
        
        return effects
    
    def can_afford_action(action_cost):
        """Verifica si el jugador puede permitirse una acción"""
        if action_cost <= dinero:
            return True
        return False
    
    def apply_consequences(choice_type):
        """Aplica consecuencias automáticas basadas en el tipo de elección"""
        if choice_type == "violent":
            ajustar_estadistica("karma", -5)
            ajustar_estadistica("salud", -5)
            ajustar_estadistica("respeto", 3)
        elif choice_type == "stealth":
            ajustar_estadistica("astucia", 3)
            ajustar_estadistica("karma", 2)
        elif choice_type == "loyal":
            ajustar_estadistica("lealtad", 5)
            ajustar_estadistica("respeto", 2)
        elif choice_type == "betrayal":
            ajustar_estadistica("lealtad", -10)
            ajustar_estadistica("karma", -5)
            ajustar_estadistica("respeto", -5)
        elif choice_type == "honest":
            ajustar_estadistica("karma", 3)
            ajustar_estadistica("respeto", 2)
        elif choice_type == "deceptive":
            ajustar_estadistica("astucia", 2)
            ajustar_estadistica("karma", -2)
    
    def check_relationship_status():
        """Verifica el estado de las relaciones con diferentes facciones"""
        relationships = {}
        
        # Relación con la familia Costello
        if lealtad > 30:
            relationships["costello"] = "Aliado"
        elif lealtad > 0:
            relationships["costello"] = "Amistoso"
        elif lealtad > -30:
            relationships["costello"] = "Neutral"
        else:
            relationships["costello"] = "Enemigo"
        
        # Relación con los Moretti
        if respeto < -30:
            relationships["moretti"] = "Enemigo"
        elif respeto < 0:
            relationships["moretti"] = "Desconfiado"
        else:
            relationships["moretti"] = "Neutral"
        
        # Relación con El Flaco Ariel
        if lealtad > 10 and respeto > 10:
            relationships["ariel"] = "Aliado"
        elif respeto > 0:
            relationships["ariel"] = "Amistoso"
        else:
            relationships["ariel"] = "Neutral"
        
        return relationships

define parca = Character("La Parca", color="#c8c8c8")

label limbo:
    scene black

    show parca at center

    parca "Así que acá terminaste, pibe. Con más agujeros que un colador de pasta."
    parca "Pero tenés algo... una chispa. Todavía no es tu hora, si sabés negociar."
    parca "La Parca siempre cobra su peaje. Para volver a abrir los ojos, tenés que dejar algo en la mesa. ¿Qué será?"

    menu:
        "Mi Respeto. No lo necesito. (-20 Respeto, Salud al 50%)":
            $ ajustar_estadistica("respeto", -20)
            $ ajustar_estadistica("salud", 50)
            parca "Valiente... o estúpido. El respeto es un escudo que acabás de tirar. Andá, volvé a tu infierno."
            hide parca
            jump despertar_en_hospital

        "Mi Lealtad. Ya no me sirve. (-20 Lealtad, Salud al 50%)":
            $ ajustar_estadistica("lealtad", -20)
            $ ajustar_estadistica("salud", 50)
            parca "Caminar solo es caminar derecho a mi puerta. Pero como quieras. Andá, volvé a tu infierno."
            hide parca
            jump despertar_en_callejon
        
        "Mi Dinero. Puedo ganarlo de nuevo. (-5000 Dinero, Salud al 75%)":
            $ ajustar_estadistica("dinero", -5000)
            $ ajustar_estadistica("salud", 75)
            parca "El dinero... siempre se puede recuperar. Pero la vida, esa es otra cosa. Andá, volvé a tu infierno."
            hide parca
            jump despertar_en_callejon
        
        "Mi Astucia. No la necesito para sobrevivir. (-20 Astucia, Salud al 60%)":
            $ ajustar_estadistica("astucia", -20)
            $ ajustar_estadistica("salud", 60)
            parca "La astucia... es lo que te mantiene vivo en las calles. Pero si querés ser un bruto, allá vos. Andá, volvé a tu infierno."
            hide parca
            jump despertar_en_callejon

label despertar_en_hospital:
    scene black
    narrator "Despiertas en una cama de hospital. El olor a desinfectante te invade. Alguien pagó la cuenta, pero nadie dejó una tarjeta. Estás vivo, pero más vulnerable que nunca."
    
    $ check_stats()
    $ check_relationship_status()
    
    narrator "Tu reputación ha sufrido. Sin respeto, las calles son más peligrosas."
    narrator "Pero aún tienes opciones. Puedes reconstruir tu reputación o cambiar de estrategia."
    
    menu:
        "Intentar reconstruir mi reputación.":
            jump reconstruir_reputacion
        "Cambiar de estrategia y empezar de nuevo.":
            jump cambiar_estrategia
        "Buscar protección de alguien poderoso.":
            jump buscar_proteccion

label despertar_en_callejon:
    scene black
    narrator "Abres los ojos en un callejón húmedo. Un médico clandestino te cosió las heridas a cambio de tu reloj. Estás vivo, pero completamente solo."
    
    $ check_stats()
    $ check_relationship_status()
    
    narrator "Sin lealtad, no tienes aliados. Las calles son más peligrosas cuando estás solo."
    narrator "Pero la libertad también tiene sus ventajas. Puedes actuar sin restricciones."
    
    menu:
        "Aceptar mi soledad y actuar solo.":
            jump actuar_solo
        "Intentar encontrar nuevos aliados.":
            jump nuevos_aliados
        "Cambiar de ciudad y empezar de nuevo.":
            jump cambiar_ciudad

label reconstruir_reputacion:
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("karma", 2)
    
    narrator "Decides que es hora de reconstruir tu reputación."
    narrator "Empiezas con pequeños actos de bondad: ayudar a ancianos, dar dinero a mendigos, evitar conflictos."
    
    narrator "Es un proceso lento, pero gradualmente la gente comienza a ver que has cambiado."
    narrator "Tu reputación se recupera, aunque nunca será la misma que antes."
    
    return

label cambiar_estrategia:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Decides cambiar completamente de estrategia."
    narrator "En lugar de depender de la reputación, te enfocas en la astucia y la planificación."
    narrator "Aprendes a moverte en las sombras, sin llamar la atención."
    
    narrator "Es una estrategia diferente, pero puede ser igual de efectiva."
    
    return

label buscar_proteccion:
    $ ajustar_estadistica("lealtad", 5)
    
    narrator "Decides buscar protección de alguien poderoso."
    narrator "Quizás Don Costello esté dispuesto a darte una segunda oportunidad."
    narrator "O tal vez El Flaco Ariel pueda ayudarte."
    
    narrator "La protección tiene un precio, pero al menos estarás vivo."
    
    return

label actuar_solo:
    $ ajustar_estadistica("respeto", 3)
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Decides aceptar tu soledad y actuar solo."
    narrator "Es más peligroso, pero también más libre."
    narrator "Aprendes a confiar solo en ti mismo y en tu instinto."
    
    narrator "Las calles te enseñan lecciones duras, pero te hacen más fuerte."
    
    return

label nuevos_aliados:
    $ ajustar_estadistica("lealtad", 3)
    
    narrator "Decides buscar nuevos aliados."
    narrator "Quizás haya otras personas en las calles que también estén solas."
    narrator "Juntos podrían ser más fuertes que por separado."
    
    narrator "Es arriesgado confiar en extraños, pero la necesidad obliga."
    
    return

label cambiar_ciudad:
    $ ajustar_estadistica("influencia", -20)
    $ ajustar_estadistica("dinero", -2000)
    
    narrator "Decides que es hora de cambiar de ciudad."
    narrator "Buenos Aires ya no es segura para ti."
    narrator "Tomas un autobús hacia Rosario, donde puedes empezar de nuevo."
    
    narrator "Es un nuevo comienzo, pero también significa perder todo lo que habías construido."
    
    return

# Nuevas mecánicas para el sistema de combate
label combat_check():
    """Sistema de combate mejorado"""
    $ check_stats()
    
    # Calcular la efectividad del combate basada en las estadísticas
    $ combat_power = (salud * 0.3) + (respeto * 0.2) + (astucia * 0.3) + (influencia * 0.2)
    
    if combat_power > 80:
        narrator "Te sientes poderoso y confiado. Las estadísticas están de tu lado."
        return "victory"
    elif combat_power > 60:
        narrator "Te sientes competente. Tienes una buena oportunidad de éxito."
        return "advantage"
    elif combat_power > 40:
        narrator "Te sientes inseguro. El combate será difícil."
        return "disadvantage"
    else:
        narrator "Te sientes débil y vulnerable. El combate será muy difícil."
        return "defeat"

# Sistema de consecuencias dinámicas
label dynamic_consequences():
    """Aplica consecuencias basadas en el estado actual del jugador"""
    $ check_stats()
    $ status_effects = get_status_effects()
    
    if "Herido crítico" in status_effects:
        narrator "Tus heridas críticas te impiden actuar eficazmente."
        $ ajustar_estadistica("salud", -5)
    
    if "Traidor" in status_effects:
        narrator "Tu reputación de traidor te precede. La gente desconfía de ti."
        $ ajustar_estadistica("respeto", -2)
    
    if "Genio" in status_effects:
        narrator "Tu inteligencia te da ventajas en situaciones complejas."
        $ ajustar_estadistica("astucia", 2)
    
    if "Influyente" in status_effects:
        narrator "Tu influencia te abre puertas que otros no pueden abrir."
        $ ajustar_estadistica("influencia", 1)

# Sistema de eventos aleatorios
label random_event():
    """Genera eventos aleatorios basados en las estadísticas del jugador"""
    $ event_roll = renpy.random.randint(1, 100)
    
    if event_roll <= 20:
        jump lucky_encounter
    elif event_roll <= 40:
        jump unfortunate_event
    elif event_roll <= 60:
        jump neutral_event
    elif event_roll <= 80:
        jump opportunity_event
    else:
        jump danger_event

label lucky_encounter:
    $ ajustar_estadistica("dinero", 100)
    $ ajustar_estadistica("karma", 2)
    
    narrator "Tienes suerte. Encuentras un billete de 100 pesos en la calle."
    narrator "También ayudas a una anciana a cruzar la calle, lo que mejora tu karma."
    
    return

label unfortunate_event:
    $ ajustar_estadistica("dinero", -50)
    $ ajustar_estadistica("salud", -2)
    
    narrator "La mala suerte te golpea. Pierdes 50 pesos y te resbalas en la calle."
    narrator "Te haces un pequeño rasguño, pero nada serio."
    
    return

label neutral_event:
    narrator "Un día normal en las calles de Buenos Aires."
    narrator "Nada especial sucede, pero tampoco nada malo."
    
    return

label opportunity_event:
    $ ajustar_estadistica("respeto", 3)
    $ ajustar_estadistica("influencia", 2)
    
    narrator "Una oportunidad se presenta. Ayudas a resolver un conflicto menor en el barrio."
    narrator "La gente te agradece y tu reputación mejora ligeramente."
    
    return

label danger_event:
    $ ajustar_estadistica("salud", -5)
    $ ajustar_estadistica("respeto", -2)
    
    narrator "El peligro acecha. Un grupo de matones te acosa en la calle."
    narrator "Logras escapar, pero no sin algunas heridas menores."
    
    return

# Sistema de Muerte y Estadísticas del Juego

# Variables para estadísticas del juego
default dias_en_mafia = 0
default dinero_total_obtenido = 0
default asesinatos = 0
default dias_en_prision = 0
default misiones_completadas = 0
default aliados_ganados = 0
default enemigos_creados = 0
default territorio_controlado = 0

init python:
    def registrar_muerte():
        """Registra la muerte del jugador y muestra La Parca"""
        global salud
        salud = 0
        renpy.jump("la_parca")
    
    def registrar_asesinato():
        """Registra un asesinato cometido por el jugador"""
        global asesinatos
        asesinatos += 1
    
    def registrar_dia_mafia():
        """Registra un día más en la mafia"""
        global dias_en_mafia
        dias_en_mafia += 1
    
    def registrar_dinero_obtenido(cantidad):
        """Registra dinero obtenido para estadísticas totales"""
        global dinero_total_obtenido
        dinero_total_obtenido += cantidad
    
    def registrar_dia_prision():
        """Registra un día en prisión"""
        global dias_en_prision
        dias_en_prision += 1
    
    def registrar_mision_completada():
        """Registra una misión completada"""
        global misiones_completadas
        misiones_completadas += 1
    
    def registrar_aliado():
        """Registra un aliado ganado"""
        global aliados_ganados
        aliados_ganados += 1
    
    def registrar_enemigo():
        """Registra un enemigo creado"""
        global enemigos_creados
        enemigos_creados += 1
    
    def registrar_territorio():
        """Registra territorio controlado"""
        global territorio_controlado
        territorio_controlado += 1
    
    def calcular_puntuacion_final():
        """Calcula la puntuación final basada en todas las estadísticas"""
        puntuacion = 0
        
        # Puntuación por dinero
        puntuacion += dinero_total_obtenido // 100
        
        # Puntuación por días en la mafia
        puntuacion += dias_en_mafia * 2
        
        # Puntuación por misiones
        puntuacion += misiones_completadas * 50
        
        # Puntuación por aliados
        puntuacion += aliados_ganados * 100
        
        # Puntuación por territorio
        puntuacion += territorio_controlado * 200
        
        # Penalización por asesinatos
        puntuacion -= asesinatos * 25
        
        # Penalización por días en prisión
        puntuacion -= dias_en_prision * 10
        
        # Penalización por enemigos
        puntuacion -= enemigos_creados * 50
        
        return max(0, puntuacion)

# Label de La Parca (Muerte)
label la_parca:
    $ renpy.sound.stop()
    
    scene bg_dark_alley
    
    narrator "La oscuridad se cierra alrededor de Gian Marco."
    narrator "Sus fuerzas se agotan, su vida se desvanece."
    
    show parca at center
    
    narrator "Y entonces aparece ella... La Parca."
    narrator "Su figura sombría se alza sobre él, segando en mano."
    
    parca "Gian Marco Rossi... tu tiempo ha llegado."
    parca "Has vivido una vida llena de violencia y crimen."
    parca "Pero también de lealtad, honor y determinación."
    
    narrator "La Parca contempla al joven criminal con una mirada que parece penetrar su alma."
    
    parca "Tu historia no termina aquí, muchacho."
    parca "Tienes una segunda oportunidad... si estás dispuesto a pagar el precio."
    
    menu:
        "¿Qué precio debo pagar?":
            jump precio_resurreccion
        "¿Por qué me das otra oportunidad?":
            jump razon_segunda_oportunidad
        "Prefiero aceptar mi destino":
            jump aceptar_muerte

label precio_resurreccion:
    parca "El precio es simple: debes sacrificar algo que valoras."
    parca "Algo que te ha costado tiempo y esfuerzo conseguir."
    
    menu:
        "Sacrificar mi dinero (Perder 5000 pesos, salud al 75%)":
            $ ajustar_estadistica("dinero", -5000)
            $ ajustar_estadistica("salud", 75)
            jump resurreccion_exitosa
        "Sacrificar mi astucia (Perder 20 astucia, salud al 60%)":
            $ ajustar_estadistica("astucia", -20)
            $ ajustar_estadistica("salud", 60)
            jump resurreccion_exitosa
        "Sacrificar mi lealtad (Perder 30 lealtad, salud al 50%)":
            $ ajustar_estadistica("lealtad", -30)
            $ ajustar_estadistica("salud", 50)
            jump resurreccion_exitosa

label razon_segunda_oportunidad:
    parca "Porque tu historia no está completa."
    parca "Tienes el potencial para ser algo más que un simple criminal."
    parca "Para ser un líder, un protector, un hombre de honor."
    
    jump precio_resurreccion

label aceptar_muerte:
    parca "Valiente decisión. Aceptar el destino con dignidad."
    parca "Pero recuerda: la muerte no es el final, solo el comienzo de otra historia."
    
    jump final_muerte

label resurreccion_exitosa:
    parca "Bien. Has pagado el precio."
    parca "Tu vida te ha sido devuelta, pero recuerda: no desperdicies esta oportunidad."
    parca "Haz que tu segunda vida valga la pena."
    
    narrator "La Parca se desvanece en la oscuridad."
    narrator "Gian Marco despierta, débil pero vivo."
    narrator "Ha pagado un precio alto por su resurrección."
    
    $ check_stats()
    $ verificar_victoria()
    
    return

label final_muerte:
    parca "Descansa en paz, Gian Marco Rossi."
    parca "Tu historia ha terminado... por ahora."
    
    narrator "La Parca levanta su segando y..."
    narrator "Todo se vuelve negro."
    
    jump puntuacion_final

# Label para cierre positivo de ramas
label cierre_positivo_rama:
    $ renpy.sound.stop()
    
    scene buenos_aires
    
    narrator "Después de una larga y peligrosa jornada..."
    narrator "Gian Marco ha logrado completar su misión."
    
    show gian_marco_smile at center
    
    narrator "Sonríe mientras contempla la ciudad que ahora conoce tan bien."
    narrator "Las calles de Buenos Aires han sido testigo de su ascenso."
    narrator "De sus victorias, sus derrotas, y su determinación."
    
    narrator "Esta rama de su historia ha llegado a su fin."
    narrator "Pero su viaje en el mundo de la mafia continúa..."
    
    jump puntuacion_final

# Label para puntuación final
label puntuacion_final:
    $ puntuacion = calcular_puntuacion_final()
    
    scene buenos_aires
    
    narrator "=== PUNTUACIÓN FINAL ==="
    narrator ""
    narrator "📅 Días en la mafia: [dias_en_mafia]"
    narrator "💰 Dinero total obtenido: $[dinero_total_obtenido]"
    narrator "🔪 Asesinatos cometidos: [asesinatos]"
    narrator "🚔 Días en prisión: [dias_en_prision]"
    narrator "✅ Misiones completadas: [misiones_completadas]"
    narrator "🤝 Aliados ganados: [aliados_ganados]"
    narrator "⚔️ Enemigos creados: [enemigos_creados]"
    narrator "🗺️ Territorio controlado: [territorio_controlado]"
    narrator ""
    narrator "🏆 PUNTUACIÓN TOTAL: [puntuacion]"
    narrator ""
    narrator "⭐ Status alcanzado: [obtener_escala_reputacion()]"
    narrator "========================"
    
    narrator "Gian Marco Rossi ha vivido una vida extraordinaria en las calles de Buenos Aires."
    narrator "Cada decisión, cada acción, cada alianza ha moldeado su destino."
    
    if puntuacion >= 1000:
        narrator "Su legado será recordado como el de un verdadero maestro del crimen organizado."
    elif puntuacion >= 500:
        narrator "Ha demostrado ser un criminal competente y respetado."
    elif puntuacion >= 200:
        narrator "Su carrera en la mafia ha sido modesta pero honorable."
    else:
        narrator "Su paso por la mafia ha sido breve pero memorable."
    
    narrator ""
    narrator "¿Continuarás su historia en otra rama, o prefieres comenzar una nueva vida?"
    
    menu:
        "Continuar en otra rama":
            jump menu_principal
        "Comenzar nueva vida":
            jump nueva_partida
        "Salir del juego":
            return

label nueva_partida:
    # Resetear todas las estadísticas
    $ lealtad = 0
    $ respeto = 0
    $ karma = 0
    $ salud = 100
    $ astucia = 0
    $ influencia = 0
    $ dinero = 0
    $ dias_en_mafia = 0
    $ dinero_total_obtenido = 0
    $ asesinatos = 0
    $ dias_en_prision = 0
    $ misiones_completadas = 0
    $ aliados_ganados = 0
    $ enemigos_creados = 0
    $ territorio_controlado = 0
    
    narrator "Una nueva vida comienza para Gian Marco Rossi."
    narrator "Las calles de Buenos Aires esperan..."
    narrator "¿Qué historia escribirás esta vez?"
    
    jump start
