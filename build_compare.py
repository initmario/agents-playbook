"""Build the temporary branch preview using the guide's two real simulations."""
from illustrations import ART, simulator

(ART.parent / "compare.html").write_text(f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Prueba las prácticas · Cómo construir con agentes de IA</title>
  <script src="theme.js"></script>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="simulators.css">
  <script defer src="simulators.js"></script>
</head>
<body class="tryout">
  <header class="wrap theme-bar">
    <h1><img src="favicon.svg" width="27" height="30" alt="">Cómo construir con agentes de IA</h1>
    <div class="theme-picker"></div>
  </header>
  <main class="wrap">
    <section><h2>Empieza aquí</h2>{simulator("empieza")}</section>
    <section><h2>Verificar el trabajo</h2>{simulator("verificar")}</section>
  </main>
</body>
</html>
""", encoding="utf-8")
