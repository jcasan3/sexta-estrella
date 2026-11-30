# -*- coding: utf-8 -*-
"""Guiones v2 (estilo dinámico). Cada beat: say (voz y subtítulos), scene (fondo animado),
fx (gráfico principal) y campos propios del fx. En títulos, *palabra* = resaltada."""
CHANNEL = "SEXTA ESTRELLA"
HANDLE = "@laasextaestrella"

CTA = dict(say="Sígueme para más de GTA 6 cada día.", scene="city", fx="cta")

VIDEOS2 = [
 dict(id="05_online_v2", title="¿GTA Online 2 llega el jueves con GTA 6? #Shorts",
  desc="GTA 6 sale el 19 de noviembre de 2026 solo con modo historia. Rockstar no ha anunciado modo online ni fecha. Lo que pasó en 2013 con GTA Online y qué pasa con el GTA Online actual.",
  hashtags="#GTA6 #GTAVI #GTAOnline #GTA6Español #Shorts",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 online","gta online 2","gta 6 multijugador","gta 6 online fecha","gta 6 online día 1"],
  beats=[
   dict(say="¿GTA Online 2 llega el jueves?", scene="city", fx="title", text="¿GTA *ONLINE 2* EL JUEVES?", sfx="boom"),
   dict(say="Respuesta corta: no.", scene="police", fx="stamp", text="NO", sfx="slam"),
   dict(say="El 19 de noviembre llega solo el modo historia: Vice City, Jason y Lucía.", scene="beach", fx="big", label="EL 19 DE NOVIEMBRE", value="1 JUGADOR", sub="Vice City · Jason · Lucía", sfx="boom"),
   dict(say="Rockstar no ha anunciado online: ni nombre, ni fecha.", scene="city", fx="list", items=[("q","Nombre"),("q","Fecha"),("q","Detalles")]),
   dict(say="Ojo al dato: en 2013, GTA Online llegó dos semanas después de GTA 5.", scene="highway", fx="timeline", points=[("17 SEP 2013","GTA 5"),("1 OCT 2013","GTA ONLINE")], sfx="riser"),
   dict(say="Por eso muchos creen que esta vez también llegará después. Pero hoy es solo una expectativa.", scene="city", fx="title", text="*EXPECTATIVA*, NO ANUNCIO"),
   dict(say="Mientras tanto, el GTA Online de siempre sigue activo, según Take-Two.", scene="highway", fx="big", label="SEGÚN TAKE-TWO", value="SIGUE", sub="el GTA Online actual", sfx="boom"),
   CTA,
  ]),
 dict(id="08_plataformas_v2", title="¿GTA 6 en PS4? Malas noticias #Shorts",
  desc="GTA 6 sale el 19 de noviembre de 2026 solo en PS5 y Xbox Series X|S, con mejoras en PS5 Pro. No sale en PS4 ni Xbox One, y no hay versión anunciada para Switch 2 ni PC.",
  hashtags="#GTA6 #GTAVI #PS5 #GTA6Español #Shorts",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 ps4","gta 6 switch 2","gta 6 plataformas","gta 6 xbox one","gta 6 ps5 pro","gta 6 30 fps","que consola comprar para gta 6"],
  beats=[
   dict(say="Si tienes PS4, tengo malas noticias.", scene="police", fx="title", text="¿TIENES *PS4*?", sfx="boom"),
   dict(say="GTA 6 no sale en PS4, ni en Xbox One.", scene="city", fx="list", items=[("no","PS4"),("no","Xbox One")], sfx="slam"),
   dict(say="Solo llega a PS5 y Xbox Series, este jueves 19.", scene="highway", fx="list", items=[("ok","PS5"),("ok","Xbox Series X"),("ok","Xbox Series S")]),
   dict(say="Y en PS5 Pro se ve mejor: imagen más nítida y sombras con trazado de rayos.", scene="beach", fx="big", label="MEJORAS EN", value="PS5 PRO", sub="más nitidez · sombras con trazado de rayos", sfx="boom"),
   dict(say="¿Switch 2? ¿PC? Ninguna versión anunciada. Por ahora.", scene="city", fx="list", items=[("q","Switch 2"),("q","PC")]),
   dict(say="Dato clave: el objetivo en consolas es de 30 cuadros por segundo.", scene="highway", fx="big", label="OBJETIVO EN CONSOLAS", value="30 FPS", sub="cuadros por segundo", sfx="boom"),
   dict(say="Así que, para pisar Vice City el jueves, necesitas consola nueva.", scene="beach", fx="title", text="PARA *VICE CITY*: CONSOLA NUEVA"),
   CTA,
  ]),
 dict(id="09_novedades_v2", title="6 cosas de GTA 6 que nunca viste en GTA 5 #Shorts",
  desc="Seis mecánicas que Rockstar mostró en el gameplay extendido de GTA 6: seis estrellas de búsqueda, Perfil Criminal, testigos y cámaras, clonador de llaves, armas a la vista y gimnasio.",
  hashtags="#GTA6 #GTAVI #GTA6Gameplay #GTA6Español #Shorts",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 novedades","gta 6 gameplay","gta 6 jugabilidad","gta 6 perfil criminal","gta 6 seis estrellas","gta 6 extended look"],
  beats=[
   dict(say="Seis cosas de GTA 6 que nunca viste en GTA 5.", scene="police", fx="title", text="*6 COSAS* QUE GTA 5 NO TENÍA", sfx="boom"),
   dict(say="Uno: vuelven las seis estrellas de búsqueda. En GTA 5 eran cinco.", scene="police", fx="stars", n=1, text="6 ESTRELLAS", sfx="siren"),
   dict(say="Dos: el Perfil Criminal registra cómo te comportas durante todo el juego.", scene="police", fx="num", n=2, text="PERFIL *CRIMINAL*", sfx="slam"),
   dict(say="Tres: testigos y cámaras arman tu descripción. Si te ven, te buscan.", scene="city", fx="num", n=3, text="TESTIGOS Y *CÁMARAS*", sfx="slam"),
   dict(say="Cuatro: para robar autos nuevos necesitas un clonador de llaves.", scene="highway", fx="num", n=4, text="CLONADOR DE *LLAVES*", sfx="slam"),
   dict(say="Cinco: si caminas armado por Vice City, la gente reacciona.", scene="city", fx="num", n=5, text="ARMAS *A LA VISTA*", sfx="slam"),
   dict(say="Y seis: el gimnasio y lo que comes cambian tus estadísticas.", scene="beach", fx="num", n=6, text="*GIMNASIO* Y COMIDA", sfx="slam"),
   dict(say="Todo esto lo mostró Rockstar en sus 26 minutos de gameplay de agosto.", scene="city", fx="big", label="GAMEPLAY DE ROCKSTAR", value="26 MIN", sub="mostrado en agosto", sfx="boom"),
   CTA,
  ]),
 dict(id="06_mapa_v2", title="El mapa de GTA 6 es más que Vice City #Shorts",
  desc="GTA 6 transcurre en Leonida, un estado ficticio inspirado en Florida. Las seis regiones confirmadas y lo que se sabe (y lo que no) del tamaño del mapa.",
  hashtags="#GTA6 #GTAVI #ViceCity #GTA6Español #Shorts",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 mapa","mapa gta 6","leonida","vice city","gta 6 regiones","gta 6 tamaño mapa","grassrivers","port gellhorn","mount kalaga"],
  beats=[
   dict(say="El mapa de GTA 6 es mucho más que Vice City.", scene="map", fx="title", text="MÁS QUE *VICE CITY*", sfx="boom", pin=None),
   dict(say="Todo pasa en Leonida, un estado inspirado en Florida.", scene="map", fx="big", label="EL ESTADO", value="LEONIDA", sub="ficticio · inspirado en Florida", pin=None),
   dict(say="Seis regiones confirmadas. Vamos una por una.", scene="map", fx="big", label="REGIONES CONFIRMADAS", value="6", sub="", sfx="boom", pin="all"),
   dict(say="Vice City: la versión de Miami. Playas, neones y mucho dinero.", scene="map", fx="pin", text="VICE CITY", sub="su Miami", pin=0, sfx="pop"),
   dict(say="Los Cayos de Leonida: islas tropicales.", scene="map", fx="pin", text="CAYOS DE LEONIDA", sub="islas tropicales", pin=1, sfx="pop"),
   dict(say="Grassrivers: pantanos salvajes.", scene="map", fx="pin", text="GRASSRIVERS", sub="pantanos", pin=2, sfx="pop"),
   dict(say="Port Gellhorn: la zona portuaria.", scene="map", fx="pin", text="PORT GELLHORN", sub="zona portuaria", pin=3, sfx="pop"),
   dict(say="Ambrosia. Y el parque nacional Mount Kalaga.", scene="map", fx="pin", text="AMBROSIA · MOUNT KALAGA", sub="parque nacional", pin=[4, 5], sfx="pop"),
   dict(say="¿Y el tamaño? Rockstar no ha dado cifra. Lo del doble que GTA 5 es cosa de fans.", scene="city", fx="title", text="¿TAMAÑO? *SIN CIFRA OFICIAL*"),
   CTA,
  ]),
 dict(id="07_personajes_v2", title="Jason y Lucía: quiénes son en GTA 6 #Shorts",
  desc="Los dos protagonistas de GTA 6, Jason Duval y Lucía Caminos, y los personajes que Rockstar ya presentó. Sin spoilers.",
  hashtags="#GTA6 #GTAVI #JasonYLucia #GTA6Español #Shorts",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 personajes","jason y lucia","lucia caminos","jason duval","gta 6 historia","gta 6 protagonistas","cal hampton","boobie ike"],
  beats=[
   dict(say="Jason y Lucía: la pareja más peligrosa de Vice City.", scene="beach", fx="title", text="*JASON Y LUCÍA*", sfx="boom"),
   dict(say="Por primera vez en la saga principal hay una protagonista mujer jugable: Lucía Caminos.", scene="city", fx="big", label="POR PRIMERA VEZ", value="LUCÍA", sub="protagonista jugable de la saga principal", sfx="boom"),
   dict(say="Lucía pasó por la Penitenciaría de Leonida por defender a su familia.", scene="police", fx="title", text="PENITENCIARÍA DE *LEONIDA*", sfx="slam"),
   dict(say="Jason Duval: exmilitar que acabó trabajando para traficantes en los Cayos.", scene="beach", fx="big", label="EL OTRO PROTAGONISTA", value="JASON", sub="exmilitar · los Cayos de Leonida", sfx="boom"),
   dict(say="Juntos se meten en una conspiración criminal que cruza todo Leonida.", scene="highway", fx="title", text="UNA *CONSPIRACIÓN* CRIMINAL", sfx="riser"),
   dict(say="Y no están solos: Cal Hampton, Boobie Ike, Raul Bautista, Dre'Quan Priest...", scene="city", fx="list", items=[("star","Cal Hampton"),("star","Boobie Ike"),("star","Raul Bautista"),("star","Dre'Quan Priest")]),
   dict(say="Y puedes cambiar entre Jason y Lucía mientras juegas.", scene="beach", fx="vs", a="JASON", b="LUCÍA", sfx="boom"),
   CTA,
  ]),
]

VIDEOS2.append(
 dict(id="11_metacritic99", title="GTA 6 sacó 99: empata el récord de la historia #Shorts",
  desc="Las reseñas de GTA 6 salieron el 18 de noviembre de 2026: 99 en Metacritic con más de 100 reseñas, empatando con Zelda: Ocarina of Time como el juego mejor valorado de la historia. Nota máxima en IGN, Edge, Game Informer y GamesRadar+. Sale el 19 de noviembre en PS5 y Xbox Series X|S.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #Metacritic",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 metacritic","gta 6 reseñas","gta 6 nota","gta 6 review","gta 6 99","gta 6 récord","gta 6 análisis","gta 6 ocarina of time"],
  beats=[
   dict(say="GTA 6 acaba de hacer historia.", scene="city", fx="title", text="GTA 6 HIZO *HISTORIA*", sfx="boom"),
   dict(say="Hoy salieron las reseñas, y en Metacritic tiene un...", scene="highway", fx="big", label="METACRITIC · RESEÑAS", value="18 NOV", sub="más de 100 reseñas", sfx="riser"),
   dict(say="¡Noventa y nueve!", scene="police", fx="stamp", text="99", sfx="slam"),
   dict(say="Empata con Zelda Ocarina of Time como el juego mejor valorado de la historia.", scene="city", fx="vs", a="GTA 6", b="OCARINA", sfx="boom"),
   dict(say="Nota máxima en IGN, Edge, Game Informer y GamesRadar.", scene="beach", fx="list", items=[("star","IGN"),("star","Edge"),("star","Game Informer"),("star","GamesRadar")]),
   dict(say="Y según GamesRadar, ni una sola reseña negativa o mixta.", scene="police", fx="big", label="NEGATIVAS O MIXTAS", value="0", sub="según GamesRadar", sfx="boom"),
   dict(say="Para comparar: GTA 5 sacó noventa y siete. Vice City ya superó a Los Santos.", scene="highway", fx="timeline", points=[("GTA 5","97"),("GTA 6","99")], sfx="riser"),
   dict(say="Sale mañana jueves en PS5 y Xbox Series. ¿Le darías un cien?", scene="beach", fx="title", text="MAÑANA: *VICE CITY*", sfx="boom"),
   CTA,
  ]))

VIDEOS2.append(
 dict(id="12_huevo_pascua", title="GTA 6 esconde un huevo de Pascua... que es un HUEVO #Shorts",
  desc="El jugador @xGarbett descubrió en GTA 6 un huevo de Pascua literal: tras unos 7 minutos subiendo una de las torres de comunicaciones más altas de Leonida, hay un nido con huevos gigantes. Si lanzas uno a la carretera, salta una escena secreta. Parece un guiño al huevo de Pascua de GTA Vice City (2002). Rockstar no ha comentado y la ubicación exacta aún no se ha revelado.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #EasterEgg",
  tags=["gta 6","gta6","gta vi","gta 6 español","gta 6 easter egg","gta 6 huevo de pascua","gta 6 secretos","gta 6 escena secreta","gta 6 torre","gta 6 leonida","gta 6 vice city","gta 6 curiosidades"],
  beats=[
   dict(say="GTA 6 esconde un huevo de Pascua... que es literalmente un huevo.", scene="city", fx="title", text="UN HUEVO DE PASCUA *LITERAL*", sfx="boom"),
   dict(say="Lo descubrió el jugador xGarbett.", scene="highway", fx="big", label="LO DESCUBRIÓ", value="@xGarbett", sub="18 NOV · vídeo en X", sfx="riser"),
   dict(say="Uno: sube una de las torres más altas de Leonida. Unos siete minutos.", scene="map", fx="big", label="1 · ESCALADA", value="7 MIN", sub="torre de comunicaciones · Leonida", sfx="boom", pin=None),
   dict(say="Dos: arriba hay un nido con huevos gigantes.", scene="beach", fx="num", n=2, text="UN *NIDO* ARRIBA", sfx="slam"),
   dict(say="Tres: lánzalo a la carretera.", scene="highway", fx="num", n=3, text="LÁNZALO A LA *CARRETERA*", sfx="slam"),
   dict(say="Escena secreta: el huevo gira como balón y revienta en el auto de un tipo ochentero de Vice City.", scene="police", fx="stamp", text="¡PLAF!", sfx="slam"),
   dict(say="Parece un guiño al huevo escondido en el Vice City de 2002.", scene="city", fx="timeline", points=[("2002","VICE CITY"),("2026","GTA 6")], sfx="riser"),
   dict(say="Rockstar no ha dicho nada. ¿Ya encontraste la torre?", scene="beach", fx="title", text="¿YA LA *ENCONTRASTE*?", sfx="boom"),
   CTA,
  ]))

PRON = [
 ("xGarbett", "equis gárbet"), ("Kotaku", "kotáku"), ("2002", "dos mil dos"),
 ("Game Informer", "guéim informer"), ("GamesRadar", "guéims rádar"), ("Metacritic", "métacrític"), ("Ocarina of Time", "ocarina of taim"), ("IGN", "i ye ene"), ("Edge", "ech"), ("Los Santos", "los santos"), ("GTA Online 2", "ge te a onláin dos"), ("GTA 6", "ge te a seis"), ("GTA 5", "ge te a cinco"), ("GTA Online", "ge te a onláin"), ("GTA", "ge te a"),
 ("PS5 Pro", "pe ese cinco pro"), ("PS5", "pe ese cinco"), ("PS4", "pe ese cuatro"),
 ("Xbox Series", "equis box síries"), ("Xbox One", "equis box uan"), ("Switch 2", "suich dos"), ("PC", "pe ce"),
 ("Vice City", "váis síti"), ("Rockstar", "rokstar"), ("Take-Two", "teik tu"),
 ("online", "onláin"), ("Online", "onláin"),
 ("Jason Duval", "yéison duval"), ("Jason", "yéison"),
 ("Grassrivers", "gras ríbers"), ("Port Gellhorn", "port guéljorn"), ("Mount Kalaga", "maunt kalaga"),
 ("Cal Hampton", "kal jámpton"), ("Boobie Ike", "búbi áik"), ("Dre'Quan Priest", "dri kuan prist"),
 ("2013", "dos mil trece"), ("26", "veintiséis"), ("30", "treinta"), ("19", "diecinueve"),
]

def spoken(t):
    for a, b in PRON:
        t = t.replace(a, b)
    return t

# ---------------- Lote semana 2026-11-22 (v2.1: gancho visible desde el fotograma 0, 24-30 s,
# fondo nuevo "night"/"ufo", gráficos nuevos "counter" y "bars") ----------------
TAGS0 = ["gta 6", "gta6", "gta vi", "gta 6 español"]
VIDEOS2 += [
 dict(id="13_ventas", title="GTA 6 hizo 3.790 MILLONES en un día #Shorts",
  desc="Rockstar y Take-Two anunciaron el 20 de noviembre de 2026 que GTA 6 vendió 3.790 millones de dólares en su primer día (estimación de la compañía hasta el final del 19 de noviembre), un récord. Antes del lanzamiento ya llevaba 32,5 millones de copias vendidas. GTA 5 tardó tres días en llegar a 1.000 millones en 2013. Fuentes: AP y Forbes.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #Récord",
  tags=TAGS0 + ["gta 6 ventas", "gta 6 récord", "gta 6 millones", "gta 6 primer día", "gta 6 vendió", "gta 6 lanzamiento", "gta 6 noticias", "gta 6 curiosidades"],
  beats=[
   dict(say="Tres mil setecientos noventa millones de dólares. En un día.", scene="city", fx="counter", label="PRIMER DÍA DE GTA 6", value=3790, prefix="$", suffix=" M", roll=1.6, sub="millones de dólares", sfx="riser"),
   dict(say="Eso vendió GTA 6 el jueves, según Rockstar y Take-Two. Récord.", scene="police", fx="stamp", text="RÉCORD", sfx="slam"),
   dict(say="GTA 5 tardó tres días en llegar a mil millones.", scene="highway", fx="bars", title="EN *MILLONES* DE DÓLARES", fmt="${}M", bars=[("GTA 5 · en 3 días", 1000), ("GTA 6 · en 1 día", 3790)], sfx="boom"),
   dict(say="Y antes de salir, ya llevaba treinta y dos millones y medio de copias.", scene="beach", fx="big", label="ANTES DE SALIR", value="32,5 M", sub="copias vendidas", sfx="boom"),
   dict(say="Según Forbes, supera toda la taquilla de Spider-Man: Brand New Day.", scene="city", fx="vs", a="GTA 6", b="SPIDER-MAN", sfx="boom"),
   dict(say="Y casi ocho millones lo vieron en directo a la vez.", scene="highway", fx="big", label="EN DIRECTO A LA VEZ", value="8 M", sub="según Streams Charts", sfx="boom"),
   dict(say="¿Tú también pusiste tu parte?", scene="beach", fx="title", text="¿TÚ TAMBIÉN *PAGASTE*?", sfx="boom"),
   CTA,
  ]),
 dict(id="14_dinero", title="Cómo ganar dinero rápido en GTA 6 (sin trucos) #Shorts",
  desc="Cuatro formas de ganar dinero en el modo historia de GTA 6, de menos a más: autos robados para Moses en Port Gellhorn (capítulo 2), encargos de Randy (capítulo 3), joyerías con Yasmani y las bóvedas de banco. Cifras aproximadas según las guías de GTABase y KeenGamer.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Guía",
  tags=TAGS0 + ["como ganar dinero en gta 6", "gta 6 dinero", "gta 6 dinero rápido", "gta 6 guía", "gta 6 trucos", "gta 6 moses", "gta 6 randy", "gta 6 bóveda", "como hacer dinero en gta 6"],
  beats=[
   dict(say="¿Sin dinero en Leonida? Cuatro formas, de menos a más.", scene="city", fx="title", text="¿SIN *DINERO* EN LEONIDA?", sfx="boom"),
   dict(say="Uno. Capítulo dos: roba autos y véndeselos a Moses en Port Gellhorn. Mil dólares o más.", scene="highway", fx="big", label="1 · AUTOS PARA MOSES", value="$1.000+", sub="Port Gellhorn · capítulo 2", sfx="boom"),
   dict(say="Ojo: si tiene rastreador, Moses no lo compra.", scene="police", fx="stamp", text="¡OJO!", sfx="slam"),
   dict(say="Dos. Capítulo tres: los encargos de Randy pagan más de treinta mil por auto.", scene="beach", fx="big", label="2 · ENCARGOS DE RANDY", value="$30.000+", sub="por auto de lujo", sfx="boom"),
   dict(say="Tres. Joyerías con Yasmani: de diez a veinticinco mil.", scene="city", fx="big", label="3 · JOYERÍAS", value="$10-25 MIL", sub="con Yasmani", sfx="boom"),
   dict(say="Y cuatro, lo gordo: bóvedas de banco. Hasta doscientos cinco mil cada una.", scene="police", fx="counter", label="4 · BÓVEDAS DE BANCO", value=205000, prefix="$", roll=1.3, sub="hasta, por golpe", sfx="riser"),
   dict(say="Consejo: deposita. Si te arrestan o mueres, pierdes efectivo.", scene="highway", fx="title", text="*DEPOSITA* TU DINERO", sfx="boom"),
   CTA,
  ]),
 dict(id="15_radio", title="La radio de GTA 6 tiene Bad Bunny y Celia Cruz #Shorts",
  desc="Las emisoras latinas de GTA 6: Cocoteo FM (Bad Bunny, Myke Towers, Calle 13) y Radio La Ola (Celia Cruz y Pedro Navaja de Willie Colón y Rubén Blades). En total hay unas 20 emisoras de música. Fuentes: Push Square y GameRant.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Radio",
  tags=TAGS0 + ["musica gta 6", "gta 6 radio", "gta 6 canciones", "gta 6 bad bunny", "gta 6 celia cruz", "cocoteo fm", "radio la ola", "gta 6 soundtrack", "gta 6 emisoras"],
  beats=[
   dict(say="Bad Bunny y Celia Cruz... en la misma radio de Vice City.", scene="highway", fx="title", text="*BAD BUNNY* Y *CELIA CRUZ*", sfx="boom"),
   dict(say="Primera parada: Cocoteo FM. Reguetón y música urbana.", scene="city", fx="big", label="EMISORA 1", value="COCOTEO FM", sub="reguetón · urbano latino", sfx="boom"),
   dict(say="Suena Bad Bunny con Otra noche en Miami. Y también Myke Towers y Calle 13.", scene="city", fx="list", items=[("star", "Bad Bunny"), ("star", "Myke Towers"), ("star", "Calle 13")]),
   dict(say="Segunda parada: Radio La Ola. Salsa de la buena.", scene="beach", fx="big", label="EMISORA 2", value="RADIO LA OLA", sub="salsa y tropical", sfx="boom"),
   dict(say="Celia Cruz, y el Pedro Navaja de Willie Colón y Rubén Blades.", scene="beach", fx="list", items=[("star", "Celia Cruz"), ("star", "Pedro Navaja")]),
   dict(say="En total, unas veinte emisoras de música por todo Leonida.", scene="highway", fx="counter", label="EMISORAS DE MÚSICA", value=20, prefix="~", roll=1.0, sub="según GameRant", sfx="riser"),
   dict(say="Al subirte al auto, ¿cuál pones primero?", scene="city", fx="vs", a="COCOTEO", b="LA OLA", sfx="boom"),
   CTA,
  ]),
 dict(id="16_duracion", title="¿Cuántas horas dura GTA 6? Un jefe de Rockstar responde #Shorts",
  desc="Rob Nelson, jefe de Rockstar North, contó a The New York Times que su partida de GTA 6 duró unas 80 horas, con la historia y objetivos opcionales. Es una partida de un desarrollador, no una cifra oficial para todos. Fuentes: GamesRadar+ y TechRadar.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Historia",
  tags=TAGS0 + ["cuanto dura gta 6", "gta 6 duración", "gta 6 horas", "gta 6 historia", "gta 6 cuantas horas", "gta 6 80 horas", "gta 6 campaña", "rockstar north"],
  beats=[
   dict(say="¿Cuántas horas dura GTA 6?", scene="highway", fx="title", text="¿CUÁNTAS *HORAS* DURA?", sfx="boom"),
   dict(say="Lo contó Rob Nelson, jefe de Rockstar North, al New York Times.", scene="city", fx="big", label="ROCKSTAR NORTH", value="ROB NELSON", sub="entrevista con The New York Times", sfx="boom"),
   dict(say="Su partida duró... ochenta horas.", scene="police", fx="counter", label="SU PARTIDA", value=80, suffix=" H", roll=1.3, sub="historia + objetivos opcionales", sfx="riser"),
   dict(say="Y no solo la historia: también objetivos opcionales que cambian la trama.", scene="beach", fx="list", items=[("ok", "Historia"), ("ok", "Objetivos opcionales")]),
   dict(say="Según GamesRadar, la jugó en febrero de este año, antes del lanzamiento.", scene="highway", fx="timeline", points=[("FEB 2026", "SU PARTIDA"), ("19 NOV", "LANZAMIENTO")], sfx="riser"),
   dict(say="Eso es una partida, no una regla para todos.", scene="city", fx="title", text="UNA PARTIDA, *NO UNA REGLA*"),
   dict(say="Y quedan Vice City, los Cayos, Grassrivers y Mount Kalaga por explorar.", scene="map", fx="big", label="POR EXPLORAR", value="LEONIDA", sub="", sfx="boom", pin="all"),
   dict(say="Tú, ¿cuántas horas llevas?", scene="beach", fx="title", text="¿Y TÚ, *CUÁNTAS* LLEVAS?", sfx="boom"),
   CTA,
  ]),
 dict(id="17_secretos", title="5 secretos de GTA 6 que se te escaparon #Shorts",
  desc="Cinco detalles de GTA 6 que encontraron jugadores la primera semana: un edificio igual al de Dexter, loros parlantes en los Cayos, un perro en moto acuática, un guiño al misterio del Monte Chiliad y Bigfoot cerca de Cottonmouth Lake. Hallazgos de jugadores recopilados por GamingBible; Rockstar no los ha comentado.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Secretos",
  tags=TAGS0 + ["gta 6 secretos", "gta 6 curiosidades", "gta 6 easter eggs", "gta 6 bigfoot", "gta 6 dexter", "gta 6 detalles", "gta 6 mount chiliad", "gta 6 misterios"],
  beats=[
   dict(say="Cinco secretos de GTA 6 que seguro se te escaparon.", scene="city", fx="title", text="*5 SECRETOS* QUE SE TE ESCAPARON", sfx="boom"),
   dict(say="Uno: en Vice City hay un edificio igualito al de Dexter, el de la serie.", scene="city", fx="num", n=1, text="EL EDIFICIO DE *DEXTER*", sfx="slam"),
   dict(say="Dos: en una licorería de los Cayos, unos loros parlantes te soplan dónde hay dinero.", scene="beach", fx="num", n=2, text="LOROS *SOPLONES*", sfx="slam"),
   dict(say="Tres: si te quedas tirado en el mar, te puede rescatar un perro en moto acuática.", scene="beach", fx="num", n=3, text="PERRO EN *MOTO ACUÁTICA*", sfx="slam"),
   dict(say="Cuatro: dos tipos en un bar hablan del misterio del Monte Chiliad de GTA 5.", scene="city", fx="num", n=4, text="GUIÑO A *CHILIAD*", sfx="slam"),
   dict(say="Y cinco: jugadores dicen haber perseguido a Bigfoot cerca de Cottonmouth Lake.", scene="night", fx="num", n=5, text="*BIGFOOT* EN EL PANTANO", sfx="slam"),
   dict(say="Todo lo encontraron jugadores. Rockstar no ha dicho nada.", scene="night", fx="title", text="HALLAZGOS DE *JUGADORES*", sfx="boom"),
   CTA,
  ]),
 dict(id="18_misterio", title="¿GTA 6 tiene un nuevo misterio del Monte Chiliad? #Shorts",
  desc="Cerca de Manifest Canyon, en GTA 6, hay una estatua con cuatro caballos y símbolos extraños: al acercarte el mando vibra y suenan pitidos, y uno de los caballos lleva un cono de tráfico. Jugadores la comparan con el misterio del Monte Chiliad de GTA 5. Es teoría de la comunidad, sin confirmación de Rockstar. Fuentes: GamingBible y GamesRadar+.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Misterios",
  tags=TAGS0 + ["gta 6 misterios", "gta 6 mount chiliad", "gta 6 manifest canyon", "gta 6 estatua", "gta 6 secretos", "gta 6 teorías", "gta 6 curiosidades", "monte chiliad"],
  beats=[
   dict(say="¿GTA 6 tiene su propio misterio del Monte Chiliad?", scene="ufo", fx="title", text="¿UN NUEVO *CHILIAD*?", sfx="boom"),
   dict(say="En GTA 5, un mural con ovni, huevo y jetpack tuvo a la gente buscando más de diez años.", scene="night", fx="timeline", points=[("2013", "EL MURAL"), ("2025", "¿RESUELTO?")], sfx="riser"),
   dict(say="Ahora, cerca de Manifest Canyon, hay una estatua: cuatro caballos con símbolos raros.", scene="night", fx="big", label="CERCA DE MANIFEST CANYON", value="4 CABALLOS", sub="con símbolos extraños", sfx="boom"),
   dict(say="Te acercas... y el mando vibra. Y empieza a pitar.", scene="police", fx="stamp", text="BIP BIP", sfx="slam"),
   dict(say="Y uno de los caballos lleva puesto... un cono de tráfico.", scene="night", fx="title", text="UN *CONO* DE TRÁFICO", sfx="boom"),
   dict(say="Hay quien cree que es la nueva gran pista. Por ahora, solo es teoría.", scene="ufo", fx="title", text="*TEORÍA*, NO CONFIRMADO"),
   dict(say="¿Tú qué crees que significa?", scene="night", fx="title", text="¿QUÉ *SIGNIFICA*?", sfx="boom"),
   CTA,
  ]),
 dict(id="19_trofeos", title="GTA 6 tiene 55 trofeos... y uno da miedo #Shorts",
  desc="GTA 6 tiene 55 trofeos en PS5: 1 de platino, 2 de oro, 6 de plata y 46 de bronce. Uno oculto se llama The Truth Is Out There y su descripción es: '¿Qué demonios acaba de pasar?'. La guía de Beebom lo relaciona con un ovni de noche en Kelly County; otras guías aún lo dan como método sin confirmar. Fuentes: KeenGamer, Gamer Guides y Beebom.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Trofeos",
  tags=TAGS0 + ["gta 6 trofeos", "gta 6 platino", "gta 6 logros", "gta 6 ovni", "gta 6 ufo", "gta 6 trofeo oculto", "the truth is out there gta 6", "gta 6 secretos"],
  beats=[
   dict(say="GTA 6 tiene cincuenta y cinco trofeos.", scene="city", fx="counter", label="TROFEOS DE GTA 6", value=55, roll=1.0, sub="en PS5", sfx="riser"),
   dict(say="Uno de platino, dos de oro, seis de plata y cuarenta y seis de bronce.", scene="highway", fx="bars", fmt="{}", bars=[("Platino", 1), ("Oro", 2), ("Plata", 6), ("Bronce", 46)], sfx="boom"),
   dict(say="Pero hay uno oculto que da escalofríos.", scene="night", fx="title", text="UN TROFEO *OCULTO*", sfx="boom"),
   dict(say="Se llama: La verdad está ahí fuera.", scene="night", fx="title", text="«THE TRUTH IS *OUT THERE*»", sfx="riser"),
   dict(say="Es de bronce, uno de los cuarenta y seis.", scene="night", fx="big", label="TROFEO OCULTO", value="BRONCE", sub="1 de 46", sfx="boom"),
   dict(say="Y su descripción dice: ¿qué demonios acaba de pasar?", scene="ufo", fx="title", text="«¿QUÉ DEMONIOS *ACABA DE PASAR*?»", sfx="slam"),
   dict(say="La guía de Beebom lo liga a un ovni, de noche, en Kelly County. Otras guías aún no lo confirman.", scene="ufo", fx="big", label="SEGÚN BEEBOM", value="OVNI", sub="de noche · Kelly County · sin confirmar", sfx="boom"),
   dict(say="¿Tú ya lo tienes?", scene="night", fx="title", text="¿YA LO *TIENES*?", sfx="boom"),
   CTA,
  ]),
]

PRON = [
 ("Myke Towers", "maik táuers"), ("Bad Bunny", "bad bani"), ("Spider-Man: Brand New Day", "spáider man, brand niu dei"), ("Streams Charts", "estrims charts"),
 ("Take-Two", "teik tu"), ("New York Times", "niu york taims"), ("Rockstar North", "rokstar norz"), ("Rob Nelson", "rob nélson"),
 ("Port Gellhorn", "port guéljorn"), ("Moses", "móuses"), ("Randy", "rándi"), ("Yasmani", "yasmáni"), ("Beebom", "bibom"),
 ("Kelly County", "kéli káunti"), ("Manifest Canyon", "mánifest kánion"), ("Cottonmouth Lake", "kótonmauz leik"), ("Bigfoot", "bigfut"),
 ("Dexter", "déxter"), ("Calle 13", "calle trece"), ("Chiliad", "chíliad"), ("Kalaga", "kalága"), ("jetpack", "yetpak"), ("Willie Colón", "wíli colón"), ("Cocoteo FM", "cocotéo efe eme"),
] + PRON

# ---------------- Vídeo extra 2026-11-22: GTA VI: The Festival (Miami, 21/11) ----------------
VIDEOS2.append(
 dict(id="20_festival", title="GTA 6 convirtió Miami en Vice City por una noche #Shorts",
  desc="El 21 de noviembre de 2026, Rockstar y PlayStation celebraron el lanzamiento de GTA 6 con 'Grand Theft Auto VI: The Festival' en Mana Wynwood, Miami: dos escenarios con artistas del juego y de su banda sonora, como Travis Scott, Cardi B, Metro Boomin, Justice, Rauw, Tainy y Ca7riel & Paco Amoroso. Las entradas se repartieron por sorteo (máximo dos por persona) y, según Rockstar, todo lo recaudado va a organizaciones benéficas de Miami. Fuentes: Rockstar Games en X, Gematsu, Complex y DancehallMag.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Festival",
  tags=TAGS0 + ["gta 6 festival", "gta vi the festival", "gta 6 miami", "gta 6 travis scott", "gta 6 cardi b", "gta 6 concierto", "gta 6 vice city", "gta 6 noticias", "gta 6 música"],
  beats=[
   dict(say="Vice City existe. Y anoche fue una fiesta.", scene="night", fx="title", text="ANOCHE MIAMI FUE *VICE CITY*", sfx="boom"),
   dict(say="Rockstar y PlayStation montaron el festival oficial de GTA 6 en Miami.", scene="city", fx="big", label="21 NOV · MIAMI", value="THE FESTIVAL", sub="Rockstar + PlayStation · Mana Wynwood", sfx="boom"),
   dict(say="Dos escenarios, con artistas del juego y de su banda sonora.", scene="highway", fx="counter", label="ESCENARIOS", value=2, roll=0.6, sub="música sin parar", sfx="riser"),
   dict(say="Cardi B, Metro Boomin, Justice... y cerrando, Travis Scott.", scene="night", fx="list", items=[("star", "Cardi B"), ("star", "Metro Boomin"), ("star", "Justice"), ("star", "Travis Scott")]),
   dict(say="Y sabor latino: Rauw, Tainy, Catriel y Paco Amoroso.", scene="beach", fx="list", items=[("star", "Rauw"), ("star", "Tainy"), ("star", "Ca7riel & Paco Amoroso")]),
   dict(say="No bastaba con pagar: entradas por sorteo, máximo dos.", scene="police", fx="stamp", text="SORTEO", sfx="slam"),
   dict(say="Y según Rockstar, todo lo de las entradas va a causas benéficas de Miami.", scene="city", fx="title", text="TODO PARA *CARIDAD*", sfx="boom"),
   dict(say="¿Tú habrías ido?", scene="night", fx="vs", a="IR", b="JUGAR", sfx="boom"),
   CTA,
  ]))

PRON = [
 ("Travis Scott", "trávis scot"), ("Cardi B", "cardi bi"), ("Metro Boomin", "métro búmin"), ("Justice", "yástis"),
 ("Tainy", "téini"), ("Rauw", "rau"), ("PlayStation", "pléisteishon"), ("Paco Amoroso", "paco amoroso"),
] + PRON

# ---------------- Vídeo extra 2026-11-24: primer parche de GTA 6 (01.002.002, 23/11) ----------------
VIDEOS2.append(
 dict(id="21_parche", title="GTA 6 recibe su PRIMER parche: esto arregla #Shorts",
  desc="El 23 de noviembre de 2026 llegó el primer parche de GTA 6 tras el lanzamiento: versión 01.002.002 en PS5 (unos 600 MB) y 1.0.2.2 en Xbox Series X|S (unos 1,6 GB), repartido por fases. Según las notas de Rockstar, arregla llamadas de teléfono que no saltaban y bloqueaban misiones de la historia, el autoguardado, varios cierres del juego y el clima que se quedaba igual durante mucho tiempo. Fuentes: Push Square, VICE, Techloy y PlayStation LifeStyle.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Parche",
  tags=TAGS0 + ["gta 6 parche", "gta 6 actualización", "gta 6 update", "gta 6 1.002.002", "gta 6 notas del parche", "gta 6 bug llamada", "gta 6 errores", "gta 6 autoguardado", "gta 6 noticias"],
  beats=[
   dict(say="¿Atascado en la historia de GTA 6? Revisa tus descargas.", scene="police", fx="title", text="¿ATASCADO EN *GTA 6*?", sfx="boom"),
   dict(say="Ya salió el primer parche: la versión uno punto cero cero dos.", scene="city", fx="big", label="23 NOV · PRIMER PARCHE", value="1.002.002", sub="PS5 · en Xbox: 1.0.2.2", sfx="boom"),
   dict(say="Lo más importante: llamadas de teléfono que no saltaban y te bloqueaban misiones.", scene="highway", fx="stamp", text="ARREGLADO", sfx="slam"),
   dict(say="Además, según Rockstar: autoguardado, cierres del juego y el clima que no cambiaba.", scene="beach", fx="list", items=[("ok", "Llamadas"), ("ok", "Autoguardado"), ("ok", "Cierres"), ("ok", "Clima")]),
   dict(say="Pesa poco: unos seiscientos megas en PS5 y uno coma seis gigas en Xbox.", scene="city", fx="bars", title="TAMAÑO EN *MB*", fmt="{} MB", bars=[("PS5", 604), ("Xbox Series", 1600)], sfx="boom"),
   dict(say="Si no te aparece, espera: Rockstar lo está soltando por fases.", scene="night", fx="title", text="LLEGA *POR FASES*", sfx="riser"),
   dict(say="¿Ya puedes seguir con Jason y Lucía?", scene="beach", fx="vs", a="JASON", b="LUCÍA", sfx="boom"),
   CTA,
  ]))

PRON = [
 ("1.002.002", "uno punto cero cero dos"), ("1.0.2.2", "uno punto cero punto dos punto dos"),
] + PRON

# ---------------- Vídeo extra 2026-11-25: portal secreto a Vice City 2002 (viral, 23-24/11) ----------------
VIDEOS2.append(
 dict(id="22_portal", title="GTA 6 esconde un PORTAL al Vice City de 2002 #Shorts",
  desc="El youtuber Memeio encontró en GTA 6 un secreto que se ha hecho viral: tras unos tres días siguiendo los cables eléctricos de Leonida, activó 12 subestaciones (empezando por la torre de radio de Key Lento) y sus letras forman LIFE IS PASSING ME BY, un truco clásico de GTA Vice City. Al terminar, en la central de Turtle Head se abre de noche un portal al Malibu Club de 2002 con gráficos de PS2, y de premio te llevas la camisa hawaiana de Tommy Vercetti y una moto clásica. Es un hallazgo de jugadores; los pasos exactos aún varían entre guías. Fuentes: VGC, VICE, Push Square, MIXED y thegta6news.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Secretos",
  tags=TAGS0 + ["gta 6 portal", "gta 6 vice city", "gta 6 easter egg", "gta 6 secretos", "gta 6 tommy vercetti", "gta 6 malibu club", "gta 6 camisa tommy", "gta 6 subestaciones", "life is passing me by", "gta 6 curiosidades"],
  beats=[
   dict(say="GTA 6 tiene un portal... al Vice City de 2002.", scene="ufo", fx="title", text="UN PORTAL AL *VICE CITY* DE 2002", sfx="boom"),
   dict(say="Lo encontró el youtuber Memeio, siguiendo cables de luz por Leonida durante tres días.", scene="highway", fx="counter", label="SIGUIENDO CABLES", value=3, roll=0.7, sub="días · Memeio", sfx="riser"),
   dict(say="Todo empieza en una torre de radio de Key Lento.", scene="map", fx="pin", text="KEY LENTO", sub="cayos · torre de radio", pin=1, sfx="pop"),
   dict(say="De ahí, doce subestaciones. Y sus letras forman un truco clásico de Vice City.", scene="night", fx="big", label="12 SUBESTACIONES", value="LIFE IS PASSING ME BY", sub="truco de GTA Vice City", sfx="boom"),
   dict(say="Al final, de noche, en la central de Turtle Head... se abre el portal.", scene="night", fx="stamp", text="¡PORTAL!", sfx="slam"),
   dict(say="Apareces en el Malibu Club. Con gráficos de PlayStation 2.", scene="city", fx="timeline", points=[("2002", "MALIBU"), ("2026", "GTA 6")], sfx="riser"),
   dict(say="Y te llevas la camisa hawaiana de Tommy Vercetti y una moto clásica.", scene="beach", fx="list", items=[("ok", "Camisa de Tommy"), ("ok", "Moto clásica")]),
   dict(say="¿Tú ya lo intentaste?", scene="ufo", fx="vs", a="SÍ", b="AÚN NO", sfx="boom"),
   CTA,
  ]))

PRON = [
 ("Memeio", "mímeio"), ("Key Lento", "ki lénto"), ("Turtle Head", "tórtel jed"), ("Malibu Club", "málibu clob"),
 ("Tommy Vercetti", "tómi verchéti"), ("LIFE IS PASSING ME BY", "laif is pásin mi bai"),
] + PRON

# ---------------- Lote semana 2026-11-29 (v2.2: títulos = búsqueda literal, fondo nuevo "studio",
# gráficos nuevos "gauge" (velocímetro) y "phone" (móvil con mensajes), cierre que invita a comentar) ----------------
VIDEOS2 += [
 dict(id="23_60fps", title="¿GTA 6 a 60 FPS? Rockstar responde #Shorts",
  desc="GTA 6 no tiene modo de 60 FPS en ninguna consola: Rockstar apunta a 30 cuadros por segundo en PS5, PS5 Pro y Xbox Series X|S. Marc Chambers (Rockstar) explicó a Kotaku que el procesador de PS5 Pro no es lo bastante potente para mover la simulación a más FPS. Según Digital Foundry, PS5, PS5 Pro y Series X renderizan a 1440p de base y Series S a 720p; la Pro es la que mantiene los 30 más estables. Rockstar no ha anunciado ningún parche a 60 FPS. Fuentes: HotHardware, Notebookcheck y Digital Foundry (vía thegta6news).",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #PS5Pro",
  tags=TAGS0 + ["gta 6 60 fps", "como jugar gta 6 a 60 fps", "gta 6 fps", "gta 6 30 fps", "gta 6 ps5 pro", "gta 6 rendimiento", "gta 6 modo rendimiento", "gta 6 digital foundry", "gta 6 series s"],
  beats=[
   dict(say="¿Se puede jugar GTA 6 a 60 FPS?", scene="studio", fx="title", text="¿GTA 6 A *60 FPS*?", sfx="boom"),
   dict(say="Respuesta corta: no. En ninguna consola.", scene="police", fx="stamp", text="NO", sfx="slam"),
   dict(say="Rockstar apunta a treinta FPS. En PS5, en Pro y en Xbox Series.", scene="studio", fx="gauge", label="OBJETIVO DE ROCKSTAR", value=30, max=60, marks=[30, 60], suffix=" FPS", roll=0.9, sub="PS5 · PS5 Pro · Xbox Series", sfx="riser"),
   dict(say="¿Y la PS5 Pro? Según Rockstar, su procesador no da para más.", scene="city", fx="big", label="SEGÚN ROCKSTAR", value="PS5 PRO", sub="el procesador no da para más FPS", sfx="boom"),
   dict(say="Cambia la resolución: 1440p en casi todas. En Series S, 720p.", scene="highway", fx="bars", title="RESOLUCIÓN *DE BASE*", bars=[("PS5 · Pro · Series X", 1440), ("Series S", 720)], vlabels=["1440p", "720p"], sfx="boom"),
   dict(say="Según Digital Foundry, la Pro es la más estable. Las demás bajan a veces de treinta.", scene="studio", fx="list", items=[("ok", "PS5 Pro: la más estable"), ("q", "PS5 y Series X: bajones"), ("q", "Series S: la que más baja")]),
   dict(say="¿Parche a 60? Rockstar no ha anunciado nada.", scene="police", fx="title", text="¿PARCHE A 60? *SIN ANUNCIO*", sfx="boom"),
   dict(say="¿A ti te molestan los 30?", scene="studio", fx="vs", a="30 FPS", b="60 FPS", sfx="boom"),
   CTA,
  ]),
 dict(id="24_record", title="39 MILLONES jugaron GTA 6 en solo 4 días #Shorts",
  desc="Sony anunció el 23 de noviembre de 2026 que más de 39 millones de jugadores únicos jugaron GTA 6 en PS5 entre el 19 y el 22 de noviembre, con 683 millones de horas (17,4 horas de media), y lo llamó el mayor lanzamiento de la historia de PlayStation. En streaming, según datos de Streams Charts recogidos por Insider Gaming, GTA 6 llegó a 3,29 millones de espectadores simultáneos en Twitch, la categoría más vista de su historia, y a unos 7,6 millones sumando Twitch, YouTube y Kick (cifras preliminares). Fuentes: PlayStation Blog (vía thegta6news, tbreak y gta6times) y gta6times.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #Récord",
  tags=TAGS0 + ["gta 6 récord", "gta 6 jugadores", "gta 6 39 millones", "gta 6 sony", "gta 6 twitch", "gta 6 récord twitch", "cuantas personas juegan gta 6", "gta 6 noticias", "gta 6 playstation"],
  beats=[
   dict(say="Treinta y nueve millones de personas. En solo cuatro días.", scene="studio", fx="counter", label="JUGADORES EN PS5", value=39, roll=0.4, suffix=" M", sub="del 19 al 22 de noviembre", sfx="riser"),
   dict(say="Lo dice Sony: es el mayor lanzamiento de la historia de PlayStation.", scene="city", fx="big", label="SEGÚN SONY", value="RÉCORD", sub="el mayor lanzamiento de PlayStation", sfx="boom"),
   dict(say="Entre todos jugaron seiscientos ochenta y tres millones de horas.", scene="highway", fx="counter", label="HORAS JUGADAS", value=683, roll=1.0, suffix=" M", sub="en cuatro días", sfx="riser"),
   dict(say="Más de diecisiete horas por jugador. Casi sin dormir.", scene="night", fx="gauge", label="HORAS POR JUGADOR", value=17.4, dec=1, max=24, marks=[0, 12, 24], suffix=" H", roll=0.8, sub="de media, en 4 días", sfx="boom"),
   dict(say="Y en Twitch, GTA 6 rompió el récord de espectadores a la vez.", scene="studio", fx="bars", title="PICO EN *TWITCH*", bars=[("GTA 6", 329), ("League of Legends", 311), ("Fortnite", 304)], vlabels=["3,29 M", "3,11 M", "3,04 M"], sfx="boom"),
   dict(say="Sumando YouTube y Kick, unos siete coma seis millones mirando a la vez.", scene="city", fx="big", label="TWITCH + YOUTUBE + KICK", value="7,6 M", sub="según Streams Charts · preliminar", sfx="boom"),
   dict(say="Y tú, ¿cuántas horas llevas?", scene="studio", fx="title", text="¿CUÁNTAS *HORAS* LLEVAS?", sfx="boom"),
   CTA,
  ]),
 dict(id="25_consejos", title="Lo que debes saber ANTES de jugar GTA 6 #Shorts",
  desc="Cinco consejos para empezar GTA 6: si te arrestan o mueres pierdes el efectivo que llevas; en el cuarto de Jason puedes esconder dinero bajo las tablas sueltas del suelo; la policía recuerda tu aspecto, así que cámbiate de ropa y aléjate; en el mapa, los edificios azul oscuro tienen interior; y si le das un ratón a Dolores, la serpiente de Jason, mejora su Focus. Fuentes: guías de VGC, Beebom y GamenGuide (18-20 nov 2026).",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Consejos",
  tags=TAGS0 + ["que saber antes de gta 6", "gta 6 consejos", "gta 6 trucos", "gta 6 guía", "gta 6 principiantes", "gta 6 tips", "gta 6 dinero", "gta 6 policía", "gta 6 dolores"],
  beats=[
   dict(say="Antes de jugar GTA 6, mira esto. Te va a ahorrar dinero.", scene="beach", fx="title", text="*ANTES* DE JUGAR GTA 6", sfx="boom"),
   dict(say="Uno: si te arrestan o mueres, pierdes el efectivo que llevas encima.", scene="police", fx="num", n=1, text="PIERDES EL *EFECTIVO*", sfx="slam"),
   dict(say="Dos: en el cuarto de Jason puedes esconderlo bajo unas tablas sueltas del suelo.", scene="studio", fx="phone", app="TIP 2", items=[("DINERO", "Escóndelo bajo las tablas sueltas del cuarto de Jason"), ("OJO", "Al principio no hay banco: solo efectivo")], sfx="pop"),
   dict(say="Tres: la policía recuerda tu ropa. Cámbiate y aléjate de la zona.", scene="police", fx="num", n=3, text="CÁMBIATE DE *ROPA*", sfx="slam"),
   dict(say="Cuatro: en el mapa, los edificios azul oscuro tienen interior.", scene="map", fx="num", n=4, text="AZUL OSCURO = *SE ENTRA*", sfx="slam", pin=None),
   dict(say="Y cinco: dale un ratón a Dolores, la serpiente de Jason. Mejora su Focus.", scene="night", fx="phone", app="TIP 5", items=[("DOLORES", "La serpiente de Jason tiene hambre"), ("PREMIO", "Dale un ratón y sube su Focus")], sfx="pop"),
   dict(say="¿Cuál no sabías?", scene="beach", fx="title", text="¿CUÁL *NO SABÍAS*?", sfx="boom"),
   CTA,
  ]),
 dict(id="26_pc", title="¿Cómo jugar GTA 6 en PC? (sin piratear) #Shorts",
  desc="Rockstar no ha anunciado versión de PC de GTA 6 ni fecha. Los 'ports' que circulan son no oficiales y salen de archivos filtrados: el 24 de noviembre de 2026 GitHub publicó una denuncia de Take-Two contra un port no oficial y toda su red de 3.007 repositorios. La vía legal para verlo en tu PC es jugar en remoto desde tu propia consola (PS Remote Play o Xbox Remote Play desde Xbox Series), con tu copia del juego. Fuentes: gta6times (DMCA de GitHub y Xbox Wire) y tbreak.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6PC",
  tags=TAGS0 + ["como jugar gta 6 en pc", "gta 6 pc", "gta 6 pc fecha", "gta 6 port pc", "gta 6 remote play", "gta 6 pc oficial", "gta 6 take two", "como jugar gta 6 pc"],
  beats=[
   dict(say="¿Quieres jugar GTA 6 en PC? Cuidado.", scene="studio", fx="title", text="¿GTA 6 EN *PC*? CUIDADO", sfx="boom"),
   dict(say="Rockstar no ha anunciado versión de PC. Ni fecha.", scene="city", fx="list", items=[("no", "Versión PC"), ("no", "Fecha")], sfx="slam"),
   dict(say="Los ports que circulan no son oficiales. Salen de archivos filtrados.", scene="police", fx="stamp", text="NO OFICIAL", sfx="slam"),
   dict(say="Y Take-Two ya hizo tumbar tres mil siete repositorios en GitHub.", scene="police", fx="counter", label="REPOS TUMBADOS EN GITHUB", value=3007, roll=1.0, sub="24 nov · denuncia de Take-Two", sfx="riser"),
   dict(say="La vía legal: si tienes PS5 o Xbox Series, juega en remoto desde tu PC.", scene="studio", fx="list", items=[("ok", "PS Remote Play"), ("ok", "Xbox Remote Play")], sfx="pop"),
   dict(say="Eso sí: necesitas la consola y tu copia del juego.", scene="highway", fx="title", text="CONSOLA + *TU COPIA*", sfx="boom"),
   dict(say="¿Tú esperas la versión de PC?", scene="studio", fx="vs", a="ESPERO", b="CONSOLA", sfx="boom"),
   CTA,
  ]),
 dict(id="27_recortes", title="Lo que Rockstar QUITÓ de GTA 6 (y por qué) #Shorts",
  desc="Rob Nelson, productor de GTA 6 y codirector de Rockstar North, explicó en entrevistas con VGC y PC Games qué se quedó fuera del juego: los dardos y los bolos (según Nelson, no les dio tiempo), el tenis (estaba planeado pero no les convenció), ir al cine, arrastrarse por el suelo y fabricar objetos. La motosierra aparece en el mundo pero no se puede usar: Nelson dijo que era demasiado para este juego y para Jason y Lucía. Sí hay minigolf, billar y tiros a canasta. Fuentes: VGC y PC Games (vía thegta6news), 19-26 nov 2026.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Curiosidades",
  tags=TAGS0 + ["gta 6 curiosidades", "gta 6 contenido cortado", "gta 6 motosierra", "gta 6 dardos", "gta 6 bolos", "gta 6 minigolf", "gta 6 rob nelson", "gta 6 actividades", "gta 6 secretos"],
  beats=[
   dict(say="Esto lo quitaron de GTA 6. Y Rockstar explica por qué.", scene="police", fx="title", text="LO QUE *QUITARON* DE GTA 6", sfx="boom"),
   dict(say="Los dardos y los bolos: fuera. Según Rob Nelson, no les dio tiempo.", scene="city", fx="list", items=[("no", "Dardos"), ("no", "Bolos")], sfx="slam"),
   dict(say="El tenis estuvo planeado. Pero no los convenció.", scene="beach", fx="stamp", text="SIN TENIS", sfx="slam"),
   dict(say="Tampoco hay cine, ni arrastrarse por el suelo, ni fabricar objetos.", scene="studio", fx="list", items=[("no", "Ir al cine"), ("no", "Arrastrarse"), ("no", "Fabricar objetos")]),
   dict(say="¿Y la motosierra? Está en el mundo, pero no la puedes coger.", scene="night", fx="big", label="LA MOTOSIERRA", value="NO SE USA", sub="se ve, pero no se coge", sfx="boom"),
   dict(say="Nelson dijo que era demasiado. Hasta para Jason y Lucía.", scene="police", fx="title", text="«*DEMASIADO*» PARA JASON Y LUCÍA", sfx="slam"),
   dict(say="Lo que sí quedó: minigolf, billar y tiros a canasta.", scene="beach", fx="list", items=[("ok", "Minigolf"), ("ok", "Billar"), ("ok", "Tiros a canasta")], sfx="pop"),
   dict(say="¿Qué echas de menos tú?", scene="city", fx="title", text="¿QUÉ *ECHAS DE MENOS*?", sfx="boom"),
   CTA,
  ]),
 dict(id="28_actores", title="¿Quién es Lucía de GTA 6 en la vida real? #Shorts",
  desc="Según los créditos oficiales de Rockstar, Lucía Caminos es Manni L. Perez y Jason Duval es Dylan Rourke. En el reparto también están Bad Bunny (como Mitico Mario), Kodak Black y Sexyy Red (como ellos mismos), Roselyn Sánchez (Mia Caminos) y Bobby Moynihan (Cal). Manni L. Perez está nominada a Mejor Actuación en The Game Awards, el 10 de diciembre de 2026. Fuentes: créditos de Rockstar y Xbox Wire (vía gta6times).",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #JasonYLucia",
  tags=TAGS0 + ["lucia gta 6 actriz", "quien es lucia gta 6", "manni l perez", "dylan rourke", "gta 6 actores", "gta 6 reparto", "gta 6 bad bunny", "jason y lucia", "gta 6 voces"],
  beats=[
   dict(say="¿Quién es Lucía de GTA 6 en la vida real?", scene="beach", fx="title", text="¿QUIÉN ES *LUCÍA* EN LA VIDA REAL?", sfx="boom"),
   dict(say="Se llama Manni L. Perez. Lo dicen los créditos de Rockstar.", scene="city", fx="big", label="LUCÍA CAMINOS", value="MANNI L. PEREZ", sub="según los créditos de Rockstar", sfx="boom"),
   dict(say="¿Y Jason Duval? Es Dylan Rourke.", scene="highway", fx="vs", a="DYLAN ROURKE", b="MANNI L. PEREZ", sfx="boom"),
   dict(say="Y hay caras conocidas: Bad Bunny es Mitico Mario.", scene="studio", fx="big", label="BAD BUNNY ES", value="MITICO MARIO", sub="sí, está en el juego", sfx="boom"),
   dict(say="Kodak Black y Sexyy Red salen como ellos mismos.", scene="city", fx="list", items=[("star", "Kodak Black"), ("star", "Sexyy Red")], sfx="pop"),
   dict(say="Roselyn Sánchez es Mia Caminos. Y Bobby Moynihan es Cal.", scene="beach", fx="list", items=[("star", "Roselyn Sánchez · Mia"), ("star", "Bobby Moynihan · Cal")], sfx="pop"),
   dict(say="Y ojo: Manni está nominada en The Game Awards, el 10 de diciembre.", scene="night", fx="timeline", points=[("19 NOV", "GTA 6"), ("10 DIC", "PREMIOS")], sfx="riser"),
   dict(say="¿Merece ganar?", scene="studio", fx="vs", a="SÍ", b="NO", sfx="boom"),
   CTA,
  ]),
 dict(id="29_pelicula", title="¿Habrá película de GTA 6? Esto se sabe #Shorts",
  desc="Según un reportaje de The Ankler (18 nov 2026), con fuentes anónimas de Hollywood, Rockstar sigue sin interés en llevar GTA al cine, aunque estaría más abierta a una película o serie de Red Dead; un agente habló de más de 100 millones de dólares solo por los derechos. Rockstar no ha hecho ninguna declaración: no hay acuerdo ni producción anunciados. Fuentes: The Ankler (vía thegta6news).",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #RedDead",
  tags=TAGS0 + ["gta 6 película", "pelicula de gta", "gta pelicula", "red dead pelicula", "gta 6 hollywood", "gta 6 serie", "rockstar pelicula", "gta 6 noticias", "red dead redemption"],
  beats=[
   dict(say="¿Película de GTA 6? Hollywood lo intentó.", scene="city", fx="title", text="¿*PELÍCULA* DE GTA 6?", sfx="boom"),
   dict(say="Según The Ankler, Rockstar sigue sin querer llevar GTA al cine.", scene="police", fx="stamp", text="NO", sfx="slam"),
   dict(say="Lo publicaron el dieciocho de noviembre. Un día antes del lanzamiento.", scene="highway", fx="timeline", points=[("18 NOV", "REPORTAJE"), ("19 NOV", "GTA 6")], sfx="riser"),
   dict(say="Pero con Red Dead, dicen, estarían más abiertos. Película o serie.", scene="beach", fx="big", label="SEGÚN SUS FUENTES", value="RED DEAD", sub="más abiertos a cine o serie", sfx="boom"),
   dict(say="Un agente habló de más de cien millones de dólares, solo por los derechos.", scene="studio", fx="counter", label="DERECHOS DE RED DEAD", value=100, roll=1.0, prefix="+$", suffix=" M", sub="cifra que se barajó · según un agente", sfx="riser"),
   dict(say="Ojo: Rockstar no ha dicho nada. No hay acuerdo ni producción.", scene="police", fx="list", items=[("q", "Acuerdo"), ("q", "Producción"), ("q", "Fecha")]),
   dict(say="¿Quién debería hacer de Jason?", scene="city", fx="title", text="¿QUIÉN HARÍA DE *JASON*?", sfx="boom"),
   CTA,
  ]),
]

PRON = [
 ("Digital Foundry", "díyital fáundri"), ("1440p", "mil cuatrocientos cuarenta pe"), ("720p", "setecientos veinte pe"), ("FPS", "efe pe ese"),
 ("Twitch", "tuich"), ("YouTube", "yutub"), ("Kick", "kik"), ("GitHub", "guit jab"), ("Remote Play", "rimóut plei"),
 ("Manni L. Perez", "mani ele pérez"), ("Manni", "mani"), ("Dylan Rourke", "dílan rourk"), ("Kodak Black", "kódak blak"), ("Sexyy Red", "séxi red"),
 ("Bobby Moynihan", "bóbi móinijan"), ("Mitico Mario", "mítico mario"), ("The Game Awards", "de guéim awords"), ("The Ankler", "di ánkler"),
 ("Red Dead", "red ded"), ("Sony", "sóni"), ("Dolores", "dolores"), ("Focus", "fócus"), ("ports", "ports"),
] + PRON

# ---------------- Vídeo extra 2026-11-30: segundo parche, 1.003.000 / Title Update 930.087.001 ----------------
VIDEOS2.append(
 dict(id="30_parche2", title="¿Qué arregla la NUEVA actualización de GTA 6? #Shorts",
  desc="El 30 de noviembre de 2026 llegó el segundo gran parche de GTA 6: versión 1.003.000 (Title Update 930.087.001) en PS5 y Xbox Series X|S, repartido por fases. Según las notas de Rockstar trae más de cien arreglos: el clima que se quedaba atascado o cambiaba de golpe, misiones bloqueadas o que no aparecían en todos los capítulos, pantallas negras, cierres del juego, el framerate en Xbox Series tras Quick Resume, carreteras borrosas y el GPS. Descarga de unos 1,2 GB en PS5 y 2,3 GB en Xbox. Fuentes: Game Rant, VICE, GamingBible y Kotaku.",
  hashtags="#GTA6 #GTAVI #GTA6Español #Shorts #GTA6Parche",
  tags=TAGS0 + ["gta 6 parche", "gta 6 actualización", "nueva actualizacion gta 6", "gta 6 update", "gta 6 1.003", "gta 6 notas del parche", "gta 6 clima", "gta 6 lluvia", "gta 6 huracanes", "gta 6 errores", "gta 6 noticias"],
  beats=[
   dict(say="¿Qué arregla la nueva actualización de GTA 6?", scene="studio", fx="title", text="¿QUÉ ARREGLA EL *NUEVO PARCHE*?", sfx="boom"),
   dict(say="Salió hoy: la versión uno punto cero cero tres. En PS5 y Xbox Series.", scene="city", fx="big", label="30 NOV · SEGUNDO PARCHE", value="1.003", sub="PS5 · Xbox Series X|S", sfx="boom"),
   dict(say="Y trae más de cien arreglos, según las notas de Rockstar.", scene="studio", fx="counter", label="ARREGLOS", value=100, roll=0.9, prefix="+", sub="según las notas de Rockstar", sfx="riser"),
   dict(say="Lo más esperado: el clima de Leonida ya no se queda atascado.", scene="night", fx="phone", app="ROCKSTAR", items=[("CLIMA", "Ya no se queda atascado ni cambia de golpe"), ("LEONIDA", "Vuelve el ciclo del tiempo")], sfx="pop"),
   dict(say="También misiones que no aparecían o te bloqueaban, pantallas negras y cierres.", scene="police", fx="list", items=[("ok", "Misiones bloqueadas"), ("ok", "Pantallas negras"), ("ok", "Cierres del juego")], sfx="slam"),
   dict(say="En Xbox, los FPS al volver con Quick Resume. Y también carreteras borrosas y el GPS.", scene="highway", fx="list", items=[("ok", "FPS en Xbox"), ("ok", "Carreteras borrosas"), ("ok", "GPS")]),
   dict(say="Pesa uno coma dos gigas en PS5 y dos coma tres en Xbox. Llega por fases.", scene="city", fx="bars", title="TAMAÑO EN *MB*", fmt="{} MB", bars=[("PS5", 1178), ("Xbox Series", 2340)], sfx="boom"),
   dict(say="¿Ya volvió la lluvia a tu Vice City?", scene="beach", fx="vs", a="SÍ", b="AÚN NO", sfx="boom"),
   CTA,
  ]))

PRON = [
 ("Quick Resume", "kuik risiúm"),
] + PRON
