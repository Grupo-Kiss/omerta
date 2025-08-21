# RAMA: RECHAZAR OFERTA
label rechazar_oferta:
    $ respeto += 10
    $ karma += 10
    $ salud -= 5

    e "Agradezco la oferta, pero prefiero forjar mi propio destino."

    f "Una elección valiente, pero estúpida."
    f "Nápoles es una ciudad pequeña, Gian Marco. Y acabas de hacerte un enemigo poderoso."
    f "Cuídate las espaldas. Nunca se sabe cuándo la suerte te abandona."

    # La figura desaparece.
    # hide figure mysterious

    narrator "La figura se desvaneció en las sombras, dejando a Gian Marco solo con sus palabras resonando en la noche."
    narrator "Ahora, no solo debía sobrevivir en las calles, sino también a la sombra de una amenaza que él mismo había provocado."

    jump gian_marco_solo

label gian_marco_solo:
    narrator "El camino en solitario no será fácil. Gian Marco aprieta los puños, la adrenalina de la confrontación todavía en sus venas."
    narrator "¿Cuál será su primer movimiento en una ciudad que de repente se ha vuelto mucho más peligrosa?"

    narrator "Para hacerse un nombre, necesita enviar un mensaje. Un acto que demuestre su audacia y su inteligencia."
    narrator "Recuerda haber oído hablar de un cargamento de licor de contrabando que pertenece a una de las familias menores, los Moretti. Robarles sería un golpe audaz y una forma de llamar la atención de los grandes jugadores."

    # Nueva escena: un distrito de almacenes por la noche
    # Añade la imagen "bg warehouse night.png" a la carpeta "images".
    # scene bg warehouse night

    narrator "Se dirige a los muelles, al almacén donde los Moretti guardan su mercancía."
    narrator "El lugar está vigilado, pero no por muchos hombres. Necesita un plan."

    menu:
        "Crear una distracción y entrar por la fuerza.":
            jump plan_fuerza
        "Buscar una forma sigilosa de entrar sin ser visto.":
            jump plan_sigilo

label plan_fuerza:
    $ respeto += 10
    $ salud -= 15
    narrator "Provoca un incendio en un contenedor de basura cercano. Mientras los guardias corren a apagarlo, Gian Marco fuerza la cerradura de una puerta lateral y se cuela dentro."
    narrator "El almacén está lleno de cajas de licor. Coge una caja, la más cara, y sale sin ser visto."
    narrator "Al día siguiente, el rumor del robo se extiende por los bajos fondos. Un solo hombre ha desafiado a los Moretti. El nombre de Gian Marco empieza a sonar."
    # La historia continúa aquí...
    return

label plan_sigilo:
    $ astucia += 15
    $ respeto += 5

    narrator "El bar no era de mala muerte, era un café notable de Boedo, de esos con mesas de mármol y azulejos españoles gastados por el tiempo. Olía a café torrado fuerte, a medialunas manteca recalentadas y a naftalina."
    narrator "En una de las mesas del fondo, cerca de una vieja vitrola, Gian Marco estudiaba el sobre."

    narrator "La dirección era un galpón en la Villa 21-24 de Barracas, un laberinto de pasillos donde ni la policía se metía. El objetivo: un camión con consolas de videojuegos que los Moretti usaban para lavar guita de las quinielas clandestinas."
    narrator "Necesitaba información. Necesitaba un 'hombre en el lugar'."

    narrator "Se acordó de 'El Flaco' Ariel, un excompañero de la facultad de Sociales que ahora era 'promotor cultural' en la villa. Marcó desde un teléfono público de cabina rota en la esquina de San Juan y Boedo."

    e "Flaco, te habla Gianni. Necesito un fierrero, uno bueno, de los que hacen cantar el motor con un alambre. Y un cartelero... que sepa pintar un desvío que parezca posta. ¿Vos me entendés, no?"

    fa "¡Gianni, loco! ¿Metido en jugar a los cowboys? Jajá... Dale, dejámelo a mí. Pero me debés una, hermano. Una grande. Te paso data por el canillita de mi hermana. ¡Ojo con la yanqui policía que anda pescando en el barro!"

    narrator "Colgó. El plan tomaba forma. No sería fuerza. Sería teatro. Un desvío falso, un mecánico que hiciera 'arrancar' el camión, y una ruta de escape por los pasillos."
    narrator "La mercancía se perdería en las mil cuevas del lugar, y los Moretti quedarían otra vez como idiotas."

    narrator "El dueño del bar, un tipo grande con delantal, le puso otra cortado en la mesa sin que lo pidiera."

    db "Te vi en el Crónica. O no eras vos. ¡Qué sé yo! Acá lo único que importa es que el café esté caliente."

    narrator "Era el primer reconocimiento anónimo. En Buenos Aires, eso valía más que un titular."

    # La historia continúa aquí...
    return
