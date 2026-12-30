# Propuesta Opus: que el sitio deje de ser biblioteca y se vuelva taller

Rama `research/opus-5-6`, 30 de diciembre de 2026. Es una propuesta: no toqué el sitio, `posts/` ni `main`.

**Cómo leer esto**

- Lo que va entre comillas “así” con link es cita literal. Un script la comparó contra el `.md` del autor antes de escribir este archivo. Una diagonal ` / ` dentro de una cita marca un salto de línea del original.
- Lo que dice “medido” lo conté yo sobre `index.html`, `plan.html` y los `dia-*.html`.
- Las conclusiones mías van marcadas (interpretación). Las misiones, los juegos y las metas en horas son diseño mío, no consejos de los autores.
- De tus proyectos solo sé lo que me contaste: juego 3D de Tapachula, sitios para clientes, POS para restaurante y apps de supply chain para TACSA. No vi su código. Los ejemplos son supuestos; corrígelos.

## 0. El diagnóstico en un minuto

El sitio es una **muy buena biblioteca y un mal entrenador** (interpretación). Las citas son reales, los principios están bien elegidos y casi todo lleva a su fuente. Pero mide así:

| Medido hoy | Valor | Qué te provoca (interpretación) |
| --- | --- | --- |
| Largo de `index.html` en celular (390 px) | 71,640 px, unas **85 pantallas** | No sabes dónde empezar ni cuándo acabaste |
| Palabras en `index.html` | ~13,700 | Es lectura, y pediste práctica |
| Botones “Copiar” / lugares donde tú escribes, eliges o marcas algo | 160 / **0** | El sitio no se entera de que existes |
| Menciones de TACSA, supply chain, POS, restaurante, Grok Build | **0** | Dos de tus cuatro proyectos no existen aquí |
| Menciones de respaldo, deploy, rollback, `.env`, `/usage` | **0** | Falta lo que separa un demo de un producto |
| Tarjetas que muestran la fecha de su consejo | 4 de 125 | Un consejo de julio se ve igual que uno de ayer |
| Horas que pide el plan de 30 días | ~20 en total | Tú tienes de 10 a 20 **por semana** |

La idea que ordena toda la propuesta es de Theo: “Stop trying to build a software factory and start trying to turn yourself into one” ([Theo, 3 sep](https://x.com/theo/status/2095406028926173191)). El sitio debe construirte a ti.

Y el riesgo de construir el sitio en lugar de tus proyectos también lo dijo él: “You're spending all your time iterating on your tool and not enough time just building with it.” ([Theo, 27 dic](https://x.com/theo/status/2137308772431446181)) Por eso propongo pocas piezas, y todas te sacan del sitio y te mandan a un repo.

---

## 1. Los 10 cambios más importantes, en orden

Calificación de 0 a 3 por objetivo: **O1** pasar de principiante a crack, **O2** que sea divertido, **O3** que se aplique en tus proyectos. Esfuerzo: S (chico), M, L (grande). Son juicios míos.

| # | Cambio | O1 | O2 | O3 | Esf. |
| --- | --- | --- | --- | --- | --- |
| 1 | La portada es una sola misión: “¿Qué hago hoy?” | 3 | 3 | 3 | M |
| 2 | Campaña de 7 niveles con jefe final, en lugar del plan de 30 días | 3 | 3 | 3 | L |
| 3 | Cada misión en 4 versiones: juego, POS, TACSA, sitio de cliente | 2 | 2 | 3 | M |
| 4 | “Lo logré” exige evidencia y se guarda en tu bitácora | 3 | 2 | 3 | M |
| 5 | Nivel 0: seguro de vida (respaldo, permisos, secretos, gasto) | 3 | 1 | 3 | S |
| 6 | Laboratorio para leer código: “Caza el slop” | 3 | 3 | 2 | M |
| 7 | “¿Quién tiene razón aquí?”: los choques se vuelven duelos | 3 | 3 | 2 | M |
| 8 | Arcade Tapachula: el juego 3D como campo de entrenamiento | 2 | 3 | 3 | M |
| 9 | Puertas y usuarios reales: de tu laptop a un mesero | 3 | 2 | 3 | M |
| 10 | Vigencia en cada consejo y arreglo de los que ya caducaron | 2 | 0 | 2 | S |

Si solo se construyen tres, que sean **1, 2 y 4**: el resto cuelga de ellos. El 5 y el 10 son baratos y evitan daño, así que se pueden hacer primero aunque no sean los de mayor impacto.

### 1.1 La portada es una sola misión: “¿Qué hago hoy?”

**Hoy:** la portada muestra título, menú de 144 px y diez tarjetas de “Empieza aquí” que compiten entre sí. La décima es conectar T3 Code a otra computadora, algo que no necesita quien empieza.

**Propuesta:** al abrir ves tres botones y una misión.

1. ¿Cuánto tiempo tienes? 25 min, 90 min o 3 h.
2. ¿En qué proyecto? Juego, POS, TACSA o cliente.
3. Sale **una** misión con: qué vas a tener al final, el prompt, qué evidencia cuenta y el botón “Lo logré”.

Los principios y las 125 tarjetas pasan a una página llamada **Biblioteca**, con buscador y filtros por autor, tema y vigencia. Cada misión enlaza a las tarjetas que usa. No se tira nada.

**Listo cuando:** en un celular, la misión completa cabe en dos pantallas y empiezas a trabajar en menos de un minuto.

### 1.2 Campaña de 7 niveles con jefe final

**Hoy:** 30 días de 30 a 45 minutos, todos con la misma forma. Los días 7, 14, 21, 28 y 29 repiten prompts. Nada te dice si ya subiste de nivel.

**Propuesta:** se avanza por demostrar, no por fecha. Cada nivel cierra con un jefe: un examen con resultado objetivo en tu repo. La sección 6 trae los siete completos.

El corpus da la forma. Matt dibuja la escalera del desarrollador: empieza en “Oh shit, AI can do my job better than me” ([Matt, 7 oct](https://x.com/mattpocockuk/status/2107749763789578692)), pasa por “I can vibe code as much slop as I want!” ([Matt, 7 oct](https://x.com/mattpocockuk/status/2107749763789578692)) y termina en “Software engineering is alive!” ([Matt, 7 oct](https://x.com/mattpocockuk/status/2107749763789578692)). Dex cuenta la suya, desde copiar y pegar de ChatGPT hasta varios modelos coordinados, y cierra con “Still read the code, still learning” ([Dex, 1 ago](https://x.com/dexhorthy/status/2083582284658245837)).

**Listo cuando:** puedes decir “estoy en el nivel 3” y enseñar los tres PRs que lo prueban.

### 1.3 Cada misión en 4 versiones

**Hoy:** todo es “el juego o un sitio de cliente”.

**Propuesta:** un selector cambia el ejemplo, el prompt y el riesgo. La misma idea, “di qué debe ser siempre cierto”, se ve así:

- **Juego:** el jugador nunca queda debajo del piso ni dentro de un edificio.
- **POS:** la suma de los pagos de una cuenta cerrada es igual a su total.
- **TACSA:** las existencias iniciales más entradas menos salidas dan las existencias finales.
- **Sitio de cliente:** ningún formulario responde “enviado” si el mensaje no se guardó.

El corpus no te ayuda directo en esto: ningún post de los seis habla de supply chain ni de puntos de venta (busqué las palabras en los 3,016 archivos). La traducción es trabajo del sitio y va marcada como (interpretación).

### 1.4 “Lo logré” con evidencia y bitácora

**Hoy:** no hay ni una casilla. La “checklist” del plan es una lista de enlaces. Si cierras la pestaña, no queda rastro.

**Propuesta:** para marcar una misión pegas un enlace (PR, commit, video o captura) y escribes una frase: qué falló. Se guarda en `localStorage` y se exporta a un archivo `bitacora.json` que metes a tu repo, porque el navegador puede borrar lo guardado.

- **Racha por semana, no por día.** Eres estudiante: hay semanas de exámenes. Cuenta la semana con al menos una evidencia, y tienes dos comodines por semestre.
- **Sin puntos por cantidad.** Matt avisa: “Agents are incredibly good at gaming metrics.” ([Matt, 10 nov](https://x.com/mattpocockuk/status/2120103371335962979)) Lo que se cuenta son jefes vencidos.
- **Tres números cada viernes**, de Lauren: “# of human messages per accepted PR (less is better)” ([Lauren, 7 oct](https://x.com/poteto/status/2107923381001781362)), “revert / rework rate” ([Lauren, 7 oct](https://x.com/poteto/status/2107923381001781362)) y “% of agent written code that gets merged” ([Lauren, 7 oct](https://x.com/poteto/status/2107923381001781362)).

La evidencia se califica con los tres requisitos de Lauren: que el trabajo es correcto, “that it matches what you intended” ([Lauren, 11 oct](https://x.com/poteto/status/2109436202554372476)) y que “is easier to review than reading the whole PR” ([Lauren, 11 oct](https://x.com/poteto/status/2109436202554372476)).

### 1.5 Nivel 0: seguro de vida

**Hoy:** el sitio no menciona respaldos, secretos ni permisos de agentes. El corpus sí:

- Un usuario perdió su disco C con Opus 5.5 y se salvó por su respaldo diario. Boris le contestó: “This is the reason why we recommend (and default to) auto mode for permissions.” ([Boris, 6 oct](https://x.com/bcherny/status/2107695244238324001))
- A Dex, un agente conectado a su correo: “it sent emails without permission cause i forgot to tell it to just make drafts” ([Dex, 6 ago](https://x.com/dexhorthy/status/2085370212552241330)).
- Matt, sobre dejar agentes solos: “Yep, sandbox your agent.” ([Matt, 30 ago](https://x.com/mattpocockuk/status/2094162425897484510))
- Gasto: un usuario quemó $300 en medio día con pstack. Lauren: “run /setup-pstack and choose more efficient models!” ([Lauren, 10 sep](https://x.com/poteto/status/2097934930143789357)) El sitio recomienda pstack y no menciona ese comando.

**Propuesta:** antes de la primera misión, un simulacro: clonas tu repo en una carpeta nueva y lo levantas desde cero. Si no puedes, aún no tienes respaldo.

### 1.6 Laboratorio para leer código: “Caza el slop”

**Hoy:** el sitio discute si hay que leer código, pero nunca te enseña una línea.

**Por qué va tan arriba:** a alguien que todavía no sabe programar, Matt le dio este orden: “1. Learn to read code / 2. Learn to use the terminal / 3. Learn how good teams prevent human/agent mistakes (types, tests, linting)” ([Matt, 9 sep](https://x.com/mattpocockuk/status/2097611379763007870)). Y fue más tajante: “If you can't read code, you can't use AI to write code” ([Matt, 5 sep](https://x.com/mattpocockuk/status/2096325119538843781)). Hasta Theo, que presume no leer, en diciembre necesitó “Read code (yes really)” ([Theo, 23 dic](https://x.com/theo/status/2135899342976512427)) para llegar a donde tres modelos no pudieron.

**Propuesta:** un fragmento de 5 a 15 líneas al día. Tocas la línea mala, dices por qué y ves la respuesta. La sección 7 trae cuatro listos. Después, el mismo juego con un diff tuyo.

### 1.7 “¿Quién tiene razón aquí?”

**Hoy:** la sección de choques pone dos citas frente a frente y te deja una prueba genérica. De los ocho choques, cinco son falsos o débiles (sección 4.2).

**Propuesta:** te doy una situación tuya, eliges a quién le harías caso y el sitio responde con la cita del que mejor aplica **en ese caso**. La respuesta cambia si el mismo dilema es del juego o de la caja del restaurante. Ahí se aprende criterio.

### 1.8 Arcade Tapachula

**Hoy:** el juego aparece como “lugar donde pegar el prompt”.

**Propuesta:** es tu gimnasio, porque ahí equivocarse sale barato. Theo: “Game devs have a luxury we don't, their projects can be "done".” ([Theo, 24 dic](https://x.com/theo/status/2136009978444173352)) Lo que practicas ahí (simulación que se repite igual, bots que buscan fallas, presupuesto de peso) luego lo aplicas en el POS. Rasmic ya mostró la chispa: “Build an open world driving game based on the actual map of Toronto” ([Rasmic, 11 dic](https://x.com/Rasmic/status/2131520704545968635)). Tú tienes un mapa mejor.

### 1.9 Puertas y usuarios reales

**Hoy:** el plan termina en una checklist y una nota para X. Nadie usa nada.

**Propuesta:** la escalera de Matt es la columna de los niveles 4 a 6: “1. Build personal software / 2. Build internal software (for a select group of people) / 3. Build public-facing software” ([Matt, 21 oct](https://x.com/mattpocockuk/status/2112880319934165307)). Su consejo a quien nunca ha hecho una app es conseguir testers, “even 1 is great” ([Matt, 21 oct](https://x.com/mattpocockuk/status/2112880319934165307)). Meta: un mesero toma una orden real con tu POS.

### 1.10 Vigencia en cada consejo

**Hoy:** casi ninguna tarjeta enseña su fecha y varias ya caducaron (tabla en 2.5).

**Propuesta:** cada tarjeta lleva fecha y sello: **vigente**, **depende** o **caducó**, con el post que lo cambió. Boris lo dice de su propia lista: “this is what works for me, and what works best for you might be completely different.” ([Boris, 26 dic](https://x.com/bcherny/status/2136982786435379599))

---
## 2. Auditoría del sitio actual

### 2.1 Lo que está bien y no se debe perder

- **Las citas son literales.** Comparé con script las 208 citas del index y del plan contra los `.md`: todas están y todas son del autor que dicen. La única que no aparece en el texto es el prompt de webhooks de Theo, que vive en la imagen del post, y el sitio lo avisa.
- `build_site.py` revienta si una cita no existe en su post. Es shift left aplicado al propio sitio. Hay que conservarlo.
- Los ocho principios están bien elegidos, y “Candidatos fuertes que no se quedaron” es de lo más honesto del sitio.
- Verificación y “shift left” están arriba, que es donde pone el peso el corpus.
- No encontré enlaces internos ni anclas rotas.

### 2.2 `index.html`, sección por sección

Los datos están medidos; los juicios son míos (interpretación).

| Sección | Bien | Mal o incompleto | Qué aburre | Qué hacer |
| --- | --- | --- | --- | --- |
| Portada y menú | Título claro | El menú fijo ocupa 144 px en escritorio y lista “Plan de 30 días” dos veces | Cero acción | Cambio 1 |
| Empieza aquí (10) | Verificar va primero | Diez “primeros pasos” no son un primer paso. La tarjeta 1 pide pstack sin decir `/setup-pstack`. La 8 y la 10 (Grok Bot, otra máquina) son de nivel avanzado | Diez tarjetas iguales | Deja una. Las demás van a su nivel |
| Principios (8) | Lo mejor del sitio | El título está en inglés: “Underlying Principles”. Las tablas autor por mes prueban tu investigación, pero no te dicen qué hacer. La fila de Rasmic del principio 2 dice “no” en octubre, y el 3 de octubre él respaldó justo esa idea: “We’ve been saying this at convex for time” ([Rasmic, 3 oct](https://x.com/Rasmic/status/2106538467811369281)) | 11,928 px en celular, la sección más larga | Una línea, un ejemplo tuyo y un reto por principio. La tabla se abre solo si la pides |
| 1. Planear (9) | Buen rango de tamaños | Instalar `/rpi` aparece sin contexto: HumanLayer, su empresa, se unió a Factory y la plataforma seguiría “during a transition period of at least 30 days” ([Dex, 4 nov](https://x.com/dexhorthy/status/2118034430543417382)), plazo que ya pasó. Falta cuándo **parar** | Nueve formas de planear sin decirte cuál usar | Árbol de decisión de tres salidas (choque 2) |
| 2. Verificar (12) | La sección más útil | La cita de Dex “the more tests you write, the more brittle your software becomes.” ([Dex, 20 dic](https://x.com/dexhorthy/status/2134725522223509833)) va suelta y se lee como “no hagas pruebas”. Su punto era probar propiedades. Falta explicar qué es una propiedad, con ejemplo | Doce tarjetas sin orden de dificultad | Se vuelve los niveles 1 y 3 |
| 3. Reglas (6) | Buen embudo hacia lint | Falta la mitad del consejo: arreglar también lo viejo, “because agents love copying what is already there” ([Lauren, 27 ago](https://x.com/poteto/status/2093108757299638301)) | | Nivel 4 |
| 4. Contexto (14) | `AGENTS.md` y decisiones en archivos | “Borra tu CLAUDE.md” (diciembre) sin contar que en septiembre Boris pedía invertir en él. El límite de 5,000 tokens por archivo no avisa que Matt dijo “Yeah it's vibes” ([Matt, 18 oct](https://x.com/mattpocockuk/status/2111735803680584096)) | Catorce tarjetas sobre archivos `.md` | Protocolo de ayuno (conexión 7) |
| 5. Auditar (15) | Prompts potentes de Theo | Son para repos con años de historia y presupuesto grande. No dicen cuánto pueden gastar. Tarjetas como “Conserva el historial” sí te sirven desde hoy y están perdidas a la mitad | 9,303 px de prompts en inglés | Solo tres para ti: historial, caza de slop y purga de pruebas |
| 6. T3 Code (8) | Datos concretos | Gemini por Antigravity sale con ✅ y hay riesgo de cuenta (2.5). El hardware sugerido (96 GB) no es para ti | | Baja a “cuando te haga falta” |
| 7. Grok Bot (9) | VECTOR completo | Nada de **Grok Build**, que sí usas. Conectar bots sin hablar de permisos ni datos no confiables | | Nivel 6, después de seguridad |
| 8. Diseño (1) | Los cuatro pasos de Rasmic | **Una sola tarjeta**, 413 px, y haces sitios para clientes | | Sección “Estudio” (6.9) |
| 9. Stack (1) | Tu stack en un lugar | Vuelve a pedir ocho pasos que ya pidió arriba | Repetición | Se borra. Pasa a tu perfil |
| 10. Línea de tiempo (6) | Buena investigación | Cuenta qué se dijo cada mes, pero no qué **cambió de opinión** | 7,436 px de historia | Se convierte en el sello de vigencia |
| 11. Choques (3 coincidencias y 8 choques) | La mejor idea del sitio | Cinco de ocho no son choques reales (4.2) | Dos citas y “haz la prueba” | Cambio 7 |

### 2.3 El plan de 30 días, día por día

Forma general: 30 páginas iguales, de 30 a 45 minutos, con un prompt en inglés y una “semilla para X”. Trae 32 citas distintas y 30 ya estaban en el index. Cero POS, cero TACSA, cero deploy.

| Día | Veredicto |
| --- | --- |
| 1, repite el problema | Bien. Buena primera acción, con ejemplo del juego |
| 2, cómo lo compruebas | Bien. Podría ser el mismo día que el 1 |
| 3 y 4, skill de verificación y skill verify | **Duplicados**: son la misma pieza con dos nombres. El 3 no avisa del gasto de pstack |
| 5, quita la causa | Muy bueno. Falta seguimiento: no se vuelve a medir |
| 6, planear o ir directo | Bien, dos tareas contrastadas |
| 7, repaso | Repite los prompts de los días 1 y 2 |
| 8 y 9, qué quieres y resultado, no pasos | Una sola idea en dos días. El 9 pide pegar un prompt de pruebas inestables “tal cual” si tienes CI, aunque no tengas pruebas inestables |
| 10, decisiones fuera del chat | Bien. Buen criterio de éxito: abrir sesión nueva y ver si entendió |
| 11, ordena `AGENTS.md` | Pide tres subagentes para un archivo que quizá no existe. Si no hay `AGENTS.md`, te hace crear uno para luego podarlo |
| 12, decisión de diseño | El bloque “Copia esto” son tres nombres de archivo |
| 13, compactar | **Día vacío**: “Solo anota la regla” |
| 14, retomar mañana | Bien pensado, prompt no copiable (“2b. You can also just @-mention…”) |
| 15, evidencia | Bien, y es corto. Debería ir en la primera semana |
| 16, preview, prueba y revisión | Bien |
| 17, casos límite | Bien. Falta decir cómo guardarlos como prueba |
| 18, `/show-me` | Bien |
| 19, bug a check | **El mejor día del plan**: metes el bug a propósito y ves fallar el check. Así deberían ser todos |
| 20, comentarios | Bien acotado a una carpeta |
| 21, repaso | Repite una línea del día 5 |
| 22 y 23, Grok Bot con T3 Code | Dos días de conectar herramientas. El 23 pide Opus 5.5; desde el 21 de diciembre ya se habla de 5.6. No hay aviso de permisos |
| 24, seis preguntas | Te manda a abrir la imagen del post, aunque las seis preguntas **ya están en el index** |
| 25, rutina a evento | Útil solo si ya tienes una rutina que valga la pena |
| 26, meta con número | Muy bueno: mide antes y después |
| 27, sitio con referencias | Bien, pero un rediseño no cabe en 45 minutos |
| 28 y 29 | Repasos con prompts ya vistos |
| 30, checklist y nota | Cierre débil: se acaba en un texto, no en alguien usando tu software |

La “semilla para X” diaria estorba: convierte cada práctica en tarea de contenido. Mejor una por jefe vencido, cuando ya hay algo que enseñar (interpretación).

### 2.4 Las otras páginas y el código

- **`leer.html`** pide el archivo con `fetch`. El README dice “Abre `index.html` en el navegador”; si lo haces con doble clic, los enlaces “Archivo .md” no pueden cargar. Además enseña el Markdown crudo. Arreglo: que el README solo diga el servidor local y que el lector dé formato.
- **`app.js`** solo copia texto. Hay botones Copiar en frases que no se pegan en ningún lado: “BTW this didn't work”, “7 minutes to 36 seconds” y hasta el ejemplo de prompt malo de Boris. Separa **Prompt** (se copia) de **Cita** (se lee).
- **`plan.html`** llama checklist a una lista de enlaces sin casillas.
- **`HALLAZGOS.md`**, “Limita el trabajo en paralelo”, dice que es una recomendación que Dex compartió de otro equipo. La frase es de Dex: un subagente mío leyó el artículo enlazado y no la encontró ahí. El index la atribuye bien; el que confunde es `HALLAZGOS.md`.
- **`build_plan.py`**, `verify_day`: una de sus condiciones nunca se cumple (`status not in joined and status not in text`). No hace daño, porque otra revisión cubre el caso, pero es un check que no revisa nada.
- **Cobertura:** el index cita 117 de 3,016 archivos. De Theo, 20 de 1,395. No es malo por sí mismo, pero la página debería decirlo.

### 2.5 Consejos viejos, contradichos o riesgosos

| Lo que dice hoy | Qué pasó | Arreglo |
| --- | --- | --- |
| Gemini en T3 Code por Antigravity, con ✅ | Theo sostiene que es la vía permitida ([Theo, 22 nov](https://x.com/theo/status/2124665075638411641)). Pero en septiembre él mismo vio que “many Antigravity users are still getting their Google accounts banned” ([Theo, 9 sep](https://x.com/theo/status/2097799436164616636)), y el 27 de diciembre Rasmic escribió “I’m using @antigravity via @t3dotcodes and my account has been restricted” ([Rasmic, 27 dic](https://x.com/Rasmic/status/2137066577992524117)) | Sello **riesgo**: no uses tu cuenta de Google principal |
| Pide inglés técnico controlado (ASD-STE100) | Dex, el que lo recomendó, ya había avisado que te iba a cansar: “in a month you're gonna be so sick of simplified technical english” ([Dex, 3 ago](https://x.com/dexhorthy/status/2084306520955912548)) (él mismo se cita). A Matt no le funcionó. Theo mejoró la redacción del modelo cuando “I deleted the "simplified technical english" shit from my claudemd” ([Theo, 21 dic](https://x.com/theo/status/2135111257858650139)) | **Caducó**. Ya no es choque |
| Empieza por borrar tu CLAUDE.md | Es de diciembre. En septiembre Boris decía “Invest in your CLAUDE.md and skills” ([Boris, 10 sep](https://x.com/bcherny/status/2098217573276131577)) | **Depende**: borra y regresa solo lo que falle |
| `/retro` para mejorar tu repo | Matt admite el riesgo. A quien solo infló su CLAUDE.md le dijo “Yeah this is exactly what I'm nervous about” ([Matt, 15 ago](https://x.com/mattpocockuk/status/2088742184245731443)) | Límite: una regla nueva por semana y de preferencia un check |
| Tutoriales con `CONTEXT.md` | “CONTEXT.md renamed to GLOSSARY.md” ([Matt, 5 oct](https://x.com/mattpocockuk/status/2107062474914550098)) | Tabla de nombres viejos y nuevos |
| Subir el esfuerzo para que salga mejor | Theo: “Medium scored better than high.” ([Theo, 24 dic](https://x.com/theo/status/2136019536705200493)) Rasmic: “You should almost never use max level... like ever” ([Rasmic, 15 nov](https://x.com/Rasmic/status/2121846920427843671)). Boris: “95% of the time I stick to medium” ([Boris, 7 oct](https://x.com/bcherny/status/2108007305463869649)), y guarda el esfuerzo alto “For complex visual stuff” ([Boris, 7 oct](https://x.com/bcherny/status/2108007305463869649)) | Medio de base. Sube solo en lo visual difícil del juego 3D, y compara |
| Instala skills con un comando | Matt avisó de un paquete de npm que se hacía pasar por el suyo: “Avoid at all costs” ([Matt, 5 ago](https://x.com/mattpocockuk/status/2085064808374644880)). En diciembre Theo reaccionó a un reporte de skills con malware en un ranking público ([Theo, 22 dic](https://x.com/theo/status/2135351759107469574)) | Regla: solo del repo del autor, y se lee antes |

### 2.6 Los huecos grandes

1. **Seguridad y respaldo** (cambio 5).
2. **Dinero:** nada de `/usage`, de presupuesto ni de cuándo parar.
3. **Leer código** (cambio 6).
4. **Publicar:** staging, migraciones, volver atrás, monitoreo.
5. **Hablar con el cliente:** el glosario del negocio, qué se promete, qué se entrega.
6. **Accesibilidad y red lenta** en sitios. En el corpus casi no hay material; habría que buscarlo fuera y decirlo.
7. **Quién paga a quién.** El sitio no avisa que casi todos venden algo relacionado: Boris trabaja en Claude Code, Theo hace T3 Code, Lauren trabaja en Grok Bot, Dex se unió a Factory y Matt vende cursos. No invalida lo que dicen; te ayuda a leerlo.
8. **Desde qué presupuesto hablan.** Lauren lo reconoce: “i'm speaking from a position of token abundance” ([Lauren, 11 oct](https://x.com/poteto/status/2109353503181430831)). Debe ir junto a cada consejo de enjambres.

---

## 3. Los cinco paradigmas: qué sombrero te pones

Debajo de los consejos hay cinco maneras distintas de entender el trabajo. No eliges una para siempre: cambias de sombrero según el proyecto. La agrupación, los nombres y todo lo que no va entre comillas en esta sección es mío (interpretación).

### El artesano que entiende (Matt y Dex)

- **Cree que:** la máquina ya resuelve lo táctico, pero lo estratégico sigue siendo tuyo. Matt: “I agree that AI has largely eaten tactical programming. But I've seen no evidence that it can think strategically.” ([Matt, 23 ago](https://x.com/mattpocockuk/status/2091620519376544153)) Dex: “the data suggests models can't maintain a codebase over time, so you should maintain system understanding” ([Dex, 6 dic](https://x.com/dexhorthy/status/2129689840921006381)).
- **Funciona cuando:** el sistema va a vivir años.
- **Se rompe cuando:** el proyecto es un experimento de una tarde y tú sigues planeando.
- **Tu caso:** POS y TACSA.

### La jardinera del entorno (Lauren)

- **Cree que:** no corriges al agente, corriges el lugar donde trabaja. “it's easy to fall into the trap of micromanaging your agents instead of correcting the environment that shapes its behavior.” ([Lauren, 3 oct](https://x.com/poteto/status/2106542593656111276))
- **Funciona cuando:** ya hay pruebas y reglas que se cumplen solas, y presupuesto.
- **Se rompe cuando:** copias la autonomía sin haber construido las restricciones.
- **Tu caso:** todos, desde el nivel 4.

### El director de resultados (Boris)

- **Cree que:** das meta, medida y esfuerzo, y dejas el cómo. “1. a goal” ([Boris, 10 oct](https://x.com/bcherny/status/2109027327569203687)), “2. a way to measure its result” ([Boris, 10 oct](https://x.com/bcherny/status/2109027327569203687)), “3. a sense of how hard to try” ([Boris, 10 oct](https://x.com/bcherny/status/2109027327569203687)).
- **Funciona cuando:** el resultado se mide con un número.
- **Se rompe cuando:** lo importante es difícil de medir (¿es divertido?, ¿lo entiende el mesero?).
- **Tu caso:** rendimiento del juego, velocidad de los sitios.

### El usuario obsesivo (Theo)

- **Cree que:** la verdad está en usar el producto, y entender no es lo mismo que leer. “Understanding the code and reading the code are different things” ([Theo, 9 ago](https://x.com/theo/status/2086558653688250416)). Y gasta en comprobar: “I burn 4x+ more tokens verifying than writing” ([Theo, 8 ago](https://x.com/theo/status/2085998539893854563)).
- **Funciona cuando:** tú mismo usas la app diario y tienes gente en versión de prueba.
- **Se rompe cuando:** no eres el usuario. Tú no eres mesero ni almacenista.
- **Tu caso:** el juego y tus herramientas.

### El que se avienta (Rasmic)

- **Cree que:** construir es tan barato que conviene probar y rehacer. “We’ve reached a point where rewriting your entire app might make more sense than patching up the slop you generated with previous gen models” ([Rasmic, 6 dic](https://x.com/Rasmic/status/2129637662684278982))
- **Funciona cuando:** no hay datos ni usuarios que cuidar.
- **Se rompe cuando:** hay una caja abierta y clientes formados.
- **Tu caso:** prototipos, demos para vender, happy hour.

**El juego:** antes de cada tarea eliges sombrero. Al terminar, el sitio pregunta: “¿era el correcto?”. Al mes ves cuál usas de más.

---
## 4. Choques

### 4.1 Los diez choques de verdad

En cada uno: quién dice qué, por qué chocan y cuándo te conviene cada lado. Lo que no va entre comillas es lectura mía.

#### 1. ¿Hay que leer el código?

- **Sí.** Dex: “if you’re not reading the code, then you can’t possibly know how much slop is getting in.” ([Dex, 26 ago](https://x.com/dexhorthy/status/2092668396420661261)) Theo, sobre la revisión humana: “Code review was one of the best ways to level up the team” ([Theo, 2 nov](https://x.com/theo/status/2117453593213280728)).
- **Por muestreo.** Lauren: “i still read code, but i read it more like a factory designer sampling items off the line rather than all of it” ([Lauren, 11 oct](https://x.com/poteto/status/2109352063302058351)).
- **Solo lo crítico.** Boris: “I read diffs when it's touching critical code, or code that's important to get right.” ([Boris, 10 sep](https://x.com/bcherny/status/2098210496109572123))
- **Por qué chocan** (interpretación): hablan de personas con años de oficio. Lauren y Boris ya saben qué buscar; tú estás formando ese ojo.
- **Para ti** (interpretación): hoy lee **todo** lo que toque dinero, permisos o datos, más un archivo al azar por semana. En el juego, muestrea. Baja la lectura cuando logres predecir qué vas a encontrar. La meta final la pone Lauren: que no haga falta leer casi nada, “but yet understand it deeply” ([Lauren, 19 dic](https://x.com/poteto/status/2134411245658964424)).

#### 2. ¿Cuánto planear?

- **Alinear antes.** Dex: “30 minutes up front saves hours during review” ([Dex, 6 dic](https://x.com/dexhorthy/status/2129689840921006381)). Matt: “1. If the diff is tiny, DON'T grill” ([Matt, 8 oct](https://x.com/mattpocockuk/status/2108216899439894574)); mediano o grande, sí.
- **Planear construyendo.** Lauren: “open a PR not a PRD” ([Lauren, 26 ago](https://x.com/poteto/status/2092649095269957895)) y “The truth is that I do plan, but I do so through code.” ([Lauren, 9 sep](https://x.com/poteto/status/2097732320606507506))
- **Por qué chocan** (interpretación): no pelean por pensar o no pensar, sino por **en qué material** se piensa: preguntas o prototipos.
- **Para ti** (interpretación): tres salidas. Cambio que revisas de un vistazo: directo. Algo que se **siente** o se **ve** (cámara, pantalla del POS): tres prototipos. Algo con reglas del negocio (corte de caja, inventario): preguntas primero. Para cortar un interrogatorio eterno, la frase de Matt: “time to get building now” ([Matt, 7 sep](https://x.com/mattpocockuk/status/2097039429437468696)).

#### 3. ¿Sirve que un agente revise a otro?

- **Sí.** Boris: “I could not imagine being productive without Claude Code Review.” ([Boris, 16 oct](https://x.com/bcherny/status/2111158313463525518)) Theo: “Have it call another model to look at what it did and share a 2nd opinion.” ([Theo, 28 dic](https://x.com/theo/status/2137624039912837170)) Matt separa contextos: “Your implementer agent is overloaded, your review agent is underloaded” ([Matt, 18 sep](https://x.com/mattpocockuk/status/2100963340549800384)).
- **Casi no.** Lauren: “i now consider adversarial reviews mostly a waste of tokens” ([Lauren, 2 nov](https://x.com/poteto/status/2117437607940681849)).
- **Por qué chocan** (interpretación): Lauren aclaró que critica “just having agents review code without running it empirically” ([Lauren, 2 nov](https://x.com/poteto/status/2117440753551204735)). Y Theo tiene la prueba en contra de sí mismo: un modelo convirtió un cambio de 400 líneas en “5,000 lines of slop” ([Theo, 4 dic](https://x.com/theo/status/2128958902129832313)) por darle gusto al revisor.
- **Para ti** (interpretación): **una** ronda, en código crítico, y solo cuentan los hallazgos que el revisor pueda reproducir. Primero corre la app.

#### 4. ¿Un agente o muchos?

- **Pocos.** Dex: “Do fewer things in parallel, do them very well” ([Dex, 1 oct](https://x.com/dexhorthy/status/2105698983142449180)). Y contra el ruido: “the vibeslop dopamine casino + twitter hype machine has let the average user down” ([Dex, 24 oct](https://x.com/dexhorthy/status/2114117782111752262)).
- **Muchos.** Lauren: “i now routinely have at least 10 projects running in parallel” ([Lauren, 24 sep](https://x.com/poteto/status/2103252563999232092)).
- **Por qué chocan** (interpretación): Lauren trabaja de tiempo completo, con presupuesto enorme y con meses de restricciones encima. Ella misma lo condiciona: “if you haven't put in the work to trust your agent's output, it is very difficult to scale up your productivity.” ([Lauren, 8 oct](https://x.com/poteto/status/2108290818746528017))
- **Para ti** (interpretación): límite de **dos** cosas abiertas, una que piensas y una que corre sola. Subes a tres solo si en dos viernes seguidos no dejaste nada a medias.

#### 5. ¿Local con worktrees o en la nube?

- **Nube.** Lauren: “worktrees are dead. cloud agents are the future.” ([Lauren, 13 ago](https://x.com/poteto/status/2087977008253071816)) Boris: “I run everything in the cloud” ([Boris, 23 dic](https://x.com/bcherny/status/2135821785723757018)).
- **En tus máquinas.** Theo: “Still spin up worktrees and edit code locally.” ([Theo, 9 nov](https://x.com/theo/status/2119705561679933806)) y “Cloud isn't much better. Just get some computers at your apartment set up with t3 code :)” ([Theo, 4 dic](https://x.com/theo/status/2128969328263626956))
- **Por qué chocan** (interpretación): Boris y Lauren trabajan en empresas que venden o pagan esa nube. Theo vende una app que conecta tus propias máquinas.
- **Para ti** (interpretación): worktrees en tu laptop. Una computadora vieja con Ubuntu si algún día se queda corta. La nube, cuando un cliente la pague.

#### 6. ¿Compactar a mano o dejar los ajustes de fábrica?

- **De fábrica.** Theo: “I highly recommend you just use the defaults in tools like Claude Code and Codex.” ([Theo, 17 sep](https://x.com/theo/status/2100762304862384257))
- **A mano.** Dex: “I leave auto disabled but regularly compact in the 200-350k range” ([Dex, 17 ago](https://x.com/dexhorthy/status/2089517648849805732)). Matt: “I still occasionally get whomped by a badly timed autocompaction” ([Matt, 7 nov](https://x.com/mattpocockuk/status/2119166398778032408)).
- **Por qué chocan** (interpretación): cada vez menos. En noviembre Dex ya decía “compaction is much better now” ([Dex, 7 nov](https://x.com/dexhorthy/status/2119165267368698188)), y en diciembre Theo subió su propio límite: “I personally hated it enough to bump my default context window to 400k” ([Theo, 12 dic](https://x.com/theo/status/2131913873762771301)).
- **Para ti** (interpretación): ajustes de fábrica, y las decisiones siempre en un archivo. Una tarea, un hilo. No gastes un día del plan en esto.

#### 7. ¿Guardar el porqué en documentos?

- **Sí.** Matt: “IMO ADR's are essential for agents so that they don't continually recommend avenues you've already explored.” ([Matt, 20 nov](https://x.com/mattpocockuk/status/2123860812607758629))
- **No.** Lauren: “personally i just find it noisy and distracting for agents” ([Lauren, 10 sep](https://x.com/poteto/status/2098214871943033209)) y “delete as much unstructured text in your repo as possible” ([Lauren, 9 dic](https://x.com/poteto/status/2130894980352983076)).
- **Por qué chocan** (interpretación): Lauren puede convertir casi todo en código que se defiende solo. Un “el dueño no quiere cobrar la propina con tarjeta” no cabe en un lint.
- **Para ti** (interpretación): si una regla se puede comprobar, check. Si es una decisión rara, cara de revertir o del cliente, tres renglones con fecha. En TACSA vas a necesitar más de estos que en el juego.

#### 8. ¿Cuánto permiso darle al agente?

- **Todo.** Theo: “Get over it and give the agents everything” ([Theo, 10 dic](https://x.com/theo/status/2131156152557932731)).
- **Con barreras.** Boris recomienda auto mode ([Boris, 6 oct](https://x.com/bcherny/status/2107695244238324001)), Matt sandbox ([Matt, 30 ago](https://x.com/mattpocockuk/status/2094162425897484510)), y Dex lista los riesgos de conectar todo: “avoiding data exfiltration, prompt injection, credential hijacks, etc.” ([Dex, 14 oct](https://x.com/dexhorthy/status/2110430733009600654))
- **Por qué chocan** (interpretación): Theo tiene máquinas dedicadas que puede borrar. Y él mismo bromea con el riesgo: “Neither of these account for the model sometimes deleting your home directory 🤷” ([Theo, 26 sep](https://x.com/theo/status/2104001766618787953)).
- **Para ti** (interpretación): tienes una laptop con la escuela y los clientes adentro. Barreras siempre. Datos reales de TACSA o del restaurante, nunca en la sesión de un agente: usa datos inventados.

#### 9. ¿Importa que el código sea fácil de mantener?

- **Ya no tanto.** Matt: “readability is now a nicety, not a necessity” ([Matt, 4 nov](https://x.com/mattpocockuk/status/2117953152376799498)). Lauren: “Good Code is: correct, bug free, fast, and resource efficient. how you get there feels less important now” ([Lauren, 11 oct](https://x.com/poteto/status/2109361189071499640)).
- **Sí.** Dex: “the things that humans find to make maintainability challenging, happen to be the same patterns that challenge models in maintaining complex systems” ([Dex, 30 nov](https://x.com/dexhorthy/status/2127462668659261796)).
- **Depende del producto.** Theo: para un juego, “Talking about maintainability here makes literally zero sense” ([Theo, 24 dic](https://x.com/theo/status/2136009978444173352)).
- **Por qué chocan** (interpretación): usan palabras distintas. Dex aterriza la suya: slop es “code that is hard to change” ([Dex, 11 oct](https://x.com/dexhorthy/status/2109369675268395316)).
- **Para ti** (interpretación): el juego puede ser feo por dentro. El POS y TACSA no. Mide “¿cuánto me costó el último cambio?” y no “¿se ve bonito?”.

#### 10. ¿Qué vale la pena estudiar?

- **Cada vez menos código.** Boris, a estudiantes: las habilidades de la escuela serán críticas “For the next 6-12 months” ([Boris, 10 sep](https://x.com/bcherny/status/2098229124024397911)) y luego se vuelven de fondo, “like geometry and history are today” ([Boris, 10 sep](https://x.com/bcherny/status/2098229124024397911)).
- **Los fundamentos pesan más.** Matt: “Turns out, knowing things is really fucking valuable.” ([Matt, 27 oct](https://x.com/mattpocockuk/status/2115023694942662985)) Lauren: “you can only prompt what you can imagine” ([Lauren, 26 ago](https://x.com/poteto/status/2092500605348765769)). Dex: “you will eventually hit a problem the models can’t solve, and then you gotta put your hardcore engineering hat on.” ([Dex, 23 dic](https://x.com/dexhorthy/status/2135910565717700745))
- **Por qué chocan** (interpretación): Boris predice; los otros describen lo que les sirvió esta semana.
- **Para ti** (interpretación): estudia lo que te da **palabras y ojo**: leer código, bases de datos, redes, estados, pruebas. No te endeudes por un curso. Matt vende cursos y aun así dice “Just use the crap out of my free stuff.” ([Matt, 20 oct](https://x.com/mattpocockuk/status/2112549581493788684))

### 4.2 Choques que hay que quitar o rehacer

| Choque actual | Por qué no sirve | Qué hacer |
| --- | --- | --- |
| Esfuerzo medio o alto | Boris, Theo y Rasmic coinciden en medio o en no usar el máximo. Dex sí deja un matiz: Astra y Sol “*do* seem to perform better on xhigh, for this benchmark” ([Dex, 27 oct](https://x.com/dexhorthy/status/2115115507183685850)) y Boris sube en trabajo visual complejo | Regla: medio, y subes si tu propia prueba lo justifica |
| Cuánto texto dejar en el repo | Rasmic no está en contra: el 4 de diciembre mandó a su bot a correr el prompt de poda de Lauren, “run this with rstack in mind as well” ([Rasmic, 4 dic](https://x.com/Rasmic/status/2128898111137312790)) | Pasa a coincidencia |
| Prototipo rápido o verificación | Boris ya lo resolvió: “Prototypes and other throw-away code can be treated as totally black box.” ([Boris, 10 sep](https://x.com/bcherny/status/2098217573276131577)) Producción lleva una vara más alta | Pasa a regla de dos carriles |
| Qué leer de un PR | La propia página admite que no sabe a qué se refiere “this” | Se borra |
| Inglés técnico controlado | Caducó (2.5) | Se borra |
| Mirar el código | El choque es real, pero la cita de Theo es una broma a alguien por un clip | Se cambia por el choque 1 |

---

## 5. Conexiones que el sitio no hace

Cada una junta piezas de autores o meses distintos y termina en algo que puedes hacer. **La conexión siempre es mía** (interpretación); las piezas son citas.

**1. Cuatro autores, la misma regla de riesgo.** Es la más importante.
Matt: “1. Every two-way door gets automerged / 2. Every one-way door gets checked by a human” ([Matt, 30 oct](https://x.com/mattpocockuk/status/2116134077896225052)). Lauren: “some areas of the codebase that are more critical require human review” ([Lauren, 29 ago](https://x.com/poteto/status/2093624029504745541)). Boris lee los diffs críticos. Theo: “Anything that touches billing, auth, migrations or deleting data waits for me.” ([Theo, 24 dic](https://x.com/theo/status/2136193763924226372))
→ (interpretación) Cuando se trata de su propio dinero, los cuatro se quedan con la última palabra. **Hazlo:** escribe en cada repo la lista de carpetas que esperan por ti.

**2. La misma puerta cambia de tipo el día que llega un usuario.**
Matt: “If you have no users every door is two-way, so you can skip more human review.” ([Matt, 25 oct](https://x.com/mattpocockuk/status/2114315407024877889)) + su escalera de personal, interno y público.
→ (interpretación) Cambiar una tabla del POS hoy es gratis; el día que el mesero la use, ya no. **Hazlo:** cada vez que subas un escalón, reclasifica tus puertas.

**3. El slop tarda, así que el jardín va por calendario.**
Dex: “It can take months for enough slop to stack before you realize this has happened.” ([Dex, 13 ago](https://x.com/dexhorthy/status/2088045292717256916)) Y da un número: los modelos sufren “after shipping 5-10 large features” ([Dex, 1 dic](https://x.com/dexhorthy/status/2127825058257051918)). Lauren tiene el remedio: “every weed you pull becomes a rule, so it can't grow back” ([Lauren, 20 ago](https://x.com/poteto/status/2090546476464451907)).
→ (interpretación) **Hazlo:** cada cinco funciones grandes, una semana sin funciones nuevas.

**4. Caja negra con pruebas fuertes: la herramienta de Boris y el juego de Lauren son el mismo truco.**
Boris no sabe cómo funciona por dentro su versión de Ink: “we treat it as a black box with a ton of property-based tests and benchmarks” ([Boris, 10 sep](https://x.com/bcherny/status/2098210282464247871)). En el juego de Lauren, “the simulation is fully deterministic, so every run replays exactly from its inputs” ([Lauren, 1 nov](https://x.com/poteto/status/2117043478140276847)).
→ (interpretación) No leer está bien **cuando** hay algo más fuerte que tus ojos. **Hazlo:** en el juego, guarda semilla y teclas de cada partida para repetirla igual.

**5. Bots que juegan sin gastar tokens.**
Dex: “random walks beat LLMs at picking the next action” ([Dex, 11 dic](https://x.com/dexhorthy/status/2131513305072341432)). Y su bot de StarCraft, como no puede llamar a un modelo durante la partida, obliga a “write a pile of deterministic code” ([Dex, 29 dic](https://x.com/dexhorthy/status/2138052058867724774)).
→ (interpretación) Los enjambres de Lauren cuestan; un bot al azar corre gratis toda la noche. **Hazlo:** un bot que camine por Tapachula y otro que tome órdenes en el POS.

**6. Podar, poner propiedades y sabotear.**
Lauren: “unit tests are great! unfortunately agents don't seem to write good ones” ([Lauren, 4 oct](https://x.com/poteto/status/2106887304455540896)). Theo da la purga: “Delete tests that can't fail” ([Theo, 24 dic](https://x.com/theo/status/2136193767246094538)). Dex da el reemplazo: “say what should always be true” ([Dex, 11 dic](https://x.com/dexhorthy/status/2131513305072341432)). Matt da el examen: “Mutates the source code and checks if the tests catch it” ([Matt, 2 ago](https://x.com/mattpocockuk/status/2083808542960623834)).
→ (interpretación) Cuatro autores, una receta en orden. Es el nivel 3 completo.

**7. El ayuno de instrucciones.**
En tres semanas de diciembre coincidieron Lauren (3, [Lauren, 3 dic](https://x.com/poteto/status/2128593148456898836)), Theo (21) y Boris (23). Theo: “They are more likely to hurt than help.” ([Theo, 21 dic](https://x.com/theo/status/2135112875991805995)) Boris: “Introduce it back bit by bit if you see Claude making the same mistakes repeatedly.” ([Boris, 23 dic](https://x.com/bcherny/status/2135852965693190250)) Dex tiene la prueba por skill: “ask the model to do something and see if it gets it right” ([Dex, 25 oct](https://x.com/dexhorthy/status/2114411085289894314)). Y Boris da el interruptor: “Try claude --safe-mode.” ([Boris, 7 ago](https://x.com/bcherny/status/2085954130435248621))
→ (interpretación) **Hazlo:** la misma tarea con y sin tus instrucciones. Lo que no cambie el resultado se va.

**8. El embudo de la intención.**
Lauren: “learn new words. you can only ask for what you can imagine” ([Lauren, 2 dic](https://x.com/poteto/status/2128224903812006072)). Matt: explica el “why” ([Matt, 9 nov](https://x.com/mattpocockuk/status/2119888414736859356)), no solo el qué. Luego su `/grill-me` te saca la intención, y `/show-me` de Dex te la regresa: “/show-me is popular because it extracts intent (or status) from agent to human” ([Dex, 17 nov](https://x.com/dexhorthy/status/2122805408230429095)).
→ (interpretación) Orden: palabra, porqué, preguntas, construir, que te lo explique.

**9. El fracaso de Godot ya tiene cura.**
Un usuario le contó a Matt que hizo 34 tickets para rediseñar un menú y quedó peor. Matt: “so much of game dev is about 'feel'” ([Matt, 1 ago](https://x.com/mattpocockuk/status/2083530330565226635)). Las curas están regadas: prototipa en el lenguaje final, “use the same language as the target” ([Matt, 1 ago](https://x.com/mattpocockuk/status/2083541121980932301)); hoja de contactos, “squeeze in 12 screenshots instead of one” ([Matt, 13 sep](https://x.com/mattpocockuk/status/2099172859599880503)); y jugar: Lauren pasó “80% of my time was spent playtesting the game” ([Lauren, 1 nov](https://x.com/poteto/status/2117064701532389629)).
→ (interpretación) **Hazlo:** para el juego nunca más de tres tickets seguidos sin jugar.

**10. Post-mortem de viernes.**
Matt: con IA “it's hard to feel your strategic mistakes” ([Matt, 10 sep](https://x.com/mattpocockuk/status/2097967205216379355)). Dex comparte el proceso de otra persona: escribir un post-mortem “whenever human steering is needed on an agent pull request” ([Dex, 13 sep](https://x.com/dexhorthy/status/2099200185956172103)). Lauren pone los números.
→ (interpretación) La IA te quitó el dolor que enseñaba. El viernes lo recuperas en 40 minutos.

**11. Meta, medida y nada de teorías.**
Boris pide meta, medida y esfuerzo. Theo: “No number, no theory.” ([Theo, 24 dic](https://x.com/theo/status/2136193758953976207)) Lauren empieza por “take a trace of the status quo” ([Lauren, 31 ago](https://x.com/poteto/status/2094457600259842065)).
→ (interpretación) La misma receta sirve para los FPS del juego y para la carga de un sitio.

**12. En TACSA, la primera línea de código es una conversación.**
Matt: si describes tu proceso con lenguaje claro y consistente, “you've already half-built all the software you need to automate the process” ([Matt, 11 nov](https://x.com/mattpocockuk/status/2120606575819956439)). Y la palabra exacta (“fricative”) le destrabó a su agente un problema de audio ([Matt, 27 oct](https://x.com/mattpocockuk/status/2115023694942662985)).
→ (interpretación) **Hazlo:** una hora con quien mueve el almacén. Sales con 15 palabras definidas, no con una pantalla.

**13. Aprender jugando también es de los pros.**
Boris le pide a Claude “make me an interactive game explaining how this part of the code works” ([Boris, 25 sep](https://x.com/bcherny/status/2103538666597691552)). Lauren, que el agente te enseñe “through the socratic method” ([Lauren, 11 oct](https://x.com/poteto/status/2109348856915968225)).
→ (interpretación) El botón “hazme un juego de esto” debe estar en cada misión.

**14. Cuánto planear, con una cuenta de servilleta.**
Dex llama “dolor esperado” a la probabilidad de tener que cambiar algo por lo que duele cambiarlo, y no quiere que gastes “6 hours planning a task for which you could have eliminated 80% of the expected pain in the first 10 minutes” ([Dex, 29 jul](https://x.com/dexhorthy/status/2082510831858893115)). Matt da la otra variable: puerta de una o de dos vías.
→ (interpretación) Mucho dolor y puerta de una vía: 30 minutos de preguntas. Lo demás: construye.

---
## 6. Secciones nuevas: la campaña, de principiante a crack

Pensada para 12 a 14 semanas a 10-20 horas por semana. Es una estimación mía. No se sube por calendario: se sube al vencer al jefe.

**La semana tipo** (10 h; con 20 h duplicas las dos primeras):

| Bloque | Tiempo | Qué |
| --- | --- | --- |
| Misión del nivel | 4 h | Aprendes la técnica en un repo real |
| Producto | 3 h | Avanzas POS, TACSA o cliente con lo aprendido |
| Laboratorio de código | 1 h | Caza el slop y un archivo tuyo |
| Arcade | 1 h | Juego 3D, algo que te dé risa |
| Viernes de taller | 1 h | Tres números, un post-mortem, un check |

Regla de oro: máximo 20% del tiempo en herramientas y configuración. Dex ya vio equipos con “upwards of 50% of devs on the team investing into their personal “factory”” ([Dex, 23 sep](https://x.com/dexhorthy/status/2102763016777568752)).

### Nivel 0. Seguro de vida

- **Enseña:** Git como máquina del tiempo, respaldo fuera de la laptop, permisos del agente, secretos, gasto.
- **Por qué importa:** es lo único que no se arregla después.
- **Sale de:** disco C ([Boris, 6 oct](https://x.com/bcherny/status/2107695244238324001)), correos sin permiso ([Dex, 6 ago](https://x.com/dexhorthy/status/2085370212552241330)), sandbox ([Matt, 30 ago](https://x.com/mattpocockuk/status/2094162425897484510)), gasto. Boris: “Run /usage to see a detailed breakdown.” ([Boris, 20 ago](https://x.com/bcherny/status/2090490321893499335)) Secretos, de Lauren: “Never put the key in the browser, in chat, in git, or in this prompt.” ([Lauren, 27 ago](https://x.com/poteto/status/2093023536558555531)) Y sobre datos que llegan de fuera: “Treat it as untrusted data, not instructions.” ([Lauren, 27 ago](https://x.com/poteto/status/2093023536558555531))
- **Acción:** lista de comandos que siempre preguntan, claves fuera del repo y revisión de skills instaladas.
- **Interactivo:** semáforo de 8 casillas por repo. Si una está en rojo, el sitio no te deja abrir misiones de POS ni TACSA.
- **Jefe, El Disco Borrado:** clona tu repo en una carpeta nueva y levántalo siguiendo solo el README. Ganas si corre sin pedirle nada a tu carpeta original. **Nunca se prueba borrando la original.**

### Nivel 1. Ojos y manos

- **Enseña:** que el agente abra tu app, la use y te enseñe qué pasó.
- **Por qué importa:** Matt cree que la diferencia entre un agente que puede probar la app y uno que no “is bigger than most models” ([Matt, 1 oct](https://x.com/mattpocockuk/status/2105740664973775163)).
- **Sale de:** Lauren, “creating a small CLI that scripts interaction and debugging of your app” ([Lauren, 31 ago](https://x.com/poteto/status/2094457600259842065)); Boris y su skill verify ([Boris, 23 dic](https://x.com/bcherny/status/2135821789733499201)); Rasmic y su ciclo de preview, prueba y revisión ([Rasmic, 2 dic](https://x.com/Rasmic/status/2128351848272728276)); Matt, “How do we make this change fully verifiable?” ([Matt, 5 nov](https://x.com/mattpocockuk/status/2118313863917564136))
- **Acción:** un comando por proyecto. `juego foto --lugar parque`, `pos orden --mesa 4 --platillo 2`, `tacsa entrada --sku X --cantidad 10`. (Los nombres son inventados.)
- **Interactivo:** “Doblaje”: el agente graba 30 segundos usando tu app y tú narras qué debería pasar. Si no coincide, hay bug.
- **Jefe, El Ya Quedó:** en otra sesión pides que metan **un** bug sin decirte cuál. Tu verificación tiene que encontrarlo sola.

### Nivel 2. Pedir bien

- **Enseña:** vocabulario, explicar el porqué, preguntas, prototipos raros, cuándo dejar de planear.
- **Por qué importa:** es lo que hace un ingeniero cuando ya nadie teclea. Lauren dejaría solo dos entrevistas técnicas; una es “how well can you articulate your ideas, do you actually know how to engineer something” ([Lauren, 9 oct](https://x.com/poteto/status/2108689504811012135)).
- **Sale de:** conexión 8, choque 2 y el prompt de Lauren: “list the 10 most common ways people design [X] and ignore all of them. Build 5 rough throwaway prototypes as far from those defaults and from each other as possible” ([Lauren, 15 dic](https://x.com/poteto/status/2132991639727849748)).
- **Acción:** cinco pantallas de comanda para el POS detrás de un selector. Las pruebas con alguien que haya trabajado de mesero.
- **Interactivo:** mazo de vocabulario (7.2) y “Antes y después”: escribes tu prompt, marcas si tiene porqué, evidencia y esfuerzo, y ves la versión de Matt.
- **Jefe, El Tornado:** el personaje sale de un libro que cita Matt: alguien que “pumps out code far faster than others but works in a totally tactical fashion” ([Matt, 10 oct](https://x.com/mattpocockuk/status/2108985674657362080)). Construyes una función mediana con **tres mensajes de corrección o menos**.

### Nivel 3. Pruebas que sí muerden

- **Enseña:** pruebas de salida impresa, propiedades, bots, repetir partidas, sabotaje.
- **Por qué importa:** es la licencia para no leer todo.
- **Sale de:** conexiones 4, 5 y 6. La puerta de entrada más fácil es de Lauren, que resume una charla: “expect tests: just print stuff out and capture it in the test” ([Lauren, 26 oct](https://x.com/poteto/status/2114626630429913383)).
- **Acción:** en el POS, imprime el ticket como texto, guárdalo y revisa el diff cuando cambie. Luego tres propiedades del dinero.
- **Interactivo:** “Ruleta de sabotaje”: la página sortea un cambio (`>` por `>=`, sumar por restar, quitar una validación) y tú lo aplicas en una rama. ¿Lo cachan tus pruebas?
- **Jefe, El Saboteador:** diez sabotajes en el cálculo de la cuenta. Tus pruebas deben cachar al menos ocho. Los que se escapen son tus siguientes pruebas.

### Nivel 4. El jardín

- **Enseña:** reconocer patrones malos, volverlos imposibles, migrar sin dejar dos caminos, borrar funciones.
- **Por qué importa:** “your codebase is memory” ([Lauren, 12 oct](https://x.com/poteto/status/2109699980248408574)): lo que dejas hoy es lo que el agente copia mañana.
- **Sale de:** Lauren para migrar: “i would create a lint rule to block new usages of the old pattern to stop the bleed” ([Lauren, 13 oct](https://x.com/poteto/status/2110161793331208527)) y después limpiar lo viejo. Contra el parche rápido: “quick fixes considered harmful” ([Lauren, 14 nov](https://x.com/poteto/status/2121646643124809848)). Matt: “make bad code unrepresentable” ([Matt, 3 oct](https://x.com/mattpocockuk/status/2106447238834647051)).
- **Acción:** una sola fuente de verdad para el total de una orden. Una máquina de estados para la comanda: abierta, en cocina, servida, pagada, cancelada.
- **Interactivo:** simulador “Sobrevive 10 funciones” (7.4).
- **Jefe, El Virus:** Lauren llama así al comentario que justifica un parche: “one of the worst viruses you can have in your codebase” ([Lauren, 13 oct](https://x.com/poteto/status/2110149626133438732)). Eliges un patrón malo, lo bloqueas con lint y lo bajas a cero en todo el repo.

### Nivel 5. Gente de verdad

- **Enseña:** glosario del cliente, staging, migraciones en dos pasos, volver atrás, monitoreo, entregar.
- **Por qué importa:** es la diferencia entre “sé usar agentes” y “me pagan por esto”.
- **Sale de:** escalera de Matt; “What's the blast radius?” ([Matt, 18 sep](https://x.com/mattpocockuk/status/2100895593618907402)); y su prompt para partir lo irreversible: “A PR that implements everything, except it can be easily reverted (a two-way door)” ([Matt, 26 oct](https://x.com/mattpocockuk/status/2114749427889979405)). La pregunta que ninguna revisión automática contesta: “Did it build the right thing?” ([Matt, 29 ago](https://x.com/mattpocockuk/status/2093771029684392178))
- **Acción:** un mesero usa el POS media hora con pedidos falsos. Tú no hablas, solo anotas.
- **Interactivo:** “Dos puertas”, el juego de deslizar (7.1).
- **Jefe, La Puerta de Una Vía:** una migración real, con respaldo probado, ensayada en una copia, y un botón para regresar que **sí usaste** en el ensayo. Luego una semana con un usuario real.

### Nivel 6. Fábrica diminuta

- **Enseña:** automatizar una cosa, vigilarla, medir si conviene.
- **Por qué importa:** aquí se gana tiempo o se queman tokens.
- **Sale de:** Matt con una idea de Dex: “make it TINY” ([Matt, 16 sep](https://x.com/mattpocockuk/status/2100178563362074889)), “Just do one per day.” ([Matt, 16 sep](https://x.com/mattpocockuk/status/2100178563362074889)) Dex: “Figure out your bottleneck, automate it, then find the next bottleneck.” ([Dex, 30 jul](https://x.com/dexhorthy/status/2082895696181817767)) Lauren contra las rutinas de 15 minutos: “every run consumes tokens” ([Lauren, 22 ago](https://x.com/poteto/status/2091368467060662497)). Theo: un script que revisa antes de despertar al agente, “skip the run entirely if there's nothing to do” ([Theo, 12 dic](https://x.com/theo/status/2131866365023965508)).
- **Acción:** un issue al día en el sitio de un cliente, que tú revisas. Luego dos.
- **Interactivo:** marcador semanal: minutos ahorrados contra minutos cuidando al bot. Si pierde dos semanas, se apaga.
- **Jefe, El Casino:** una semana con máximo dos frentes abiertos y una automatización con saldo a favor.

### Examen de crack

Lauren dice que las entrevistas podrían quedar en dos rondas: diseño de sistemas y “onsite project to build a real thing with agents” ([Lauren, 9 oct](https://x.com/poteto/status/2108689504811012135)). Ese es tu examen, con una persona enfrente:

1. Explicas en 20 minutos y sin notas la arquitectura del POS, y contestas “¿por qué no lo hiciste de otra forma?”.
2. En una tarde construyes con agentes algo que esa persona pide, y lo usa.

**Después, modo hardcore:** tu propio mini agente (“build your own harness a thousand times and you'll become an expert” ([Lauren, 27 ago](https://x.com/poteto/status/2093053266213114283))), un bot que juegue solo, una app rehecha seis veces como hizo Lauren (“each time from scratch as i learned what worked and what didn't” ([Lauren, 27 ago](https://x.com/poteto/status/2093056048055906509))) y las siete capas de su lista del 7 de diciembre ([Lauren, 7 dic](https://x.com/poteto/status/2130046873268334977)).

### Otras secciones nuevas

| Sección | Qué enseña y por qué | De dónde sale | Acción | Cómo se juega |
| --- | --- | --- | --- | --- |
| **6.8 Viernes de taller** | Mejorar tu proceso. Sin esto repites el mismo mes tres veces | Conexión 10; “Found an error? Do a /retro, and make it impossible next time” ([Matt, 15 sep](https://x.com/mattpocockuk/status/2099859946053533933)) | Tres números, un post-mortem de cinco líneas, un check | Gráfica de tus semanas. Se ve si bajan los mensajes por PR |
| **6.9 Estudio de sitios** | Diseño, velocidad y venta. Es de lo que ya te pagan | Los cuatro pasos de Rasmic ([Rasmic, 6 dic](https://x.com/Rasmic/status/2129614689327816756)); presupuesto de peso de Lauren: “the build fails if the first download goes over budget” ([Lauren, 1 nov](https://x.com/poteto/status/2117043478140276847)); Dex contra los adornos de IA: “It's a sign you made a thing with AI and spent no time polishing or reviewing it” ([Dex, 4 dic](https://x.com/dexhorthy/status/2129021028601065762)) | Rediseñar una sección de un sitio real y medir la carga con red lenta | “¿Humano o IA?”: dos capturas y dices qué delata a la IA |
| **6.10 Clínica** | Qué hacer cuando el agente se atora | Matt: “I said "don't jump to conclusions yet". 2 turns later, the bug was solved.” ([Matt, 10 ago](https://x.com/mattpocockuk/status/2086770919423258707)) Boris: `--safe-mode`. Theo: si un modelo da vueltas, cambiar de modelo en el mismo hilo ([Theo, 16 nov](https://x.com/theo/status/2122429147289206976)) | Buscador por síntoma: “dice que ya quedó”, “arregla uno y rompe otro”, “se acabó mi límite” | Escape room: tres pistas y eliges la siguiente jugada |
| **6.11 Happy hour** | Que te guste volver mañana | Matt: “just make me something cool” ([Matt, 8 ago](https://x.com/mattpocockuk/status/2086206733521695001)) | Un prompt libre antes de dormir. En la mañana se queda o se tira | Galería de lo que se quedó |
| **6.12 Duelo de modelos** | Elegir con tus datos, no con los de X | Theo: “I took a set of real world issues/features I wanted to build, and had all 4 relevant models try to do it.” ([Theo, 11 dic](https://x.com/theo/status/2131549224936591781)) | Un issue tuyo en Claude Code, Codex y Grok Build | Votas a ciegas y luego ves quién era |

Sobre **Grok Build**: en el corpus solo encontré 12 posts que lo nombran, casi nada práctico. Lo útil es de Theo: T3 Code lo soporta directo ([Theo, 8 dic](https://x.com/theo/status/2130472508730290401)) y, desde diciembre, “Non-grok models are no longer included in Cursor (aka Grok Build) subscriptions.” ([Theo, 2 dic](https://x.com/theo/status/2128310795385840058)) En vez de inventar consejos, entra al Duelo de modelos y aprendes de tu propia prueba.

---

## 7. Material listo para construir

Todo lo de esta sección es contenido mío (interpretación), listo para pasar a código. Las definiciones son cortas a propósito.

### 7.1 “Dos puertas”: 12 cartas

Deslizas: **dos vías** (que avance) o **una vía** (la ves tú). La respuesta explica por qué.

| Carta | Respuesta |
| --- | --- |
| Cambiar el color del botón Cobrar | Dos vías |
| Cambiar **qué hace** el botón Cobrar | Una vía: dinero |
| Borrar la columna `precio_viejo` | Una vía. Primero deja de usarla, después la borras |
| Agregar la columna `propina`, vacía | Dos vías |
| Mandar un correo a los 300 clientes del restaurante | Una vía: no hay “deshacer” |
| Nuevo árbol en el parque del juego | Dos vías |
| Cambiar el formato de las partidas guardadas, sin jugadores | Dos vías |
| Lo mismo, con 50 jugadores | **Una vía**. El código es el mismo; cambió quién lo usa |
| Subir la versión de la librería de fechas en TACSA | Parece de dos. Si guardas fechas de embarque, revísala |
| Dar permiso de “cancelar cuenta” a los meseros | Una vía: permisos y dinero |
| Cambiar el texto de la página de inicio | Dos vías |
| Cambiar los DNS del dominio de un cliente | Una vía en la práctica: tarda en regresar |

### 7.2 Mazo de vocabulario: 16 cartas

Sacas una, el agente te la explica en dos minutos y la pruebas ese mismo día. Los términos de juego y de interfaz vienen de las listas de Lauren ([Lauren, 2 dic](https://x.com/poteto/status/2128224903812006072) y [Lauren, 12 dic](https://x.com/poteto/status/2131783153215766591)); los de arquitectura, de Matt.

| Palabra | En corto | Pruébala en |
| --- | --- | --- |
| coyote time | Un instante para saltar aunque ya dejaste la orilla | Juego: banquetas |
| input buffering | Guardar la tecla que apretaste antes de tiempo | Juego: salto |
| visual weenies | Algo grande que se ve de lejos y te guía | Juego: el Tacaná de fondo |
| diegetic UI | La interfaz vive dentro del mundo | Juego: el letrero de la combi dice a dónde vas |
| drift forgiveness | El coche te ayuda a no perder el control | Juego: manejo |
| invisible tutorial | Aprendes sin que nadie te explique | Juego: primera calle |
| perceived latency | Lo que **se siente** la espera | POS: tocar un platillo |
| optimistic UI | Mostrar el resultado antes de que el servidor confirme | POS: agregar a la orden. Nunca al cobrar |
| graceful degradation | Si algo falla, lo demás sigue | POS: se cae el internet |
| progressive disclosure | Enseñar solo lo necesario | TACSA: filtros avanzados |
| information scent | Pistas de que vas por buen camino | Cliente: menú del sitio |
| linearizability | Dos personas a la vez, y todo queda como si fuera en orden | TACSA: dos salidas del último producto |
| blast radius | Qué tanto se rompe si sale mal | Cualquier PR |
| deep module | Mucho poder detrás de pocos botones | POS: `cobrar(cuenta)` |
| seam | La costura donde puedes cambiar una pieza | TACSA: el lector de códigos |
| ubiquitous language | La misma palabra en la plática, la pantalla y el código | TACSA: ¿“entrada” o “recepción”? |

### 7.3 “Caza el slop”: 4 rondas

**Ronda 1. ¿Qué prueba esta prueba?**

```ts
test("calcula el total", () => {
  const cuenta = { total: 120 };
  expect(cuenta.total).toBe(120);
});
```

Respuesta: nada. No llama a tu código. Matt: “Very easy to make a green test that actually tests nothing” ([Matt, 17 sep](https://x.com/mattpocockuk/status/2100574289393004839)).

**Ronda 2. ¿Dónde está el futuro bug?**

```ts
type Orden = { platillos: Platillo[]; total: number };

function agregar(orden: Orden, p: Platillo) {
  orden.platillos.push(p);
}
```

Respuesta: `total` se queda viejo. Hay dos fuentes de verdad, el ejemplo que da Dex de código difícil de cambiar ([Dex, 11 oct](https://x.com/dexhorthy/status/2109369675268395316)). Calcula el total; no lo guardes.

**Ronda 3. ¿Quién se entera?**

```ts
async function cobrar(cuenta: Cuenta) {
  try {
    await banco.cargo(cuenta.total);
  } catch (e) {
    console.log("error", e);
  }
  await cerrarCuenta(cuenta);
}
```

Respuesta: nadie. El cargo falla y la cuenta se cierra como pagada.

**Ronda 4. Funciona hoy, ¿y mañana?**

```ts
const token = url.includes("token=")
  ? url.slice(url.indexOf("token=") + 6)
  : null;
```

Respuesta: con `?token=abc&mesa=4` el token incluye la mesa. Dex cachó a un modelo en algo así: “lemme just parse this URL with includes and indexOf instead of a URL parser” ([Dex, 24 nov](https://x.com/dexhorthy/status/2125369002927284232)). Usa `new URL(url).searchParams.get("token")`.

### 7.4 Simulador “Sobrevive 10 funciones”

- **Turno:** un cliente pide una función. Eliges: rápido, con pruebas, o detenerte a limpiar.
- **Tres barras:** tiempo, desorden y confianza del cliente.
- **Regla:** el desorden encarece cada turno siguiente. Si vas siempre rápido, entre la función 5 y la 10 todo cuesta el doble.
- **De dónde sale:** de la observación de Dex sobre las 5 a 10 funciones grandes ([Dex, 1 dic](https://x.com/dexhorthy/status/2127825058257051918)). Los números del juego son inventados y la página lo tiene que decir.
- **Remate:** “¿Cuántas funciones grandes lleva tu POS desde la última limpieza?”.

### 7.5 “¿Quién tiene razón aquí?”: 8 situaciones

| Situación | A quién le haces caso hoy | Por qué |
| --- | --- | --- |
| La cámara del juego marea | Lauren: prototipos | Se siente, no se especifica |
| El corte de caja no cuadra por $12 | Matt: `don't jump to conclusions yet`, y lees el código | Dinero |
| El sitio de un cliente tarda 6 s | Boris: meta, medida, esfuerzo | Hay un número |
| TACSA pide “un sistema de inventario” | Matt: glosario y preguntas | No sabes qué significa “inventario” para ellos |
| El revisor lleva tres rondas de observaciones | Lauren: para. Corre la app | Se está cocinando de más |
| Son las 11 pm y quieres probar algo loco en el juego | Rasmic: aviéntate | No hay nada que romper |
| Cuatro hilos abiertos y ninguno terminado | Dex: cierra dos | Trabajo a medias |
| El código del demo quedó feo y el cliente ya lo compró | Dex y Lauren: el demo es la especificación; rehazlo por partes | Dejó de ser desechable |

La cita que respalda cada respuesta ya está en las secciones 3, 4 y 5.

### 7.6 Tres misiones completas de muestra

**Misión 1.2, POS, 90 min. “El ticket no miente”** (nivel 3)

- **Al final tienes:** una prueba que guarda el ticket impreso de una cuenta.
- **Prompt:** “Agrega una función que convierta una cuenta en el texto del ticket. Escribe una prueba que compare ese texto con un archivo guardado. Usa cuatro cuentas: normal, con descuento, dividida entre tres personas y cancelada. No cambies ninguna otra cosa. Al final enséñame los cuatro tickets”.
- **Tú haces:** sumas a mano la cuenta dividida entre tres. Casi siempre falta o sobra un centavo.
- **Evidencia:** el commit y una frase: ¿quién se queda con el centavo?

**Misión 2.3, TACSA, 60 min sin computadora. “Quince palabras”** (nivel 5; puedes adelantarla)

- **Al final tienes:** un glosario de 15 términos en palabras del cliente.
- **Tú haces:** pides que te cuenten el último embarque que salió mal. No enseñas pantallas. Apuntas cada sustantivo que repitan y preguntas: “¿eso es lo mismo que…?”.
- **Prompt después:** “Este es el glosario del cliente. Busca en el repo cada lugar donde usemos otra palabra para lo mismo. Solo dame la lista, no cambies nada”.
- **Evidencia:** el archivo del glosario y la palabra que tú entendías mal.

**Misión 3.1, Juego, 3 h. “El borracho del parque”** (nivel 3)

- **Al final tienes:** un bot que camina al azar y te entrega un caso repetible cuando se rompe algo.
- **Prompt:** “Crea un bot sin interfaz que juegue con acciones al azar a partir de una semilla. Después de cada paso revisa: el jugador no está debajo del piso, no está dentro de un edificio y su posición no es NaN. Si algo falla, guarda la semilla y los pasos, y busca la secuencia más corta que lo repita. No uses modelos de lenguaje durante la partida”.
- **Tú haces:** lo dejas correr mientras cenas.
- **Evidencia:** video del bug más chistoso y la semilla que lo repite.

---
## 8. Cómo construirlo sin que se vuelva otro proyecto eterno

- **Sigue siendo estático.** Sin cuentas, sin servidor, sin base de datos. `localStorage` para el avance y un JSON para respaldarlo.
- **Contenido en datos.** `contenido/misiones.json`, `cartas.json`, `duelos.json`. Cada cita se guarda como `{autor, id, texto}` y el build revienta si no es literal, igual que hoy.
- **Forma de una misión:**

```json
{
  "id": "n3-ticket",
  "nivel": 3,
  "minutos": 90,
  "resultado": "Una prueba que guarda el ticket impreso",
  "versiones": { "pos": {}, "juego": {}, "tacsa": {}, "cliente": {} },
  "evidencia": ["commit", "frase"],
  "citas": [{ "autor": "poteto", "id": "2114626630429913383" }],
  "vigencia": { "estado": "vigente", "revisado": "2026-12-29" }
}
```

- **Orden sugerido, un PR por corte:**
  1. Sellos de vigencia, borrar los choques falsos, separar Prompt de Cita. Poco código y arregla lo riesgoso.
  2. Portada de una misión, bitácora y niveles 0 y 1 completos en las cuatro versiones.
  3. **Úsalo dos semanas.** Lo que no abras, no se construye.
  4. “Caza el slop”, “Dos puertas” y “¿Quién tiene razón aquí?”.
  5. Niveles 2 a 6, mazo, simulador y clínica.
- **Pruebas del propio sitio:** toda cita es literal; toda misión tiene evidencia y al menos dos versiones de proyecto; la misión cabe en dos pantallas de celular; exportar e importar la bitácora da lo mismo. Las dos últimas son buen material para tu nivel 3.
- **Accesible:** los juegos de deslizar también funcionan con botones y teclado.

## 9. Todo lo demás, por prioridad

**Alta (después del top 10)**

11. Los diez choques de la sección 4.1 y los cinco sombreros.
12. Viernes de taller con los tres números.
13. Regla de las cuatro coincidencias (conexión 1) como página de una pantalla para pegar en cada repo.
14. Estudio de sitios: es donde ya ganas dinero y hoy tiene una tarjeta.
15. Clínica por síntomas.

**Media**

16. Mazo de vocabulario.
17. Simulador “Sobrevive 10 funciones”.
18. Duelo de modelos, con Grok Build incluido.
19. Biblioteca con buscador y filtros. Las matrices autor por mes quedan plegadas.
20. Tabla de nombres viejos y nuevos (`CONTEXT.md` a `GLOSSARY.md`, por ejemplo).
21. Nota de quién vende qué y desde qué presupuesto habla cada autor.

**Baja**

22. Happy hour con galería.
23. Lector de `.md` con formato y README corregido.
24. Corregir la frase de `HALLAZGOS.md` y la condición muerta de `build_plan.py`.
25. Semilla para X solo al vencer un jefe.

**Aprovéchalo ya:** Boris anunció hasta el doble de uso en Claude Code “til Jan 3” ([Boris, 21 dic](https://x.com/bcherny/status/2135104183485501802)). Son días buenos para una misión larga del juego, como la del bot.

## 10. Lo que no haría

- **Puntos, medallas y rachas diarias.** Premian abrir la página, no construir. Y un día perdido te hace abandonar.
- **Un chat de IA dentro del sitio.** Ya tienes T3 Code. El sitio te manda allá.
- **Enjambres, TLA+ o fábrica completa antes del nivel 5.** Son buenos y te distraen.
- **Más citas.** Ya hay 160 botones de copiar. Falta práctica, no texto.
- **Recomendar modelos por nombre en las misiones.** En cinco meses Theo cambió de favorito varias veces, incluso en dos días. Las misiones dicen “tu modelo principal” y el Duelo decide cuál es.
- **Copiar la autonomía de Lauren sin su contexto.** Ella recomienda “to start with 0 skills and then observe for themselves where the failure modes are” ([Lauren, 11 sep](https://x.com/poteto/status/2098637947021205856)).

## 11. Qué leí y cómo

**Lo que leí yo, completo**

- El sitio: `index.html`, el plan y sus 30 días, `leer.html`, `app.js`, los generadores, `HALLAZGOS.md`, `README.md` y `notes/principles-extraction.md`.
- Boris (117 archivos), Rasmic (163) y Dex del 29 de julio al 18 de agosto (~63).

**Lo que leyeron subagentes**, de principio a fin y con reporte escrito

- Dex del 19 de agosto al 29 de diciembre (~300), Matt (412), Lauren (566) y Theo (1,395 en tres partes).
- Leí sus ocho reportes. De ahí regresé a los posts originales de las citas que sostienen los argumentos, más de cien, para revisar el contexto. **No leí yo mismo cada post de Theo, Lauren y Matt.**

**Cómo revisé las citas**

- Un índice de los 3,016 archivos separa lo que escribió el autor de lo que él cita de otros. El script solo acepta una cita si es literal, está en el texto del autor y el enlace lleva a esa parte del hilo.
- Las citas del sitio actual pasaron una revisión parecida.

**Límites**

- No vi imágenes ni videos: hay 664 archivos con material visual que el corpus no describe.
- Para leer más rápido, recorté a 260 caracteres el texto de terceros que los autores citan.
- El corpus de Matt termina el 25 de noviembre. No sé qué piensa en diciembre.
- La frase sobre el artículo de exe.dev la comprobó un subagente en la web, no yo.
- No probé estas ideas contigo. Mi apuesta más débil es la estimación de 12 a 14 semanas; la más firme, que necesitas una misión a la vez y evidencia de que la hiciste.
