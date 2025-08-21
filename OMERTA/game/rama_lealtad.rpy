# RAMA: ACEPTAR OFERTA
label aceptar_oferta:
    $ lealtad += 10
    $ respeto += 5
    $ karma -= 10

    e "Si el precio es la lealtad, estoy dispuesto a pagarlo."

    f "Bien dicho, muchacho. La lealtad lo es todo."
    f "Sígueme. Don Costello quiere conocerte."

    # Nueva escena: inside a luxurious room
    # Añade la imagen "bg luxurious room.png" a la carpeta "images".
    # scene bg luxurious room

    # Muestra la imagen de Don Costello.
    # Añade la imagen "don costello serious.png" a la carpeta "images".
    # show don costello serious

    narrator "Gian Marco entró en una habitación lujosamente decorada. Al fondo, sentado en un sillón de cuero, estaba Don Costello, el jefe de la familia."

    c "Así que este es el joven del que tanto hablas."
    c "Acércate, muchacho. Dicen que eres rápido y no haces preguntas."
    c "Tu primera tarea será entregar un paquete. Sin preguntas. ¿Entendido?"

    menu:
        "Asentir en silencio y coger el paquete.":
            jump primera_mision
        "Preguntar qué hay en el paquete.":
            jump preguntar_paquete

label primera_mision:
    $ lealtad += 5
    $ karma -= 5

    e "..."
    narrator "Gian Marco coge el paquete, pesado y envuelto en tela basta. Siente la mirada de Don Costello en su nuca."
    c "Tienes hasta el amanecer. Ve."

    # Nueva escena: un callejón oscuro
    # Añade la imagen "bg dark alley.png" a la carpeta "images".
    # scene bg dark alley

    narrator "La dirección lo lleva a un callejón oscuro y maloliente en los suburbios de Nápoles."
    narrator "Una puerta de metal oxidado es su destino. Llama dos veces, como le indicaron."
    narrator "La puerta se abre con un chirrido, y un hombre corpulento lo mira de arriba abajo."

    define h = Character("Hombre Corpulento")

    h "El paquete."

    narrator "Gian Marco se lo entrega. El hombre lo inspecciona y asiente."

    h "Espera aquí."

    narrator "El hombre desaparece dentro, dejando la puerta entreabierta. Gian Marco puede oír voces apagadas."
    narrator "De repente, un grito ahogado, seguido de un ruido sordo. Silencio."
    narrator "Antes de que pueda reaccionar, la puerta se abre de golpe. El hombre corpulento yace en el suelo, en un charco de sangre. Detrás de él, una figura con un sombrero de ala ancha lo mira fijamente."

    define s = Character("Sombra")

    s "Tú no has visto nada. ¿Entendido?"

    narrator "La figura le arroja una bolsa de monedas y desaparece por la parte trasera."
    narrator "Gian Marco está paralizado. Acaba de ser testigo de un asesinato. No sabe quién era la víctima, ni el asesino. Solo sabe que está metido en algo mucho más grande de lo que imaginaba."

    menu:
        "Coger el dinero y huir.":
            jump huir_escena
        "Informar a Don Costello de lo sucedido.":
            jump informar_costello

label preguntar_paquete:
    $ lealtad -= 10
    $ respeto -= 5

    c "La primera regla en esta familia es no hacer preguntas. Has fallado."
    c "Fuera de mi vista. Ahora."
    narrator "Expulsado de la habitación, Gian Marco se encuentra de nuevo en la calle, pero ahora con un enemigo poderoso."
    # La historia podría llevar a la rama de "gian_marco_solo" o a un final malo.
    jump gian_marco_solo

label huir_escena:
    $ karma -= 10
    $ lealtad -= 20
    narrator "Con el corazón en un puño, Gian Marco coge la bolsa de monedas y corre sin mirar atrás. Ha fallado en su primera misión y ha demostrado no ser de fiar."
    # La historia continúa aquí...
    return

label informar_costello:
    $ lealtad += 20
    $ respeto += 10

    narrator "El estudio de Don Costello no estaba en una mansión al estilo siciliano, sino en un conventillo reciclado de San Telmo, con paredes de ladrillo a la vista y un patio interno con una parra centenaria."
    narrator "Costello dejó el libro de Borges que estaba hojeando sobre el escritorio de quebracho."

    c "¿Y por qué vos, pibe? Vos, que repartís panfletos de electrónica para la mueblería de mi sobrino en Once, terminás en un depósito de los Genovese en el Docke, a la hora justa para ver cómo le abren el paraguas a Salvatore. ¿Me vas a decir que fuiste por un choripán a la costanera y te equivocaste de puerta?"

    menu (timeout=10.0):
        "Decir la verdad sobre el Turco Ramón.":
            jump confesar_turco
        "Mentir y decir que pasaba por allí.":
            jump mentir_costello
        "Quedarse en silencio (Opción por defecto si se acaba el tiempo).":
            jump silencio_costello

label confesar_turco:
    $ renpy.sound.stop()
    e "Don Costello, la posta... fue el Turco Ramón. Me dijo que tenía un laburito fácil. Ir hasta allá, agarrar un paquete que me iban a dar y traerlo. 'Ni te gastes en abrirlo, pibe', me dijo. 'Es cosa de Don Salvatore'. Yo... necesitaba la guita, mi vieja... usted sabe."
    c "El Turco Ramón. Un canchero de café que se cree vivo. ¿Y el paquete?"
    narrator "Gian Marco, temblando, sacó el fajo de billetes del bolsillo de su buzo adidas falsificado y lo puso sobre el escritorio, al lado del libro."
    e "Era esto. Yo no lo toqué, Don. Se lo juro por mi madre."
    c "El Turco Ramón se va a tener que ir a vivir a La Salada. Vos, pibe, tenés un palo de amasar en la cabeza o un ángel de la guarda. Y hoy, me inclino por lo segundo. Agarrá esa guita."
    e "¿Señor?"
    c "¡Agarrala! Es tu regalo de bautismo. La primera y última vez que te paguen por otra cosa que no sea lealtad. Ahora, salí de acá. Andá a tu casa, no hables con nadie. Mañana a las ocho en punto vas a estar acá. Vas a empezar a laburar de verdad. Y vas a aprender por qué en esta ciudad, la única moneda que no se devalúa es la palabra."
    narrator "Gian Marco, aturdido, recogió el dinero. No había sido perdonado; había sido reclutado."
    # La historia continúa aquí...
    return

label mentir_costello:
    $ renpy.sound.stop()
    $ lealtad -= 20
    $ respeto -= 15
    e "No... no sé, Don. Solo pasaba por ahí. Vi la puerta abierta y la curiosidad me pudo."
    c "..."
    c "Me tomás por un boludo, pibe. Y eso es peor que robarme. Llevátelo."
    narrator "Dos hombres te agarran por los brazos. No volverás a ver la luz del día."
    # Bad end
    return

label silencio_costello:
    $ renpy.sound.stop()
    $ lealtad -= 15
    $ respeto -= 10
    narrator "El silencio se hace espeso, pesado. Miras al suelo, incapaz de articular palabra."
    c "El miedo es para los débiles. Y yo no tengo tiempo para débiles."
    c "Andate. Y no vuelvas a cruzarte en mi camino."
    narrator "Te echan del estudio. Has perdido tu única oportunidad."
    # Another path, maybe leads to the 'solitario' branch? For now, it's an end.
    return