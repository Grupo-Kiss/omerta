# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:
define narrator = Character(None)
define e = Character("Gian Marco")
define f = Character("Figura Misteriosa")
define c = Character("Don Costello")
define h2 = Character("Hombre de Traje")
define fa = Character("El Flaco Ariel")
define db = Character("Dueño del bar")

# Define las estadísticas del jugador
default lealtad = 0
default respeto = 0
default karma = 0
default salud = 100
default astucia = 0


# El juego comienza aquí.

label start:

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" or "bg room.jpg" para que se muestre aquí.

    scene bg room

    # Presenta las líneas del diálogo.

    narrator "Las calles estrechas de Nápoles guardaban secretos tan antiguos como las piedras que las pavimentaban." 
    
    narrator "Entre sus callejones, donde el eco de los pasos se perdía entre los muros de piedra vieja, nacía la historia de Gian Marco Rossi, un joven cuyo destino estaba escrito mucho antes de que él mismo lo supiera"

    narrator "Gian Marco creció en las calles, donde la lealtad es una moneda más valiosa que el dinero."
    
    narrator "Desde joven aprendió que cada elección tiene un peso, y que algunas deudas se pagan con sangre."
    
    narrator "Ahora, una noche brumosa, una figura emerge de las sombras, presentándole una oferta que podría cambiar su vida para siempre."

    # Aquí deberías cambiar el fondo a una calle de noche.
    # Añade una imagen llamada "bg street night.png" a la carpeta "images".
    # scene bg street night

    # Aquí deberías mostrar la imagen del nuevo personaje.
    # Añade una imagen llamada "figure mysterious.png" a la carpeta "images".
    # show figure mysterious

    f "Gian Marco Rossi. Te he estado observando. Tienes talento, pero lo desperdicias en trabajos menores."

    f "Te ofrezco un lugar en mi familia. Lealtad, poder, respeto... todo lo que siempre has deseado."

    f "Pero la lealtad se demuestra. Y tu primera prueba de lealtad está al otro lado de esa puerta."

    menu:
        "Aceptar la oferta y entrar por la puerta.":
            jump aceptar_oferta
        "Rechazar la oferta y seguir su propio camino.":
            jump rechazar_oferta