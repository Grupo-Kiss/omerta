# RAMA: RECHAZAR OFERTA
label rechazar_oferta:
    $ ajustar_estadistica("respeto", 10)
    $ ajustar_estadistica("karma", 10)
    $ ajustar_estadistica("salud", -5)

    show gian_marco at right
    e "Agradezco la oferta, pero prefiero forjar mi propio destino."

    hide gian_marco
    show figura_misteriosa at right
    f "Una elección valiente, pero estúpida."
    f "Buenos Aires es una ciudad pequeña, Gian Marco. Y acabas de hacerte un enemigo poderoso."
    f "Cuídate las espaldas. Nunca se sabe cuándo la suerte te abandona."

    hide figura_misteriosa

    # La figura desaparece.
    # hide figure mysterious

    narrator "La figura se desvaneció en las sombras, dejando a Gian Marco solo con sus palabras resonando en la noche."
    narrator "Ahora, no solo debía sobrevivir en las calles, sino también a la sombra de una amenaza que él mismo había provocado."

    jump gian_marco_solo

label gian_marco_solo:
    show gian_marco at right
    narrator "El camino en solitario no será fácil. Gian Marco aprieta los puños, la adrenalina de la confrontación todavía en sus venas."
    narrator "¿Cuál será su primer movimiento en una ciudad que de repente se ha vuelto mucho más peligrosa?"

    narrator "Para hacerse un nombre, necesita enviar un mensaje. Un acto que demuestre su audacia y su inteligencia."
    narrator "Recuerda haber oído hablar de un cargamento de licor de contrabando que pertenece a una de las familias menores, los Moretti. Robarles sería un golpe audaz y una forma de llamar la atención de los grandes jugadores."

    scene bg_warehouse_night

    narrator "Se dirige a los muelles, al almacén donde los Moretti guardan su mercancía."
    narrator "El lugar está vigilado, pero no por muchos hombres. Necesita un plan."

    menu:
        "Crear una distracción y entrar por la fuerza.":
            jump plan_fuerza
        "Buscar una forma sigilosa de entrar sin ser visto.":
            jump plan_sigilo
        "Investigar primero para entender mejor la situación.":
            jump investigar_moretti
        "Buscar aliados antes de actuar.":
            jump buscar_aliados

label investigar_moretti:
    $ ajustar_estadistica("astucia", 8)
    $ ajustar_estadistica("respeto", 3)
    
    narrator "Gian Marco decide ser inteligente y investigar primero. Necesita entender mejor a los Moretti antes de actuar."
    narrator "Se dirige a un bar del barrio donde sabe que se reúnen los trabajadores del puerto."
    
    scene bg_street_night2
    
    narrator "En el bar 'El Puerto', el olor a pescado y cerveza es intenso. Los trabajadores hablan en voz baja sobre sus jefes."
    
    define trabajador1 = Character("Trabajador 1")
    define trabajador2 = Character("Trabajador 2")
    
    trabajador1 "Los Moretti... son tipos duros, pero no tan inteligentes como creen."
    trabajador2 "Sí, pero tienen plata. Y en este barrio, la plata lo es todo."
    trabajador1 "Además, tienen protección. No es fácil meterse con ellos."
    
    narrator "Gian Marco escucha atentamente. Los trabajadores no saben que está ahí, pero su información es valiosa."
    
    trabajador2 "Oí que mañana llega un cargamento importante. Algo de Europa."
    trabajador1 "¿Europa? ¿Qué tipo de mercancía?"
    trabajador2 "No sé, pero dicen que vale mucho dinero."
    
    menu:
        "Acercarse a los trabajadores para obtener más información.":
            jump acercarse_trabajadores
        "Seguir escuchando desde lejos.":
            jump seguir_escuchando
        "Irse y planear el robo para mañana.":
            jump planear_robo_manana

label acercarse_trabajadores:
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("astucia", 3)
    
    show gian_marco at right
    e "Disculpen, ¿puedo comprarles una cerveza? Me interesa lo que están diciendo sobre el puerto."
    
    trabajador1 "¿Y a vos qué te importa el puerto?"
    
    e "Busco trabajo. Y me gustaría saber cómo están las cosas antes de meterme."
    
    trabajador2 "Bueno, si es por trabajo... los Moretti siempre necesitan gente."
    trabajador2 "Pero tené cuidado. No son tipos que perdonen errores."
    
    trabajador1 "Y mañana llega un cargamento importante. Si querés trabajo, es un buen momento para preguntar."
    
    menu:
        "¿Qué tipo de cargamento?":
            jump preguntar_cargamento
        "¿Dónde puedo encontrar a los Moretti?":
            jump preguntar_ubicacion_moretti
        "Gracias por la información.":
            jump agradecer_informacion

label seguir_escuchando:
    $ ajustar_estadistica("astucia", 4)
    
    narrator "Gian Marco decide mantenerse discreto y seguir escuchando."
    narrator "Los trabajadores continúan hablando sobre el cargamento de mañana y sobre la rutina de los Moretti."
    
    trabajador1 "Los Moretti llegan al almacén a las 6 de la mañana. Siempre puntuales."
    trabajador2 "Sí, y se van a las 8 de la noche. Dejan solo a dos guardias."
    trabajador1 "Pero esos guardias están armados. No son fáciles de engañar."
    
    narrator "Gian Marco ha obtenido información valiosa sobre los horarios y la seguridad del almacén."
    
    jump planear_robo_manana

label planear_robo_manana:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Con la información obtenida, Gian Marco decide planear el robo para mañana."
    narrator "Los Moretti llegarán a las 6 AM y se irán a las 8 PM. Solo habrá dos guardias armados."
    
    menu:
        "Actuar durante el día, cuando hay más movimiento.":
            jump robo_diurno
        "Actuar por la noche, cuando hay menos gente.":
            jump robo_nocturno
        "Crear una distracción para alejar a los guardias.":
            jump distraccion_guardias

label buscar_aliados:
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("astucia", 3)
    
    narrator "Gian Marco decide que necesita aliados. No puede hacer esto solo."
    narrator "Recuerda haber oído hablar de El Flaco Ariel, un hombre que trabaja por su cuenta en el barrio."
    
    scene bg_street_night
    
    narrator "Se dirige a un bar en San Telmo donde sabe que El Flaco Ariel suele aparecer."
    narrator "El bar está lleno de gente, pero no ve a El Flaco Ariel."
    
    show cantinero at right
    
    db "¿Buscás a alguien en particular?"
    
    show gian_marco at left
    e "Sí, busco a El Flaco Ariel. ¿Sabe dónde puedo encontrarlo?"
    
    db "El Flaco Ariel... no aparece todos los días. Pero si querés, puedo darle un mensaje."
    
    menu:
        "Sí, por favor. Dígale que Gian Marco quiere hablar con él.":
            jump dejar_mensaje_ariel
        "No, mejor lo busco en otro lugar.":
            jump buscar_otro_lugar_ariel
        "¿Puede decirme dónde vive?":
            jump preguntar_direccion_ariel

label dejar_mensaje_ariel:
    $ ajustar_estadistica("respeto", 3)
    
    db "Perfecto. Le voy a decir que lo busques mañana a las 3 de la tarde."
    db "Pero tené cuidado. El Flaco Ariel no es un tipo que se deje engañar fácilmente."
    
    narrator "Gian Marco ha dejado un mensaje para El Flaco Ariel. Mañana a las 3 PM podrá hablar con él."
    
    jump esperar_ariel

label buscar_otro_lugar_ariel:
    $ ajustar_estadistica("astucia", 2)
    
    narrator "Gian Marco decide buscar en otro lugar. Quizás El Flaco Ariel esté en su casa o en otro bar."
    narrator "Pero sin saber dónde vive, será difícil encontrarlo."
    
    jump gian_marco_solo

label preguntar_direccion_ariel:
    $ ajustar_estadistica("respeto", -2)
    
    db "¿Su dirección? No puedo dar esa información. Es confidencial."
    db "Si querés hablar con él, dejá un mensaje o esperá a que aparezca."
    
    jump dejar_mensaje_ariel

label esperar_ariel:
    narrator "Gian Marco decide esperar hasta mañana para hablar con El Flaco Ariel."
    narrator "Mientras tanto, puede planear su estrategia para el robo a los Moretti."
    
    jump planear_robo_manana

label preguntar_cargamento:
    $ ajustar_estadistica("astucia", 4)
    
    trabajador1 "No sé exactamente qué traen, pero dicen que es de Italia."
    trabajador2 "Sí, y que vale mucho dinero. Algo relacionado con la moda, creo."
    
    trabajador1 "Los Moretti están muy orgullosos de este cargamento. Dicen que les va a dar mucho prestigio."
    
    jump preguntar_ubicacion_moretti

label preguntar_ubicacion_moretti:
    $ ajustar_estadistica("astucia", 3)
    
    trabajador2 "Los Moretti tienen su oficina en el segundo piso del almacén."
    trabajador1 "Pero no vayas sin cita. No les gusta que los molesten."
    
    trabajador2 "Si querés trabajo, mejor hablá con el capataz. Se llama Roberto."
    
    jump agradecer_informacion

label agradecer_informacion:
    $ ajustar_estadistica("respeto", 3)
    
    e "Gracias por la información. Les debo una cerveza."
    
    trabajador1 "De nada, pibe. Pero tené cuidado con los Moretti."
    trabajador2 "Sí, no son tipos que perdonen errores."
    
    narrator "Gian Marco ha obtenido información valiosa sobre los Moretti y su cargamento de mañana."
    
    jump planear_robo_manana

label robo_diurno:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("salud", -5)
    
    narrator "Gian Marco decide actuar durante el día. Habrá más movimiento, pero también más oportunidades para mezclarse con la multitud."
    narrator "Se disfraza como un trabajador del puerto y se acerca al almacén a las 10 de la mañana."
    
    scene bg_warehouse_night
    
    narrator "El almacén está lleno de actividad. Camiones entran y salen, trabajadores cargan y descargan mercancías."
    narrator "Gian Marco observa desde lejos, buscando el momento perfecto para actuar."
    
    menu:
        "Esperar a que los Moretti salgan a almorzar.":
            jump esperar_almuerzo
        "Crear una distracción con un camión.":
            jump distraccion_camion
        "Infiltarse disfrazado de trabajador.":
            jump infiltrarse_trabajador

label robo_nocturno:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("salud", -3)
    
    narrator "Gian Marco decide actuar por la noche. Habrá menos gente, pero también menos cobertura."
    narrator "Se acerca al almacén a las 2 de la madrugada, cuando solo están los dos guardias."
    
    scene bg_warehouse_night
    
    narrator "El almacén está en silencio, solo iluminado por las luces de seguridad."
    narrator "Los dos guardias patrullan el perímetro, pero no son muy atentos."
    
    menu:
        "Esperar a que los guardias se distraigan.":
            jump esperar_distraccion
        "Crear un ruido para atraer a uno de los guardias.":
            jump ruido_guardia
        "Atacar directamente a los guardias.":
            jump ataque_directo

label distraccion_guardias:
    $ ajustar_estadistica("astucia", 6)
    $ ajustar_estadistica("salud", -2)
    
    narrator "Gian Marco decide crear una distracción para alejar a los guardias del almacén."
    narrator "Usa un teléfono público para llamar a la policía y reportar un robo en otra parte del puerto."
    
    narrator "La policía llega rápidamente, y los guardias del almacén van a investigar."
    narrator "Gian Marco aprovecha la oportunidad para entrar al almacén."
    
    jump entrar_almacen

label esperar_almuerzo:
    $ ajustar_estadistica("astucia", 4)
    
    narrator "Gian Marco espera hasta las 12 del mediodía, cuando los Moretti salen a almorzar."
    narrator "Los trabajadores también van a comer, dejando el almacén casi vacío."
    
    narrator "Solo quedan dos o tres trabajadores de guardia, pero están distraídos."
    narrator "Gian Marco aprovecha para entrar por una puerta lateral."
    
    jump entrar_almacen

label distraccion_camion:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("salud", -3)
    
    narrator "Gian Marco decide crear una distracción con un camión."
    narrator "Sabe que hay un camión cargado de pescado que debe salir a las 11 de la mañana."
    
    narrator "Cuando el camión está a punto de salir, Gian Marco corta una de las correas que sostienen la carga."
    narrator "El pescado se derrama por toda la entrada del almacén, creando un caos total."
    
    narrator "Todos los trabajadores, incluyendo los Moretti, van a ayudar a limpiar el desastre."
    narrator "Gian Marco aprovecha la confusión para entrar al almacén."
    
    jump entrar_almacen

label infiltrarse_trabajador:
    $ ajustar_estadistica("astucia", 6)
    $ ajustar_estadistica("respeto", 2)
    
    narrator "Gian Marco decide infiltrarse disfrazado de trabajador."
    narrator "Se pone ropa de trabajo y se mezcla con los otros trabajadores."
    
    narrator "Un capataz lo ve y le asigna una tarea: cargar cajas en un camión."
    narrator "Gian Marco trabaja diligentemente, ganándose la confianza de los otros trabajadores."
    
    narrator "Mientras trabaja, observa dónde está guardado el cargamento valioso."
    narrator "Lo encuentra en el segundo piso, en una habitación cerrada con llave."
    
    jump entrar_almacen

label esperar_distraccion:
    $ ajustar_estadistica("astucia", 4)
    
    narrator "Gian Marco espera pacientemente, observando los patrones de los guardias."
    narrator "Después de una hora, uno de los guardias va al baño, dejando solo al otro."
    
    narrator "El guardia restante se sienta en una silla y comienza a leer un periódico."
    narrator "Gian Marco aprovecha para acercarse sigilosamente y golpearlo por detrás."
    
    jump entrar_almacen

label ruido_guardia:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Gian Marco decide crear un ruido para atraer a uno de los guardias."
    narrator "Lanza una piedra contra una ventana del almacén, creando un ruido fuerte."
    
    narrator "Uno de los guardias va a investigar el ruido, dejando solo al otro."
    narrator "Gian Marco aprovecha para neutralizar al guardia restante."
    
    jump entrar_almacen

label ataque_directo:
    $ ajustar_estadistica("salud", -15)
    $ ajustar_estadistica("respeto", 5)
    
    narrator "Gian Marco decide atacar directamente a los guardias."
    narrator "Es arriesgado, pero tiene la ventaja de la sorpresa."
    
    narrator "Se abalanza sobre el primer guardia, logrando desarmarlo."
    narrator "El segundo guardia responde con un golpe que le duele, pero Gian Marco logra neutralizarlo también."
    
    narrator "Está herido, pero ha logrado su objetivo. Los guardias están inconscientes."
    
    jump entrar_almacen

label entrar_almacen:
    $ ajustar_estadistica("astucia", 3)
    
    narrator "Gian Marco ha logrado entrar al almacén. Ahora debe encontrar el cargamento valioso."
    narrator "El almacén está lleno de cajas y mercancías de todo tipo."
    
    narrator "Recuerda que el cargamento valioso está en el segundo piso, en una habitación cerrada."
    narrator "Sube las escaleras sigilosamente, evitando hacer ruido."
    
    narrator "En el segundo piso encuentra la habitación cerrada. La puerta tiene una cerradura de seguridad."
    
    menu:
        "Intentar forzar la cerradura.":
            jump forzar_cerradura
        "Buscar las llaves en el escritorio.":
            jump buscar_llaves
        "Usar explosivos para abrir la puerta.":
            jump usar_explosivos

label forzar_cerradura:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("salud", -5)
    
    narrator "Gian Marco intenta forzar la cerradura con una herramienta que encontró en el almacén."
    narrator "Es difícil, pero después de varios minutos logra abrir la puerta."
    
    narrator "Dentro encuentra el cargamento valioso: cajas llenas de ropa de diseñador italiano."
    narrator "El valor debe ser de al menos 50,000 pesos."
    
    jump robo_exitoso

label buscar_llaves:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Gian Marco decide buscar las llaves en el escritorio de la oficina."
    narrator "Revisa los cajones y encuentra un llavero con varias llaves."
    
    narrator "Prueba las llaves una por una hasta que encuentra la correcta."
    narrator "La puerta se abre, revelando el cargamento valioso: ropa de diseñador italiano."
    
    jump robo_exitoso

label usar_explosivos:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("salud", -10)
    
    narrator "Gian Marco decide usar explosivos para abrir la puerta."
    narrator "Es arriesgado y ruidoso, pero efectivo."
    
    narrator "La explosión abre la puerta, pero también alerta a todo el barrio."
    narrator "Gian Marco entra rápidamente y toma el cargamento valioso."
    
    narrator "Pero ahora debe huir rápidamente. La policía está en camino."
    
    jump robo_exitoso

label robo_exitoso:
    $ ajustar_estadistica("dinero", 50000)
    $ ajustar_estadistica("respeto", 15)
    $ ajustar_estadistica("influencia", 10)
    
    narrator "Gian Marco ha logrado robar el cargamento valioso de los Moretti."
    narrator "El robo ha sido exitoso, pero ahora debe escapar sin ser capturado."
    
    narrator "Toma el cargamento y sale del almacén por la misma ruta por la que entró."
    narrator "En la calle, puede oír sirenas a lo lejos. La policía está en camino."
    
    menu:
        "Huir rápidamente con el cargamento.":
            jump huir_cargamento
        "Esconder el cargamento y volver más tarde.":
            jump esconder_cargamento
        "Dividir el cargamento y venderlo por partes.":
            jump dividir_cargamento

label huir_cargamento:
    $ ajustar_estadistica("salud", -10)
    $ ajustar_estadistica("astucia", 3)
    
    narrator "Gian Marco decide huir rápidamente con todo el cargamento."
    narrator "Es arriesgado cargar tanto peso, pero no quiere dejar nada atrás."
    
    narrator "Corre por las calles del puerto, evitando las patrullas de policía."
    narrator "Finalmente llega a un lugar seguro donde puede esconder el cargamento."
    
    narrator "El robo ha sido un éxito total. Gian Marco ha demostrado su valía en las calles."
    
    jump consecuencias_robo

label esconder_cargamento:
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Gian Marco decide esconder el cargamento en un lugar seguro y volver más tarde."
    narrator "Es más inteligente, pero también más arriesgado."
    
    narrator "Encuentra un almacén abandonado y esconde el cargamento bajo unas tablas."
    narrator "Marca el lugar para poder encontrarlo más tarde."
    
    narrator "Ahora puede escapar más fácilmente, pero debe confiar en que el cargamento siga ahí."
    
    jump consecuencias_robo

label dividir_cargamento:
    $ ajustar_estadistica("astucia", 6)
    $ ajustar_estadistica("dinero", 30000)
    
    narrator "Gian Marco decide ser inteligente y dividir el cargamento."
    narrator "Toma solo la parte más valiosa y deja el resto escondido."
    
    narrator "Es más seguro y le da dinero inmediato, pero también reduce el valor total del robo."
    narrator "Ahora puede escapar más fácilmente con menos peso."
    
    jump consecuencias_robo

label consecuencias_robo:
    narrator "El robo a los Moretti ha sido un éxito, pero las consecuencias no tardan en llegar."
    narrator "Al día siguiente, todo el barrio habla del audaz robo."
    
    narrator "Los Moretti están furiosos y han ofrecido una recompensa por información sobre el ladrón."
    narrator "Pero también hay admiración por la audacia del acto."
    
    narrator "Gian Marco ha logrado lo que quería: se ha hecho un nombre en las calles."
    narrator "Ahora es conocido como 'El Fantasma', un ladrón que puede entrar y salir sin ser visto."
    
    narrator "Pero también ha hecho enemigos poderosos. Los Moretti no olvidarán este insulto."
    
    menu:
        "Continuar con más robos para consolidar su reputación.":
            jump continuar_robos
        "Lay bajo por un tiempo hasta que las cosas se calmen.":
            jump lay_bajo
        "Buscar aliados para protegerse de los Moretti.":
            jump buscar_aliados_proteccion

label continuar_robos:
    $ ajustar_estadistica("respeto", 10)
    $ ajustar_estadistica("influencia", 5)
    $ ajustar_estadistica("salud", -5)
    
    narrator "Gian Marco decide continuar con más robos para consolidar su reputación."
    narrator "En las siguientes semanas, roba a varias familias menores del barrio."
    
    narrator "Su reputación crece rápidamente. Ahora es temido y respetado en las calles."
    narrator "Pero también está atrayendo demasiada atención de la policía y de las familias mayores."
    
    narrator "Los Moretti han contratado mercenarios para encontrarlo y vengarse."
    
    jump la_caceria

label lay_bajo:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("salud", 3)
    
    narrator "Gian Marco decide lay bajo por un tiempo hasta que las cosas se calmen."
    narrator "Es inteligente, pero también aburrido."
    
    narrator "Pasa las siguientes semanas en su casa, evitando salir excepto para lo esencial."
    narrator "Su madre está preocupada por él, pero no pregunta demasiado."
    
    narrator "Las cosas se calman gradualmente, pero también su reputación se desvanece."
    narrator "En las calles, la gente comienza a olvidar al 'Fantasma'."
    
    jump reaparicion

label buscar_aliados_proteccion:
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("astucia", 4)
    
    narrator "Gian Marco decide buscar aliados para protegerse de los Moretti."
    narrator "Recuerda que dejó un mensaje para El Flaco Ariel."
    
    narrator "Va al bar donde dejó el mensaje, esperando encontrar a El Flaco Ariel."
    narrator "Esta vez, El Flaco Ariel está ahí."
    
    show flaco_ariel at right
    
    fa "Así que vos sos el pibe que me dejó el mensaje. Gian Marco, ¿verdad?"
    
    show gian_marco at left
    e "Sí, soy yo. Necesito tu ayuda."
    
    fa "¿Mi ayuda? ¿Para qué?"
    
    e "Robé a los Moretti. Ahora están buscando venganza."
    
    fa "Los Moretti... son tipos duros. ¿Qué robaste?"
    
    e "Un cargamento de ropa italiana. Vale mucho dinero."
    
    fa "Interesante. ¿Y qué querés de mí?"
    
    menu:
        "Quiero que me ayudes a vender el cargamento.":
            jump vender_cargamento_ariel
        "Quiero que me protejas de los Moretti.":
            jump proteccion_ariel
        "Quiero trabajar contigo.":
            jump trabajar_ariel

label vender_cargamento_ariel:
    $ ajustar_estadistica("dinero", 40000)
    $ ajustar_estadistica("respeto", 5)
    
    fa "Vender el cargamento... puedo ayudarte con eso."
    fa "Tengo contactos que pueden mover esa mercancía sin problemas."
    fa "Pero me quedo con el 20% de la venta."
    
    e "Deal. ¿Cuándo podemos hacerlo?"
    
    fa "Mañana. Te voy a presentar a mis contactos."
    
    narrator "Gian Marco ha encontrado un aliado valioso en El Flaco Ariel."
    narrator "Juntos pueden vender el cargamento y dividir las ganancias."
    
    jump alianza_ariel

label proteccion_ariel:
    $ ajustar_estadistica("respeto", 8)
    $ ajustar_estadistica("lealtad", 3)
    
    fa "Protección... eso es más complicado."
    fa "Los Moretti son poderosos. No puedo enfrentarlos directamente."
    fa "Pero puedo darte información y ayudarte a moverte por la ciudad sin ser visto."
    
    e "¿Qué tipo de información?"
    
    fa "Sobre sus movimientos, sus rutinas, sus debilidades."
    fa "Con esa información, podés evitarlos o atacarlos cuando sean vulnerables."
    
    jump alianza_ariel

label trabajar_ariel:
    $ ajustar_estadistica("lealtad", 5)
    $ ajustar_estadistica("respeto", 3)
    
    fa "Trabajar conmigo... interesante."
    fa "Pero tenés que entender que yo trabajo solo. No tengo empleados."
    fa "Lo que puedo ofrecerte es una alianza. Trabajamos juntos cuando conviene, pero cada uno por su cuenta."
    
    e "Suena bien. ¿Qué tipo de trabajos?"
    
    fa "Robos, principalmente. Pero también protección y distribución."
    fa "Si tenés talento, podemos hacer buenos negocios juntos."
    
    jump alianza_ariel

label alianza_ariel:
    narrator "Gian Marco ha formado una alianza con El Flaco Ariel."
    narrator "Juntos son más fuertes que por separado."
    
    narrator "El Flaco Ariel le da información valiosa sobre los Moretti y sus movimientos."
    narrator "También le ayuda a vender parte del cargamento robado."
    
    narrator "Con el dinero y la información, Gian Marco puede planear su siguiente movimiento."
    narrator "Pero los Moretti no se han rendido. Han contratado mercenarios para encontrarlo."
    
    # Verificar si ha alcanzado la victoria
    $ verificar_victoria()
    
    jump la_caceria

# La Cacería - Persecución de los Moretti
label la_caceria:
    narrator "Los Moretti han contratado mercenarios para encontrar a Gian Marco."
    narrator "Es hora de devolver el golpe y demostrar que no se puede comprar su cabeza."
    
    scene bg_street_night
    
    narrator "Con la información de El Flaco Ariel, Gian Marco conoce los movimientos de los Moretti."
    narrator "Puede elegir entre diferentes estrategias para enfrentarlos."
    
    menu:
        "Ataque directo a la sede de los Moretti (Alto riesgo, alta recompensa)":
            jump ataque_directo_moretti
        "Emboscada a los mercenarios (Riesgo medio, recompensa media)":
            jump emboscada_mercenarios
        "Infiltración y sabotaje (Bajo riesgo, recompensa variable)":
            jump infiltracion_sabotaje
        "Esperar y preparar mejor (Sin riesgo, tiempo para planear)":
            jump esperar_preparar

label ataque_directo_moretti:
    $ ajustar_estadistica("salud", -20)
    $ ajustar_estadistica("respeto", 25)
    $ ajustar_estadistica("dinero", 2000)
    $ ajustar_estadistica("influencia", 30)
    
    narrator "Gian Marco decide atacar directamente la sede de los Moretti."
    narrator "Es una operación audaz y peligrosa."
    
    narrator "La batalla es feroz. Gian Marco demuestra su valentía y habilidad."
    narrator "Los Moretti sufren pérdidas significativas y su reputación se ve dañada."
    
    narrator "Pero Gian Marco también recibe heridas graves en el proceso."
    
    jump final_caceria

label emboscada_mercenarios:
    $ ajustar_estadistica("salud", -10)
    $ ajustar_estadistica("respeto", 15)
    $ ajustar_estadistica("dinero", 1500)
    $ ajustar_estadistica("astucia", 20)
    
    narrator "Gian Marco planea una emboscada a los mercenarios contratados por los Moretti."
    narrator "Usa su astucia y conocimiento del terreno para su ventaja."
    
    narrator "La emboscada es exitosa. Los mercenarios son derrotados y el mensaje es claro."
    narrator "Los Moretti ahora saben que no pueden comprar su seguridad."
    
    jump final_caceria

label infiltracion_sabotaje:
    $ ajustar_estadistica("astucia", 25)
    $ ajustar_estadistica("respeto", 10)
    $ ajustar_estadistica("dinero", 1000)
    $ ajustar_estadistica("influencia", 20)
    
    narrator "Gian Marco se infiltra en las operaciones de los Moretti."
    narrator "Usa su astucia para sabotear sus negocios sin ser detectado."
    
    narrator "El sabotaje es sutil pero efectivo. Los Moretti pierden dinero y confianza."
    narrator "Gian Marco demuestra que puede golpear sin ser visto."
    
    jump final_caceria

label esperar_preparar:
    $ ajustar_estadistica("astucia", 15)
    $ ajustar_estadistica("salud", 5)
    
    narrator "Gian Marco decide esperar y prepararse mejor."
    narrator "Usa el tiempo para mejorar sus habilidades y planear una estrategia más elaborada."
    
    narrator "La paciencia es una virtud en este juego. Los Moretti no saben cuándo será golpeado."
    
    jump final_caceria

label final_caceria:
    $ verificar_victoria()
    
    narrator "La cacería ha terminado. Gian Marco ha demostrado su valía y poder."
    narrator "Los Moretti ya no son una amenaza seria para él."
    
    narrator "Su reputación como 'El Fantasma' se ha consolidado en las calles."
    narrator "Ahora es respetado y temido por igual."
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Continuar expandiendo su imperio":
            jump crecimiento_independiente
        "Buscar nuevos desafíos":
            jump nuevos_desafios
        "Considerar una alianza con familias mayores":
            jump alianza_familias_mayores
        "Cerrar esta rama de la historia":
            jump cierre_rama_solitario

label nuevos_desafios:
    narrator "Gian Marco busca nuevos desafíos para expandir su poder."
    narrator "Las calles de Buenos Aires ofrecen infinitas posibilidades."
    
    return

label alianza_familias_mayores:
    narrator "Gian Marco considera formar alianzas con familias más poderosas."
    narrator "Es un paso arriesgado pero que podría llevarlo al siguiente nivel."
    
    return

# Nueva sección: Oportunidades de crecimiento independiente
label crecimiento_independiente:
    narrator "Con el tiempo, Gian Marco comienza a crear su propia red de contactos y oportunidades."
    narrator "Su reputación como 'El Fantasma' le abre puertas que antes no existían."
    
    scene bg_street_night
    
    narrator "En las calles, la gente comienza a hablar de él con respeto y temor."
    narrator "Los pequeños criminales buscan su protección, y los comerciantes pagan por su seguridad."
    
    menu:
        "Establecer un negocio de protección (Más dinero, más influencia)":
            jump negocio_proteccion
        "Crear una red de información (Más astucia, más respeto)":
            jump red_informacion
        "Convertirse en prestamista (Más dinero, más poder)":
            jump prestamista

label negocio_proteccion:
    $ ajustar_estadistica("dinero", 1200)
    $ ajustar_estadistica("influencia", 25)
    $ ajustar_estadistica("respeto", 20)
    $ ajustar_estadistica("salud", -5)
    
    narrator "Gian Marco establece un negocio de protección para comercios del barrio."
    narrator "Los comerciantes pagan 200 pesos por mes por su seguridad."
    narrator "Es un negocio lucrativo que le da estabilidad financiera y poder en el barrio."
    
    narrator "Pero también atrae la atención de las familias mayores, que ven su territorio amenazado."
    
    jump verificar_progreso_independiente

label red_informacion:
    $ ajustar_estadistica("astucia", 15)
    $ ajustar_estadistica("respeto", 15)
    $ ajustar_estadistica("influencia", 20)
    $ ajustar_estadistica("dinero", 800)
    
    narrator "Gian Marco crea una red de informantes en todo el barrio."
    narrator "Los pibes de la calle, los trabajadores del puerto, y hasta algunos policías le venden información."
    narrator "La información es poder, y ahora tiene acceso a secretos que otros solo pueden soñar."
    
    narrator "Su red le permite anticipar movimientos de la policía y de otras familias."
    
    jump verificar_progreso_independiente

label prestamista:
    $ ajustar_estadistica("dinero", 1500)
    $ ajustar_estadistica("influencia", 30)
    $ ajustar_estadistica("respeto", 25)
    $ ajustar_estadistica("karma", -10)
    
    narrator "Gian Marco se convierte en prestamista, ofreciendo dinero a altos intereses."
    narrator "Es un negocio cruel pero muy lucrativo."
    narrator "Los deudores desesperados pagan cualquier precio por dinero rápido."
    
    narrator "Pero también crea enemigos entre quienes no pueden pagar sus deudas."
    
    jump verificar_progreso_independiente

label verificar_progreso_independiente:
    $ verificar_victoria()
    
    narrator "Gian Marco ha crecido significativamente en su carrera independiente."
    narrator "Su reputación y riqueza aumentan constantemente."
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Expandir el negocio actual":
            jump expandir_negocio
        "Diversificar en otras áreas":
            jump diversificar_negocios
        "Buscar alianzas más poderosas":
            jump buscar_alianzas_poderosas

label expandir_negocio:
    $ ajustar_estadistica("dinero", 500)
    $ ajustar_estadistica("influencia", 10)
    
    narrator "Gian Marco decide expandir su negocio actual."
    narrator "Más clientes, más territorio, más dinero."
    narrator "Pero también más responsabilidades y más enemigos."
    
    return

label diversificar_negocios:
    $ ajustar_estadistica("astucia", 8)
    $ ajustar_estadistica("dinero", 300)
    
    narrator "Gian Marco decide diversificar sus negocios."
    narrator "No poner todos los huevos en una sola canasta."
    narrator "Es más seguro, aunque menos lucrativo a corto plazo."
    
    return

label buscar_alianzas_poderosas:
    $ ajustar_estadistica("influencia", 15)
    $ ajustar_estadistica("lealtad", 5)
    
    narrator "Gian Marco decide buscar alianzas con familias más poderosas."
    narrator "Quizás Don Costello esté dispuesto a negociar."
    narrator "O tal vez otras familias vean valor en una alianza con él."
    
    # Verificar si ha alcanzado la victoria
    $ verificar_victoria()
    
    # Registrar progreso
    $ registrar_dia_mafia()
    $ registrar_aliado()
    
    jump cierre_rama_solitario

# Cierre de la rama solitaria
label cierre_rama_solitario:
    narrator "Gian Marco ha logrado sobrevivir y prosperar por su cuenta."
    narrator "Su independencia y astucia le han servido bien."
    narrator "Esta rama de su historia ha llegado a su fin."
    
    jump cierre_positivo_rama

# Verificación de muerte por salud
label verificar_salud_solitario:
    if salud <= 0:
        $ registrar_muerte()
    return

# Nueva sección: Eventos aleatorios que pueden cambiar el juego
label eventos_aleatorios_independiente:
    $ event_roll = renpy.random.randint(1, 100)
    
    if event_roll <= 20:
        jump golpe_suerte
    elif event_roll <= 40:
        jump problema_inesperado
    elif event_roll <= 60:
        jump oportunidad_negocio
    elif event_roll <= 80:
        jump amenaza_nueva
    else:
        jump encuentro_fortuna

label golpe_suerte:
    $ ajustar_estadistica("dinero", 1000)
    $ ajustar_estadistica("respeto", 10)
    
    narrator "¡Golpe de suerte! Gian Marco encuentra un maletín abandonado con 1000 pesos."
    narrator "También ayuda a resolver un conflicto menor en el barrio, ganando respeto."
    
    jump verificar_progreso_independiente

label problema_inesperado:
    $ ajustar_estadistica("dinero", -300)
    $ ajustar_estadistica("salud", -10)
    
    narrator "Un problema inesperado: la policía hace una redada en uno de sus negocios."
    narrator "Pierde 300 pesos en sobornos y sufre algunas heridas menores al escapar."
    
    jump verificar_progreso_independiente

label oportunidad_negocio:
    $ ajustar_estadistica("dinero", 600)
    $ ajustar_estadistica("astucia", 5)
    
    narrator "Una oportunidad de negocio se presenta: un comerciante rico busca protección."
    narrator "Gian Marco negocia hábilmente y obtiene un contrato lucrativo de 600 pesos."
    
    jump verificar_progreso_independiente

label amenaza_nueva:
    $ ajustar_estadistica("respeto", -5)
    $ ajustar_estadistica("salud", -15)
    
    narrator "Una nueva amenaza aparece: un grupo de matones de otra familia lo ataca."
    narrator "Logra defenderse, pero sufre heridas y pierde algo de respeto en las calles."
    
    jump verificar_progreso_independiente

label encuentro_fortuna:
    $ ajustar_estadistica("dinero", 800)
    $ ajustar_estadistica("influencia", 15)
    
    narrator "Un encuentro fortuito: Gian Marco salva a un comerciante rico de un robo."
    narrator "El comerciante le paga 800 pesos y le presenta a otros comerciantes influyentes."
    
    jump verificar_progreso_independiente

label reaparicion:
    narrator "Después de varias semanas de lay bajo, Gian Marco decide que es hora de reaparecer."
    narrator "Su reputación se ha desvanecido, pero también la atención de los Moretti."
    
    narrator "Sale de su casa una noche, decidido a recuperar su posición en las calles."
    narrator "Pero las cosas han cambiado mientras estaba escondido."
    
    narrator "Los Moretti han fortalecido su seguridad. Han contratado más guardias y mejorado sus sistemas."
    narrator "También han hecho alianzas con otras familias menores para protegerse."
    
    narrator "Gian Marco se da cuenta de que el juego se ha vuelto más complicado."
    narrator "Ya no puede actuar solo como antes."
    
    jump buscar_aliados_proteccion

label plan_fuerza:
    $ ajustar_estadistica("respeto", 10)
    $ ajustar_estadistica("salud", -15)
    # El Lobo Solitario
    narrator "El abordaje fue brutal. Gian Marco, con una caña (escopeta recortada) bajo un sobretodo, los esperó en un semáforo en la autopista Richieri."
    narrator "Reventó las gomas del camión con dos tiros certeros, forzó la puerta y neutralizó al guarura de una cachada (golpe) con la culata. Fue rápido, sucio y efectivo."
    narrator "Pero ruidoso. Muy ruidoso. La policía encontró vainas servidas y tuvo testigos del escape en moto. Su descripción (alto, contextura fuerte, capucha) ya está en una planilla de la comisaría."
    narrator "Y lo peor: los Moretti no están humillados, están furiosos. Y ahora tienen una pista. Contratan a unos pesados \"paraguas\" (mercenarios) de Fuerte Apache para cazarlo."
    narrator "Su nombre ya no susurran; lo gritan, con odio. Es una guerra, no una leyenda."

    # La Cacería
    scene bg_dark_alley
    show gian_marco at right

    narrator "Un par de noches después, la furia de los Moretti te encuentra. En un callejón de Boedo, dos sombras te cortan el paso. No son matones comunes, se mueven con disciplina militar."

    hide gian_marco

    paragua1 "El Pibe Sombra, eh? Los Moretti te mandan saludos."
    paragua2 "Y un pasaje de ida al cementerio de la Chacarita."

    narrator "Estás atrapado. A tu izquierda, una escalera de incendios oxidada. A tu derecha, un contenedor de basura."

    if astucia > 20:
        menu:
            "Distraerlos y usar la escalera. (Astucia > 20)":
                jump escape_escalera
            "Usar el contenedor como cobertura y pelear.":
                jump fight_contenedor
    else:
        menu:
            "Intentar subir la escalera.":
                jump escape_escalera_fail
            "Usar el contenedor como cobertura y pelear.":
                jump fight_contenedor

label escape_escalera:
    $ ajustar_estadistica("astucia", 5)
    narrator "Pateas un tacho de basura en la dirección opuesta. El ruido les llama la atención un segundo, el tiempo justo para que te trepes a la escalera."
    narrator "Una bala roza el metal a centímetros de tu cabeza, pero ya estás fuera de su alcance. Escapaste, por ahora."
    hide gian_marco
    return

label escape_escalera_fail:
    $ ajustar_estadistica("salud", -30)
    narrator "Intentas subir la escalera, pero está resbaladiza por la lluvia. Te patinas y caes."
    narrator "Uno de los mercenarios te patea las costillas mientras estás en el suelo. Te duele hasta respirar."
    $ check_health()
    jump fight_contenedor

label fight_contenedor:
    narrator "Te lanzas detrás del contenedor. Las balas impactan contra el metal. Estás arrinconado."
    menu:
        "Asomar y disparar a ciegas.":
            $ ajustar_estadistica("salud", -40)
            narrator "Asomas el brazo y vacías el cargador. No le das a nada, y una bala te atraviesa el hombro. El dolor es insoportable."
            $ check_health()
            narrator "Te queda una sola opción..."
            jump fight_rush
        "Esperar una oportunidad.":
            $ ajustar_estadistica("astucia", 5)
            narrator "Esperas, conteniendo la respiración. Oyes sus pasos acercándose por lados opuestos."
            jump fight_oportunidad

label fight_oportunidad:
    narrator "Cuando uno de ellos se asoma, disparas. Un tiro certero. Cae sin un ruido."
    narrator "El otro, sorprendido, responde con una ráfaga. Te cubres justo a tiempo."
    menu:
        "Atacar de frente.":
            jump fight_rush
        "Rodearlo por el otro lado del callejón.":
            $ ajustar_estadistica("salud", -20)
            narrator "Intentas flanquearlo, pero te ve venir. Te da en la pierna, pero logras acortar la distancia."
            $ check_health()
            jump fight_rush

label fight_rush:
    narrator "Sin más opciones, sales de la cobertura y te abalanzas sobre el último mercenario. Es todo o nada."
    $ roll = renpy.random.randint(1, 100)
    if roll + respeto > 50:
        $ ajustar_estadistica("respeto", 10)
        narrator "Tu ferocidad lo toma por sorpresa. Logras desarmarlo y neutralizarlo. Estás herido, pero vivo."
        narrator "El respeto en las calles por el Pibe Sombra se convierte en temor. Y el temor es un tipo de poder."
        hide gian_marco
        return
    else:
        $ ajustar_estadistica("salud", -100)
        narrator "Él es más rápido. Más fuerte. Sientes un frío agudo en el pecho y luego... nada."
        $ check_health()
        return

label plan_sigilo:
    $ ajustar_estadistica("astucia", 15)
    $ ajustar_estadistica("respeto", 5)

    # El Fantasma de la 21-24
    narrator "La noche olía a contaminación del Riachuelo y a puchero de mil casas. Gian Marco, encapuchado y con ropas oscuras, observaba desde la terraza de una casilla de chapa."
    narrator "Abajo, el camión de los Moretti avanzaba a paso de hombre por el angosto pasillo de tierra, las luces rebotando en los cables de luz que colgaban como guirnaldas tristes."
    
    narrator "Todo salió como en el guión del Flaco Ariel. Un pibe en una bicicleta se \"cayó\" frente al camión, distrayendo al chofer y al guarura que lo acompañaba."
    narrator "En ese instante, dos figuras surgieron de la oscuridad. El \"fierrero\", un viejo con manos de alicate, hizo \"cantar el motor\" del camión en segundos, mientras el \"cartelero\" pintaba con aerosol una flecha y un \"DESVÍO ->\" en un paredón, desviando el tráfico de motos y gente hacia otro callejón."

    narrator "El chofer del camión, confundido y nervioso en ese laberinto hostil, tomó el desvío falso. cincuenta metros después, el callejón se cerraba con una pila de escombros y chatarra."
    narrator "Para cuando quiso retroceder, una multitud de curiosos y pibes ya bloqueaba el paso. No eran agresivos, solo... presentes. El mensaje era claro: \"Acá, vos no existís\"."

    narrator "Gian Marco no tocó el camión. Dio la señal. De las sombras, hombres del Flaco Ariel descargaron la mercancía en carritos de supermercado y motos con baúl, desapareciendo en la villa en menos de diez minutos."
    narrator "Un robo perfecto. Sin violencia, sin testigos útiles, sin dejar rastro. Solo un camión vacío y un par de tipos quemados en medio de una barriada que nunca hablaría."

    narrator "Al día siguiente, en las mesas de café de Boedo y Parque Patricios, no se hablaba de otra cosa. \"¿Viste? Se lo fumaron como a un pucho barato. *Dicen que fue el Pibe Sombra...* ¡Ni los patovicas de los Moretti pudieron hacer nada!\"."
    narrator "Gian Marco, tomando un submarino en el mismo café notable, escuchaba. No sonreía. Su reputación ya no era un rumor; era una leyenda urbana. Y las leyendas atraen a todo tipo de personajes."
    hide gian_marco
    return


