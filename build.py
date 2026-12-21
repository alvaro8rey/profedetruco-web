HEAD = '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#16402b"><title>%s</title><link rel="icon" href="img/icon.png"><link rel="stylesheet" href="style.css"></head><body>'
NAV = '<header><nav><a class="brand" href="index.html"><img src="img/icon.png" alt="">Profe de Truco</a><a href="soporte.html">Soporte</a><a href="privacidad.html">Privacidad</a></nav></header>'
FOOT = '<footer><img src="img/swords_01.png" alt=""><img src="img/clubs_01.png" alt=""><br>© 2026 Profe de Truco · <a href="soporte.html">Soporte</a> · <a href="privacidad.html">Privacidad</a><br><small>Cartas: baraja española de Basquetteur (Wikimedia Commons), vectorizada por gjenkins20, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>. Convertidas a imagen y redimensionadas.</small></footer></body></html>'


def page(name, title, body):
    open(name, "w").write(HEAD % title + NAV + '<div class="wrap">' + body + '</div>' + FOOT)


def head(t, sub=""):
    return ('<div class="pagehead"><div class="mini"><img src="img/swords_01.png" alt=""><img src="img/clubs_01.png" alt=""></div><h1>%s</h1></div>%s' % (t, sub))


page("index.html", "Profe de Truco · Aprende y juega al truco", """<section class="hero"><img class="icon" src="img/icon.png" alt="Icono de Profe de Truco"><h1>Profe de Truco</h1>
<p class="lead">Aprende, entrena y juega al truco en tu iPhone. Del primer reparto a cantar flor con aplomo.</p>
<div class="fan"><img src="img/coins_07.png" alt="Siete de oros"><img src="img/swords_07.png" alt="Siete de espadas"><img src="img/swords_01.png" alt="Ancho de espadas"><img src="img/clubs_01.png" alt="Ancho de bastos"><img src="img/cups_10.png" alt="Sota de copas"></div></section>
<div class="grid">
<div class="card"><h3>📖 Aprender</h3><p>Un curso de 21 capítulos: la baraja, la jerarquía de cartas, envido, flor, señas, parejas y juego a seis.</p></div>
<div class="card"><h3>🎯 Entrenar</h3><p>Ejercicios y cuestionarios para practicar el tanteo, el envido y qué carta gana.</p></div>
<div class="card"><h3>💡 Asesor</h3><p>Dile tu mano y te sugiere qué cantar y qué jugar, con la razón explicada.</p></div>
<div class="card"><h3>▶️ Jugar</h3><p>Partidas contra la máquina: 1 contra 1, en parejas con señas y 3 contra 3 con pica-pica.</p></div></div>
<h2>Pensada para jugar tranquilo</h2><ul><li>Funciona sin conexión.</li><li>Sin cuentas, sin anuncios y sin rastreadores.</li><li>Todo tu progreso se queda en tu dispositivo.</li></ul>
<div class="btns"><a class="btn" href="soporte.html">Soporte</a><a class="btn alt" href="privacidad.html">Política de privacidad</a></div>""")

page("privacidad.html", "Política de privacidad · Profe de Truco", head("Política de privacidad", '<p class="meta">Última actualización: 21 de diciembre de 2026</p>') + """
<div class="card"><b>En resumen:</b> Profe de Truco no recoge, almacena en servidores ni comparte ningún dato personal.</div>
<h2>Datos que guarda la app</h2><p>Tu progreso en el curso, los resultados de los ejercicios, el historial de partidas y tus ajustes se guardan únicamente en tu dispositivo. No salen de él y no los recibimos.</p>
<h2>Lo que no hacemos</h2><ul><li>No hay cuentas ni registro.</li><li>No usamos analíticas, publicidad ni rastreadores.</li><li>No usamos servicios de terceros que recojan datos.</li><li>La app no necesita conexión a internet.</li></ul>
<h2>Permisos</h2><p>La app no solicita acceso a la cámara, el micrófono, la ubicación, los contactos ni las fotos.</p>
<h2>Borrado de datos</h2><p>Al desinstalar la app se eliminan todos los datos que guardaba en tu dispositivo.</p>
<h2>Menores</h2><p>La app no recoge datos de nadie, tampoco de menores.</p>
<h2>Cambios</h2><p>Si esta política cambia, se publicará aquí con una nueva fecha.</p>
<h2>Contacto</h2><p>Para cualquier duda: <a href="mailto:CORREO_DE_SOPORTE">CORREO_DE_SOPORTE</a></p>""")

page("soporte.html", "Soporte · Profe de Truco", head("Soporte") + """
<p>¿Algo no funciona o tienes una sugerencia? Escríbenos a <a href="mailto:CORREO_DE_SOPORTE">CORREO_DE_SOPORTE</a> indicando tu modelo de iPhone, la versión de iOS y qué estabas haciendo.</p>
<h2>Preguntas frecuentes</h2>
<details class="card"><summary>¿Necesito internet?</summary><p>No. Todo funciona sin conexión.</p></details>
<details class="card"><summary>¿Cómo reinicio mi progreso?</summary><p>Desinstala y vuelve a instalar la app; se borrarán el progreso y el historial.</p></details>
<details class="card"><summary>¿Se guardan mis datos en algún servidor?</summary><p>No. Todo queda en tu dispositivo. Consulta la <a href="privacidad.html">política de privacidad</a>.</p></details>
<details class="card"><summary>¿Qué truco se enseña?</summary><p>El truco español con baraja de 40 cartas, con envido, flor, partidas en parejas y a seis.</p></details>
<details class="card"><summary>¿Hay compras o anuncios?</summary><p>No hay anuncios. Las apuestas de la app son solo puntos del juego, nunca dinero real.</p></details>""")
