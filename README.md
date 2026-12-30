# agents-playbook

Repositorio de investigación sobre cómo seis desarrolladores construyen software con agentes de IA. Cada publicación de X se guarda en un archivo Markdown. La guía práctica está en `index.html`.

Este repositorio pertenece a Mario Moreno ([initmario](https://github.com/initmario) en GitHub).

## Cuentas

| Desarrollador | Cuenta en X | Carpeta | Archivos |
| --- | --- | --- | ---: |
| Matt Pocock | [@mattpocockuk](https://x.com/mattpocockuk) | `posts/mattpocockuk/` | 412 |
| Theo | [@theo](https://x.com/theo) | `posts/theo/` | 1395 |
| Rasmic | [@Rasmic](https://x.com/Rasmic) | `posts/Rasmic/` | 163 |
| Lauren Tan | [@poteto](https://x.com/poteto) | `posts/poteto/` | 566 |
| Boris Cherny | [@bcherny](https://x.com/bcherny) | `posts/bcherny/` | 117 |
| Dex Horthy | [@dexhorthy](https://x.com/dexhorthy) | `posts/dexhorthy/` | 363 |

Total: 3016 archivos.

## Ventana de fechas

Del **2026-07-29** al **2026-12-29** (inclusive).

## Estructura

```text
README.md                 Qué es este repositorio
INDEX.md                  Tabla de publicaciones: Fecha | Autor | Tema | Archivo | Post
PROGRESO.md               Avance de la recolección por cuenta
HALLAZGOS.md              Hallazgos prácticos usados como punto de partida de la guía
index.html                Guía de una página: Cómo construir con agentes de IA
plan.html                 Plan de 30 días, generado desde plan-30-dias/
plan-30-dias/             Un archivo Markdown por día, más el índice
leer.html                 Lector UTF-8 de un post guardado
styles.css                Estilos de la guía
app.js                    Retos, navegación y bitácora local
favicon.svg               Icono de la guía
build_site.py             Genera index.html y comprueba que cada prompt citado exista en su post
build_plan.py             Genera plan.html y las páginas de cada día
workshop.py               Misiones, conexiones y simuladores propuestos
sources.py                Valida el mensaje exacto dentro del hilo
verify_site.py            Comprueba enlaces, lector y citas renderizadas
notes/propuesta-final.md  Decisiones de la segunda versión
posts/
  mattpocockuk/           Publicaciones de @mattpocockuk
  theo/                   Publicaciones de @theo
  Rasmic/                 Publicaciones de @Rasmic
  poteto/                 Publicaciones de @poteto
  bcherny/                Publicaciones de @bcherny
  dexhorthy/              Publicaciones de @dexhorthy
```

Cada publicación se guarda como `posts/<handle>/<YYYY-MM-DD>-<postid>.md`.

## Guía

El sitio se sirve como archivos estáticos desde la raíz de `main` en [buildwithagents.mariormz.com](https://buildwithagents.mariormz.com/). El HTML generado ya está en el repo. Vercel no requiere funciones, rutas especiales ni pasos de compilación. Conserva la carpeta `posts/` con las mayúsculas originales. El lector carga los Markdown por HTTP.

Para verlo en local, abre la raíz de este servidor en el navegador.

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Regenera y verifica antes de publicar con Python 3.10 o posterior.

```bash
python3 -B build_site.py
python3 -B build_plan.py
python3 -B verify_site.py
```

Los comentarios HTML que empiezan con `ilustracion:` describen los simuladores para el rediseño. Edita los generadores y los Markdown del plan para conservar esos comentarios al regenerar. La bitácora se almacena por proyecto y origen en el navegador. Para moverla entre dominios, descarga e importa el JSON desde el plan.
