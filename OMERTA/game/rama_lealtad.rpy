# RAMA: ACEPTAR OFERTA
label aceptar_oferta:
    $ ajustar_estadistica("lealtad", 10)
    $ ajustar_estadistica("respeto", 5)
    $ ajustar_estadistica("karma", -10)

    show gian_marco at right
    e "Si el precio es la lealtad, estoy dispuesto a pagarlo."

    hide gian_marco
    show figura_misteriosa at right
    f "Bien dicho, muchacho. La lealtad lo es todo."
    f "Sígueme. Don Costello quiere conocerte."
    hide figura_misteriosa

    scene bg_luxurious_room

    show don_costello at right

    narrator "Gian Marco entró en una habitación lujosamente decorada. Al fondo, sentado en un sillón de cuero, estaba Don Costello, el jefe de la familia."

    c "Así que este es el joven del que tanto hablas."
    c "Acércate, muchacho. Dicen que eres rápido y no haces preguntas."
    c "Tu primera tarea será entregar un paquete. Sin preguntas. ¿Entendido?"

    menu:
        "Asentir en silencio y coger el paquete.":
            jump primera_mision
        "Preguntar qué hay en el paquete.":
            hide don_costello
            jump preguntar_paquete
        "Preguntar por qué confían en mí.":
            jump preguntar_confianza
        "Preguntar cuáles son las consecuencias de fallar.":
            jump preguntar_consecuencias

label preguntar_confianza:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("lealtad", 3)
    
    c "Una pregunta inteligente. No confiamos en ti... aún."
    c "Esta es tu prueba. Si la superas, ganarás nuestra confianza."
    c "Si fallas... bueno, mejor que no falles."
    
    menu:
        "Entiendo. Tomaré el paquete.":
            jump primera_mision
        "¿Y si quiero saber más sobre la familia primero?":
            jump preguntar_familia
        "¿Cuánto tiempo tengo para la entrega?":
            jump preguntar_tiempo

label preguntar_consecuencias:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("lealtad", 2)
    
    c "Las consecuencias... dependen de cómo falles."
    c "Si es por mala suerte, te damos otra oportunidad."
    c "Si es por traición... no quieres saber las consecuencias."
    
    menu:
        "Entiendo. Tomaré el paquete.":
            jump primera_mision
        "¿Y si me atrapa la policía?":
            jump preguntar_policia
        "¿Qué pasa si pierdo el paquete?":
            jump preguntar_perder_paquete

label preguntar_familia:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("lealtad", 2)
    
    c "La familia... somos los Costello. Llevamos 50 años en este negocio."
    c "Protegemos a los nuestros, pero exigimos lealtad absoluta."
    c "¿Tienes más preguntas, o quieres empezar a trabajar?"
    
    menu:
        "No más preguntas. Tomaré el paquete.":
            jump primera_mision
        "¿Quiénes son los otros miembros importantes?":
            jump preguntar_miembros
        "¿Cuál es la historia de la familia?":
            jump preguntar_historia

label preguntar_tiempo:
    $ ajustar_estadistica("astucia", 3)
    
    c "Tienes hasta el amanecer. No más, no menos."
    c "La puntualidad es una virtud que valoramos mucho."
    
    jump primera_mision

label preguntar_policia:
    $ ajustar_estadistica("astucia", 4)
    
    c "Si te atrapa la policía, mantienes la boca cerrada."
    c "Nosotros nos encargamos del resto. Pero si hablas..."
    c "No quieres que terminemos lo que la policía empiece."
    
    jump primera_mision

label preguntar_perder_paquete:
    $ ajustar_estadistica("astucia", 3)
    
    c "Si pierdes el paquete, lo reemplazas. Con tu dinero o con tu vida."
    c "Es simple: el paquete llega a su destino, o tú no llegas a ningún lado."
    
    jump primera_mision

label preguntar_miembros:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("lealtad", 2)
    
    c "Los miembros importantes... está El Tano Vittorio, mi brazo derecho."
    c "El Flaco Ariel, que maneja la distribución. Y otros que conocerás con el tiempo."
    c "Pero por ahora, concéntrate en tu tarea."
    
    jump primera_mision

label preguntar_historia:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("lealtad", 3)
    
    c "La historia... mi padre llegó de Sicilia en los años 30."
    c "Construyó esto desde la nada, con trabajo duro y lealtad."
    c "Ahora es mi turno de mantener vivo su legado."
    c "¿Te gustaría ser parte de esa historia?"
    
    menu:
        "Sí, quiero ser parte de la historia.":
            jump primera_mision
        "Es una historia interesante. Tomaré el paquete.":
            jump primera_mision

label primera_mision:
    $ ajustar_estadistica("lealtad", 5)
    $ ajustar_estadistica("karma", -5)

    hide don_costello
    show gian_marco at right
    e "..."
    hide gian_marco
    show don_costello at right
    narrator "Gian Marco coge el paquete, pesado y envuelto en tela basta. Siente la mirada de Don Costello en su nuca."
    c "Tienes hasta el amanecer. Ve."

    hide don_costello
    scene bg_dark_alley

    narrator "La dirección lo lleva a un callejón oscuro y maloliente en los suburbios de Buenos Aires."
    narrator "Una puerta de metal oxidado es su destino. Llama dos veces, como le indicaron."
    narrator "La puerta se abre con un chirrido, y un hombre corpulento lo mira de arriba abajo."

    show hombre_corpulento at right
    h "El paquete."

    narrator "Gian Marco se lo entrega. El hombre lo inspecciona y asiente."

    h "Espera aquí."

    narrator "El hombre desaparece dentro, dejando la puerta entreabierta. Gian Marco puede oír voces apagadas."
    narrator "De repente, un grito ahogado, seguido de un ruido sordo. Silencio."
    narrator "Antes de que pueda reaccionar, la puerta se abre de golpe. El hombre corpulento yace en el suelo, en un charco de sangre. Detrás de él, una figura con un sombrero de ala ancha lo mira fijamente."

    hide hombre_corpulento
    show sombra at right
    s "Tú no has visto nada. ¿Entendido?"

    narrator "La figura le arroja una bolsa de monedas y desaparece por la parte trasera."
    narrator "Gian Marco está paralizado. Acaba de ser testigo de un asesinato. No sabe quién era la víctima, ni el asesino. Solo sabe que está metido en algo mucho más grande de lo que imaginaba."

    menu:
        "Coger el dinero y huir.":
            hide sombra
            jump huir_escena
        "Informar a Don Costello de lo sucedido.":
            hide sombra
            jump informar_costello
        "Investigar qué pasó antes de irse.":
            jump investigar_escena
        "Esperar y ver si alguien más aparece.":
            jump esperar_escena

label investigar_escena:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("salud", -5)
    
    narrator "Gian Marco decide investigar. Se acerca al cuerpo del hombre corpulento."
    narrator "En su bolsillo encuentra una libreta con direcciones y nombres. También un reloj de oro."
    
    menu:
        "Tomar la libreta y el reloj.":
            jump tomar_evidencias
        "Dejar todo como está.":
            jump dejar_evidencias
        "Fotografiar la escena con el celular.":
            jump fotografiar_escena

label esperar_escena:
    $ ajustar_estadistica("astucia", 3)
    $ ajustar_estadistica("salud", -3)
    
    narrator "Gian Marco decide esperar. Quizás alguien más aparezca y pueda obtener más información."
    narrator "Después de media hora, oye sirenas a lo lejos. La policía está en camino."
    
    menu:
        "Huir antes de que llegue la policía.":
            jump huir_policia
        "Quedarse y fingir que acaba de llegar.":
            jump fingir_inocencia
        "Esconderse y observar.":
            jump esconderse_observar

label tomar_evidencias:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("dinero", 500)
    $ ajustar_estadistica("karma", -3)
    
    narrator "Gian Marco toma la libreta y el reloj. La información podría ser valiosa."
    narrator "El reloj de oro vale al menos 500 pesos. La libreta contiene información sensible."
    
    jump informar_costello

label dejar_evidencias:
    $ ajustar_estadistica("karma", 2)
    
    narrator "Gian Marco decide no tocar nada. Es mejor no dejar huellas."
    narrator "La escena se mantiene intacta, lo que podría ser útil para la investigación."
    
    jump informar_costello

label fotografiar_escena:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("karma", -2)
    
    narrator "Gian Marco toma algunas fotos con su celular. La evidencia visual podría ser útil."
    narrator "Pero también es arriesgado. Si alguien revisa su teléfono, podría tener problemas."
    
    jump informar_costello

label huir_policia:
    $ ajustar_estadistica("salud", -5)
    $ ajustar_estadistica("astucia", 3)
    
    narrator "Gian Marco huye por la parte trasera del edificio. Las sirenas se acercan."
    narrator "Logra escapar sin ser visto, pero está agotado por el esfuerzo."
    
    jump informar_costello

label fingir_inocencia:
    $ ajustar_estadistica("astucia", 4)
    $ ajustar_estadistica("respeto", 2)
    
    narrator "Gian Marco decide fingir que acaba de llegar. Cuando la policía aparece, actúa sorprendido."
    narrator "Los oficiales lo interrogan brevemente, pero su historia es creíble."
    
    jump informar_costello

label esconderse_observar:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("salud", -2)
    
    narrator "Gian Marco se esconde en un rincón oscuro. Desde allí observa todo."
    narrator "Ve cómo la policía llega, cómo examinan la escena, cómo hablan entre ellos."
    narrator "Obtiene información valiosa sobre cómo funciona la investigación policial."
    
    jump informar_costello

label preguntar_paquete:
    $ ajustar_estadistica("lealtad", -10)
    $ ajustar_estadistica("respeto", -5)

    c "La primera regla en esta familia es no hacer preguntas. Has fallado."
    c "Fuera de mi vista. Ahora."
    narrator "Expulsado de la habitación, Gian Marco se encuentra de nuevo en la calle, pero ahora con un enemigo poderoso."
    # La historia podría llevar a la rama de "gian_marco_solo" o a un final malo.
    jump gian_marco_solo

label huir_escena:
    $ ajustar_estadistica("karma", -10)
    $ ajustar_estadistica("lealtad", -20)
    narrator "Con el corazón en un puño, Gian Marco coge la bolsa de monedas y corre sin mirar atrás. Ha fallado en su primera misión y ha demostrado no ser de fiar."
    # El Fugitivo
    narrator "Gian Marco, con la guita del Turco en el bolsillo, no va a ver a Costello. Toma el bondi 152 hasta Constitución y de ahí un tren Roca hasta Lanús."
    narrator "Pero la culpa y el miedo son peores que cualquier mafioso. Ve un control de la cana en la estación y se da la vuelta, sudando frío."
    narrator "Duerme en una casa tomada de un amigo, pero a la mañana siguiente, los Genovese ya están preguntando por un pibe que vieron huir."
    narrator "Su foto, sacada de una cámara de seguridad de mala calidad, ya circula por los kioscos de diarios truchos de la villa. Es cuestión de tiempo. La fuga es solo una agonía prolongada."
    return

label informar_costello:
    $ ajustar_estadistica("lealtad", 20)
    $ ajustar_estadistica("respeto", 10)

    show gian_marco at right
    narrator "El estudio de Don Costello no estaba en una mansión al estilo siciliano, sino en un conventillo reciclado de San Telmo, con paredes de ladrillo a la vista y un patio interno con una parra centenaria."
    narrator "Costello dejó el libro de Borges que estaba hojeando sobre el escritorio de quebracho."

    hide gian_marco
    show don_costello at right
    c "¿Y por qué vos, pibe? Vos, que repartís panfletos de electrónica para la mueblería de mi sobrino en Once, terminás en un depósito de los Genovese en el Docke, a la hora justa para ver cómo le abren el paraguas a Salvatore. ¿Me vas a decir que fuiste por un choripán a la costanera y te equivocaste de puerta?"

    menu (timeout=10.0):
        "Decir la verdad sobre el Turco Ramón.":
            jump confesar_turco
        "Mentir y decir que pasaba por allí.":
            jump mentir_costello
        "Quedarse en silencio (Opción por defecto si se acaba el tiempo).":
            jump silencio_costello
        "Explicar que fue testigo de un asesinato.":
            jump explicar_asesinato

label explicar_asesinato:
    $ ajustar_estadistica("lealtad", 15)
    $ ajustar_estadistica("respeto", 8)
    $ ajustar_estadistica("astucia", 5)
    
    hide don_costello
    show gian_marco at right
    e "Don Costello, no fue solo el Turco Ramón. Cuando llegué al lugar, había un hombre muerto. Alguien lo mató delante de mí."
    
    hide gian_marco
    show don_costello at right
    c "¿Un muerto? ¿Quién era?"
    
    hide don_costello
    show gian_marco at right
    e "No lo sé. Era un hombre corpulento. Pero antes de que pudiera hacer nada, apareció otra persona y me dijo que no había visto nada."
    
    hide gian_marco
    show don_costello at right
    c "Los Genovese... están limpiando su casa. Ese hombre era Salvatore, su contador. Tenía información que no debía tener."
    c "Vos, pibe, tenés suerte de estar vivo. Y tenés suerte de que hayas venido a contarme esto."
    
    menu:
        "¿Qué significa eso?":
            jump preguntar_significado
        "¿Estoy en peligro?":
            jump preguntar_peligro
        "¿Qué debo hacer ahora?":
            jump preguntar_siguiente_paso

label preguntar_significado:
    $ ajustar_estadistica("astucia", 3)
    
    c "Significa que los Genovese están en guerra con nosotros. Y vos, sin querer, te metiste en el medio."
    c "Pero también significa que tenés información valiosa. Información que puede ayudarnos."
    
    jump preguntar_siguiente_paso

label preguntar_peligro:
    $ ajustar_estadistica("astucia", 2)
    
    c "¿En peligro? Pibe, si los Genovese te encuentran, te van a matar solo por estar ahí."
    c "Pero mientras estés con nosotros, estás protegido. Esa es la ventaja de la familia."
    
    jump preguntar_siguiente_paso

label preguntar_siguiente_paso:
    $ ajustar_estadistica("lealtad", 5)
    
    c "El siguiente paso es que te quedes con nosotros. Ya no podés volver a tu vida normal."
    c "Los Genovese te van a buscar. Y cuando te encuentren, no van a ser amables."
    
    menu:
        "Entiendo. Me quedo con la familia.":
            jump unirse_familia
        "¿Y mi madre? ¿Está en peligro?":
            jump preguntar_madre
        "¿Puedo ir a recoger mis cosas primero?":
            jump preguntar_recoger_cosas

label unirse_familia:
    $ ajustar_estadistica("lealtad", 10)
    $ ajustar_estadistica("respeto", 5)
    
    c "Bien. A partir de ahora, sos uno de nosotros."
    c "El Tano te va a mostrar dónde vas a vivir y te va a explicar las reglas."
    c "Y recordá: la familia lo es todo."
    
    jump primer_dia_trabajo

label preguntar_madre:
    $ ajustar_estadistica("karma", 3)
    
    c "Tu madre... sí, está en peligro. Los Genovese no tienen escrúpulos."
    c "Vamos a moverla a un lugar seguro. El Tano se encarga de eso."
    
    jump unirse_familia

label preguntar_recoger_cosas:
    $ ajustar_estadistica("astucia", 2)
    
    c "No, es muy peligroso. Los Genovese ya están vigilando tu casa."
    c "El Tano te va a conseguir ropa y todo lo que necesites."
    
    jump unirse_familia

label confesar_turco:
    $ renpy.sound.stop()
    hide don_costello
    show gian_marco at right
    e "Don Costello, la posta... fue el Turco Ramón. Me dijo que tenía un laburito fácil. Ir hasta allá, agarrar un paquete que me iban a dar y traerlo. 'Ni te gastes en abrirlo, pibe', me dijo. 'Es cosa de Don Salvatore'. Yo... necesitaba la guita, mi vieja... usted sabe."
    hide gian_marco
    show don_costello at right
    c "El Turco Ramón. Un canchero de café que se cree vivo. ¿Y el paquete?"
    hide don_costello
    show gian_marco at right
    narrator "Gian Marco, temblando, sacó el fajo de billetes del bolsillo de su buzo adidas falsificado y lo puso sobre el escritorio, al lado del libro."
    e "Era esto. Yo no lo toqué, Don. Se lo juro por mi madre."
    hide gian_marco
    show don_costello at right
    c "El Turco Ramón se va a tener que ir a vivir a La Salada. Vos, pibe, tenés un palo de amasar en la cabeza o un ángel de la guarda. Y hoy, me inclino por lo segundo. Agarrá esa guita."
    hide don_costello
    show gian_marco at right
    e "¿Señor?"
    hide gian_marco
    show don_costello at right
    c "¡Agarrala! Es tu regalo de bautismo. La primera y última vez que te paguen por otra cosa que no sea lealtad. Ahora, salí de acá. Andá a tu casa, no hables con nadie. Mañana a las ocho en punto vas a estar acá. Vas a empezar a laburar de verdad. Y vas a aprender por qué en esta ciudad, la única moneda que no se devalúa es la palabra."
    hide don_costello
    show gian_marco at right
    narrator "Gian Marco, aturdido, recogió el dinero. No había sido perdonado; había sido reclutado."
    
    # El Primer Día de Trabajo
    narrator "El olor a pasta frola y café con leche de la cocina de su madre era un mundo aparte. Gian Marco no había pegado un ojo. A las 7:59 AM, estaba parado frente al conventillo de San Telmo, con el corazón en la garganta. Ya no llevaba el buzo adidas; se había puesto una remera lo más planchada que pudo y un jean."
    
    define tano = Character("Tano Vittorio")

    # No sprite for tano yet
    hide gian_marco
    tano "El Patrón te espera. Caminá derecho."
    
    narrator "Lo recibió el 'Tano' Vittorio, el brazo derecho de Costello, un hombre con cara de no haber reído nunca y un fiambre (pistola) que se le marcaba bajo la camisa."
    narrator "Lo llevó no al estudio, sino a un garaje en el fondo del patio, donde un Ford Falcon verde oliva modelo 78, tan clásico como los tangos de Gardel, esperaba con el capó abierto. Don Costello, con un overall manchado de grasa, le tendió una llave inglesa."

    show don_costello at right
    c "Buen día, pibe. ¿Sabés algo de motores?"
    hide don_costello
    show gian_marco at right
    e "Eh... no, Don. Nada."
    hide gian_marco
    show don_costello at right
    c "Perfecto. Hoy vas a aprender. El Tano te va a explicar. Un hombre tiene que saber de dónde viene. Y nosotros venimos de los mecánicos, de los que arreglan problemas. No de los pitucos de Puerto Madero que se creen dueños de la ciudad por tener un departamentito con vista al río. Manos a la obra."

    narrator "El mensaje era claro: humildad, oficio, lealtad de barrio. No era un sicario aún; era un aprendiz."
    narrator "El castigo para el Turco Ramón fue rápido y ejemplar: al mediodía, llegó el rumor de que lo habían encontrado 'despistado' después de 'caerse' por las escaleras de la estación Constitución."
    narrator "Gian Marco entendió el precio de la traición y el valor de la protección de Costello. Su vida nueva, dura y gris, comenzaba ahí, oliendo a nafta y a miedo."
    hide don_costello
    return

label mentir_costello:
    $ renpy.sound.stop()
    $ ajustar_estadistica("lealtad", -20)
    $ ajustar_estadistica("respeto", -15)
    hide don_costello
    show gian_marco at right
    e "No... no sé, Don. Solo pasaba por ahí. Vi la puerta abierta y la curiosidad me pudo."
    hide gian_marco
    show don_costello at right
    c "..."
    c "Me tomás por un boludo, pibe. Y eso es peor que robarme. Llevátelo."
    narrator "Dos hombres te agarran por los brazos. No volverás a ver la luz del día."
    # Bad end
    hide don_costello
    return

label silencio_costello:
    $ renpy.sound.stop()
    $ ajustar_estadistica("lealtad", -15)
    $ ajustar_estadistica("respeto", -10)
    narrator "El silencio se hace espeso, pesado. Miras al suelo, incapaz de articular palabra."
    c "El miedo es para los débiles. Y yo no tengo tiempo para débiles."
    c "Andate. Y no vuelvas a cruzarte en mi camino."
    narrator "Te echan del estudio. Has perdido tu única oportunidad."
    # El Desterrado
    hide don_costello
    narrator "Gian Marco calla. No dice nada a nadie. Pero al otro día, el Tano Vittorio lo espera a la salida de su casa."
    tano "El Patrón sabe que estuviste ahí. Que callaste. Dice que un hombre que no elige un bando... sobra en el tablero. Tenés dos horas. *Tomá el buquebus a Colonia y no volvás nunca más. Si te veo again... ni te saludo."
    narrator "Le da un sobre con algo de guita. No es compasión, es desprecio. Gian Marco es un fantasma en vida, exiliado de su propia ciudad, sin nada y sin nadie."
    return

# Nueva sección: Primer día de trabajo
label primer_dia_trabajo:
    $ ajustar_estadistica("lealtad", 5)
    $ ajustar_estadistica("respeto", 3)
    
    narrator "El primer día de trabajo de Gian Marco en la familia Costello comenzó temprano."
    narrator "El Tano Vittorio lo llevó a un apartamento en el barrio de San Telmo, donde viviría mientras estuviera con la familia."
    
    scene bg_room
    
    tano "Acá vas a vivir. Es modesto, pero seguro."
    tano "Las reglas son simples: no hables con nadie sobre el trabajo, no traigas visitas, y siempre tenés que estar disponible cuando te llamemos."
    
    show gian_marco at right
    e "Entiendo. ¿Y cuál será mi trabajo exactamente?"
    
    tano "Por ahora, vas a ser un mensajero. Entregas paquetes, recoges dinero, mantienes la boca cerrada."
    tano "Si lo hacés bien, te damos trabajos más importantes. Si lo hacés mal..."
    
    menu:
        "¿Qué pasa si lo hago mal?":
            jump preguntar_consecuencias_trabajo
        "¿Cuándo empiezo?":
            jump empezar_trabajo_mensajero
        "¿Puedo ver a mi madre?":
            jump preguntar_ver_madre
        "¿Cuánto me van a pagar?":
            jump preguntar_pago_trabajo

label preguntar_pago_trabajo:
    $ ajustar_estadistica("astucia", 3)
    
    tano "El pago depende del trabajo. Los mensajes simples, 100 pesos por entrega."
    tano "Los trabajos más importantes, pueden llegar a 500 pesos."
    tano "Y si demostrás lealtad y eficiencia, te damos un porcentaje de los negocios."
    
    jump empezar_trabajo_mensajero

label preguntar_consecuencias_trabajo:
    $ ajustar_estadistica("astucia", 3)
    
    tano "Si lo hacés mal, dependiendo de qué tan mal, te damos otra oportunidad o te echamos."
    tano "Pero si traicionás a la familia... ahí sí que tenés problemas."
    
    jump empezar_trabajo_mensajero

label preguntar_ver_madre:
    $ ajustar_estadistica("karma", 2)
    
    tano "Tu madre está en un lugar seguro. Podés verla, pero solo con supervisión."
    tano "Es por su seguridad, no por desconfianza."
    
    jump empezar_trabajo_mensajero

label empezar_trabajo_mensajero:
    $ ajustar_estadistica("lealtad", 3)
    $ ajustar_estadistica("dinero", 200)
    
    tano "Perfecto. Empiezas mañana. Te doy 200 pesos para que te compres ropa decente."
    tano "A las 8 en punto, estás en el conventillo. No llegues tarde."
    
    narrator "Gian Marco pasó el resto del día organizando su nuevo hogar y pensando en su nueva vida."
    narrator "Mañana comenzaría su carrera en la familia Costello. Una vida llena de peligros, pero también de oportunidades."
    
    # Verificar si ha alcanzado la victoria
    $ verificar_victoria()
    
    return

# Nueva sección: Oportunidades de trabajo y crecimiento
label oportunidades_crecimiento:
    narrator "Con el tiempo, Gian Marco comienza a recibir trabajos más importantes y lucrativos."
    narrator "Su lealtad y eficiencia han sido reconocidas por Don Costello."
    
    scene bg_luxurious_room
    
    show don_costello at right
    
    c "Gian Marco, has demostrado ser un hombre de palabra. Es hora de darte responsabilidades más importantes."
    c "Tengo tres opciones para ti. Elige la que más te convenga."
    
    menu:
        "Manejar la distribución de mercancías (Más dinero, menos riesgo)":
            jump distribucion_mercancia
        "Cobrar deudas y protección (Más respeto, más peligro)":
            jump cobro_deudas
        "Negociar con otras familias (Más influencia, más diplomático)":
            jump negociacion_familias

label distribucion_mercancia:
    $ ajustar_estadistica("dinero", 800)
    $ ajustar_estadistica("lealtad", 8)
    $ ajustar_estadistica("astucia", 5)
    
    c "Excelente elección. La distribución es el corazón de nuestro negocio."
    c "Te doy 800 pesos por adelantado y un 10% de cada entrega exitosa."
    c "Pero recuerda: la mercancía debe llegar intacta y a tiempo."
    
    narrator "Gian Marco comienza a manejar la distribución de mercancías."
    narrator "Es un trabajo lucrativo que le permite acumular dinero rápidamente."
    
    jump verificar_progreso

label cobro_deudas:
    $ ajustar_estadistica("respeto", 15)
    $ ajustar_estadistica("lealtad", 10)
    $ ajustar_estadistica("salud", -10)
    $ ajustar_estadistica("dinero", 500)
    
    c "El cobro de deudas es un trabajo duro, pero te hará respetado en las calles."
    c "Te doy 500 pesos por adelantado y un 20% de cada deuda cobrada."
    c "Pero ten cuidado: algunos deudores son peligrosos."
    
    narrator "Gian Marco comienza a cobrar deudas para la familia."
    narrator "Es un trabajo peligroso, pero le gana respeto rápidamente en las calles."
    
    jump verificar_progreso

label negociacion_familias:
    $ ajustar_estadistica("influencia", 20)
    $ ajustar_estadistica("lealtad", 8)
    $ ajustar_estadistica("astucia", 10)
    $ ajustar_estadistica("dinero", 600)
    
    c "La diplomacia es un arte que pocos dominan. Te daré 600 pesos por adelantado."
    c "Tu trabajo será mantener la paz entre las familias y crear alianzas."
    c "Es menos peligroso, pero requiere mucha inteligencia."
    
    narrator "Gian Marco comienza a trabajar en la diplomacia entre familias."
    narrator "Es un trabajo que requiere astucia y le da mucha influencia."
    
    jump verificar_progreso

label verificar_progreso:
    $ verificar_victoria()
    
    narrator "Gian Marco ha avanzado en su carrera dentro de la familia Costello."
    narrator "Sus decisiones están moldeando su futuro en el mundo del crimen organizado."
    
    narrator "=== ESTADO ACTUAL ==="
    narrator "Escala: [obtener_escala_reputacion()]"
    narrator "Reputación: [calcular_reputacion_total()]"
    narrator "Dinero: $[dinero]"
    narrator "====================="
    
    menu:
        "Continuar con el trabajo actual":
            jump continuar_trabajo
        "Solicitar un trabajo diferente":
            jump solicitar_cambio
        "Preguntar sobre oportunidades de ascenso":
            jump preguntar_ascenso

label continuar_trabajo:
    $ ajustar_estadistica("lealtad", 3)
    $ ajustar_estadistica("dinero", 200)
    
    narrator "Gian Marco decide continuar con su trabajo actual."
    narrator "La consistencia y la lealtad son valoradas en la familia."
    
    return

label solicitar_cambio:
    $ ajustar_estadistica("astucia", 3)
    
    c "¿Un cambio? Depende de cómo hayas estado trabajando."
    c "Si has sido eficiente, podemos considerar un cambio."
    
    jump oportunidades_crecimiento

label preguntar_ascenso:
    $ ajustar_estadistica("astucia", 5)
    $ ajustar_estadistica("lealtad", 2)
    
    c "El ascenso viene con el tiempo y la lealtad demostrada."
    c "Pero si continúas así, pronto podrías ser un capo en tu propio territorio."
    
    narrator "Don Costello reconoce el potencial de Gian Marco."
    narrator "El ascenso es una posibilidad real si mantiene su lealtad."
    
    # Verificar si ha alcanzado la victoria
    $ verificar_victoria()
    
    # Registrar progreso
    $ registrar_dia_mafia()
    $ registrar_aliado()
    
    jump cierre_rama_lealtad

# Cierre de la rama de lealtad
label cierre_rama_lealtad:
    narrator "Gian Marco ha demostrado su valía en la familia Costello."
    narrator "Su lealtad y eficiencia han sido reconocidas."
    narrator "Esta rama de su historia ha llegado a su fin."
    
    jump cierre_positivo_rama

# Verificación de muerte por salud
label verificar_salud_lealtad:
    if salud <= 0:
        $ registrar_muerte()
    return