# Omertà

Novela visual de mafia en Godot 4. Cinco noches, varias decisiones y diez finales.

## Jugar en el navegador

La versión web se publica con GitHub Pages desde la carpeta `docs/`:

https://grupo-kiss.github.io/omerta/

Hay que abrirla por HTTP. El archivo `index.html` no funciona con doble clic.

## Jugar en local

1. Abrí el proyecto con Godot 4.3.
2. Ejecutá la escena principal.

Para probar el build web en tu máquina:

```bash
python3 -m http.server 18765 --directory docs
```

Después abrí http://127.0.0.1:18765/

## Exportar de nuevo

En Godot: **Project → Export → Web**. El preset escribe en `export/web/`. Para actualizar Pages, copiá esos archivos a `docs/` y hacé push a `main`.
