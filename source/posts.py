# Artículos del blog. Cada artículo tiene versión en español y en inglés.
# body: HTML del cuerpo. Las imágenes usan rutas absolutas del sitio (/img/...).

POSTS = [
{
 "slug": "triangulo-de-exposicion",
 "date": "2026-10-28",
 "image": "dorado",
 "es": {
  "title": "Triángulo de exposición: apertura, velocidad e ISO explicados simple",
  "desc": "Qué son la apertura, la velocidad de obturación y el ISO, cómo se compensan entre sí y en qué orden decidirlos. Sirve para cualquier cámara.",
  "cat": "Fundamentos",
  "body": """
<p class="lead">Una foto es luz que llega al sensor. Para controlar cuánta luz entra, cualquier cámara tiene tres ajustes: la <strong>apertura</strong>, la <strong>velocidad de obturación</strong> y el <strong>ISO</strong>. Juntos forman lo que se llama el triángulo de exposición.</p>
<p>Los tres hacen lo mismo, dar más o menos luz, pero cada uno tiene un efecto secundario distinto sobre la imagen. Entender ese efecto es lo que separa una foto correcta de una foto pensada.</p>

<h2>1. La apertura: cuánta luz entra y qué queda nítido</h2>
<p>La apertura es el tamaño del agujero del diafragma, dentro del lente. Se expresa con la letra <strong>f</strong> y un número: f/2.8, f/5.6, f/11.</p>
<ul>
<li><strong>Número bajo (f/1.8, f/2.8)</strong>: diafragma muy abierto. Entra mucha luz y el fondo sale desenfocado.</li>
<li><strong>Número alto (f/11, f/16)</strong>: diafragma cerrado. Entra poca luz y casi todo queda nítido, de adelante hacia atrás.</li>
</ul>
<p>Que un número más chico signifique más luz confunde a todo el mundo al principio. Pensalo como una fracción: f/2 es un agujero más grande que f/16.</p>
<p><strong>Efecto secundario: la profundidad de campo.</strong> Es la franja de la imagen que se ve nítida. Una apertura abierta la achica, y eso separa al sujeto del fondo. Una apertura cerrada la agranda, y eso sirve para paisajes y calles donde querés todo definido.</p>

<h2>2. La velocidad de obturación: cuánto tiempo entra la luz</h2>
<p>Es el tiempo que el obturador queda abierto. Se mide en segundos o fracciones: 1/1000, 1/125, 1/30, 2".</p>
<ul>
<li><strong>Velocidad alta (1/1000 o más)</strong>: congela el movimiento. Una ola rompiendo, un surfista, un pájaro en vuelo.</li>
<li><strong>Velocidad baja (1/30 o menos)</strong>: lo que se mueve sale barrido. Sirve para el agua sedosa o las luces de los autos de noche, pero con trípode.</li>
</ul>
<p><strong>Efecto secundario: el movimiento.</strong> Tanto el del sujeto como el tuyo. Con la cámara en la mano, una referencia práctica es no bajar de 1 dividido la distancia focal: con un lente de 50 mm, no menos de 1/50. Si la cámara o el lente tienen estabilizador, se puede bajar algo más, pero el estabilizador no frena a un sujeto que se mueve.</p>

<figure class="fig"><img src="/img/ola-spray.jpg" alt="Ola rompiendo con el spray levantado por el viento en Praia do Norte, Nazaré." loading="lazy" width="1440" height="960"><figcaption>Para congelar el agua y el spray hace falta una velocidad alta. Praia do Norte, Nazaré.</figcaption></figure>

<h2>3. El ISO: cuánto se amplifica la señal</h2>
<p>El ISO indica cuánto se amplifica la luz que capta el sensor. ISO 100 es la sensibilidad base de muchas cámaras; ISO 3200 la amplifica 32 veces.</p>
<ul>
<li><strong>ISO bajo (100–400)</strong>: imagen limpia. Para días de sol o con trípode.</li>
<li><strong>ISO alto (1600 o más)</strong>: permite sacar con poca luz, a costa de grano.</li>
</ul>
<p><strong>Efecto secundario: el ruido.</strong> A más ISO, más grano y menos detalle en las sombras. Cuánto ISO tolera cada cámara depende del sensor: las de cuadro completo suelen aguantar más que las de sensor chico o los celulares. La regla general es usar el ISO más bajo que la situación permita.</p>

<h2>Cómo se compensan: los pasos</h2>
<p>Cada uno de los tres ajustes se mueve en <strong>pasos</strong>. Un paso duplica o reduce a la mitad la luz.</p>
<div class="table-wrap"><table>
<thead><tr><th>Ajuste</th><th>Valores en pasos completos (de más luz a menos luz)</th></tr></thead>
<tbody>
<tr><td>Apertura</td><td>f/1.4 · f/2 · f/2.8 · f/4 · f/5.6 · f/8 · f/11 · f/16</td></tr>
<tr><td>Velocidad</td><td>1/30 · 1/60 · 1/125 · 1/250 · 1/500 · 1/1000 · 1/2000</td></tr>
<tr><td>ISO</td><td>3200 · 1600 · 800 · 400 · 200 · 100</td></tr>
</tbody></table></div>
<p>La clave es que se pueden intercambiar. Si cerrás la apertura un paso, perdés la mitad de la luz, y la recuperás alargando la velocidad un paso o subiendo el ISO un paso. Estas tres combinaciones dan <strong>la misma exposición</strong>:</p>
<div class="table-wrap"><table>
<thead><tr><th>Apertura</th><th>Velocidad</th><th>ISO</th><th>Qué cambia en la foto</th></tr></thead>
<tbody>
<tr><td>f/8</td><td>1/250</td><td>100</td><td>Punto de partida</td></tr>
<tr><td>f/5.6</td><td>1/500</td><td>100</td><td>Fondo más desenfocado, movimiento más congelado</td></tr>
<tr><td>f/11</td><td>1/250</td><td>200</td><td>Más profundidad de campo, algo más de ruido</td></tr>
</tbody></table></div>
<p>La luz que llega es la misma. Lo que cambia es el aspecto de la imagen. Ahí está la decisión del fotógrafo.</p>

<h2>En qué orden decidir</h2>
<ol>
<li><strong>Preguntate qué querés mostrar.</strong> Si importa el fondo (desenfocado o nítido), la prioridad es la apertura. Si importa el movimiento (congelado o barrido), la prioridad es la velocidad.</li>
<li><strong>Fijá ese ajuste</strong> y elegí el otro para que la exposición cierre.</li>
<li><strong>Usá el ISO como último recurso</strong>: lo más bajo posible, y subilo solo cuando la apertura y la velocidad ya no te dan margen.</li>
</ol>

<h2>Puntos de partida para situaciones comunes</h2>
<div class="table-wrap"><table>
<thead><tr><th>Situación</th><th>Prioridad</th><th>Ajustes orientativos</th></tr></thead>
<tbody>
<tr><td>Retrato en la calle</td><td>Desenfocar el fondo</td><td>f/2.8–f/4 · 1/250 o más · ISO automático</td></tr>
<tr><td>Paisaje o calle de día</td><td>Todo nítido</td><td>f/8–f/11 · la velocidad que dé · ISO 100</td></tr>
<tr><td>Olas, surf o deporte</td><td>Congelar</td><td>1/1000–1/2000 · apertura abierta · ISO el necesario</td></tr>
<tr><td>Atardecer</td><td>No quemar el cielo</td><td>f/8 · ISO 100 · medir sobre el cielo</td></tr>
<tr><td>Ciudad de noche</td><td>Luces y detalle</td><td>Trípode · f/8 · ISO 100 · varios segundos</td></tr>
</tbody></table></div>
<p>Son puntos de partida, no reglas. Cada escena tiene su luz, y el histograma de la cámara te dice si te acercaste.</p>

<h2>Una referencia sin fotómetro: la regla del sol 16</h2>
<p>En un día de sol pleno, con la apertura en f/16, la velocidad correcta es aproximadamente 1 dividido el ISO. Con ISO 100, 1/100 (o 1/125, el valor más cercano). Sirve para entender la lógica de los pasos y para comprobar si la cámara está midiendo bien.</p>

<h2>Ejercicio para practicar</h2>
<p>Elegí una escena con un sujeto cerca y un fondo lejos: una planta, una persona, un poste. Sacá la misma foto tres veces, en el modo de prioridad de apertura, a <strong>f/4</strong>, <strong>f/8</strong> y <strong>f/16</strong>. Después compará cuánto se desenfoca el fondo y mirá qué velocidad eligió la cámara en cada caso. En diez minutos vas a entender el triángulo mejor que leyendo cualquier manual.</p>
<p class="next">Siguiente lectura: <a href="/blog/modos-de-la-camara/">Modos de la cámara: cuándo usar A, S, M y P</a>.</p>
"""
 },
 "en": {
  "title": "The exposure triangle: aperture, shutter speed and ISO explained simply",
  "desc": "What aperture, shutter speed and ISO are, how they trade off against each other and in what order to set them. Works with any camera.",
  "cat": "Fundamentals",
  "body": """
<p class="lead">A photograph is light reaching a sensor. To control how much light gets in, every camera has three settings: <strong>aperture</strong>, <strong>shutter speed</strong> and <strong>ISO</strong>. Together they form what is called the exposure triangle.</p>
<p>All three do the same thing, add or remove light, but each one has a different side effect on the image. Understanding that side effect is what separates a correct photo from a considered one.</p>

<h2>1. Aperture: how much light gets in and what stays sharp</h2>
<p>Aperture is the size of the opening in the lens diaphragm. It is written with the letter <strong>f</strong> and a number: f/2.8, f/5.6, f/11.</p>
<ul>
<li><strong>Low number (f/1.8, f/2.8)</strong>: wide open. A lot of light gets in and the background goes soft.</li>
<li><strong>High number (f/11, f/16)</strong>: closed down. Little light gets in and almost everything is sharp, front to back.</li>
</ul>
<p>A smaller number meaning more light confuses everyone at first. Think of it as a fraction: f/2 is a bigger opening than f/16.</p>
<p><strong>Side effect: depth of field.</strong> This is the band of the image that looks sharp. A wide aperture makes it shallow, which separates the subject from the background. A narrow aperture makes it deep, which suits landscapes and streets where you want everything defined.</p>

<h2>2. Shutter speed: how long the light comes in</h2>
<p>This is the time the shutter stays open, measured in seconds or fractions: 1/1000, 1/125, 1/30, 2".</p>
<ul>
<li><strong>Fast (1/1000 or faster)</strong>: freezes motion. A breaking wave, a surfer, a bird in flight.</li>
<li><strong>Slow (1/30 or slower)</strong>: anything that moves turns into a blur. Good for silky water or car light trails at night, but on a tripod.</li>
</ul>
<p><strong>Side effect: motion.</strong> Both the subject's and yours. Handheld, a practical guide is not to go slower than 1 over the focal length: with a 50 mm lens, no slower than 1/50. Stabilization in the camera or lens lets you go a bit slower, but it does not stop a moving subject.</p>

<figure class="fig"><img src="/img/ola-spray.jpg" alt="A wave breaking with spray lifted by the wind at Praia do Norte, Nazaré." loading="lazy" width="1440" height="960"><figcaption>Freezing the water and spray takes a fast shutter speed. Praia do Norte, Nazaré.</figcaption></figure>

<h2>3. ISO: how much the signal is amplified</h2>
<p>ISO tells you how much the light captured by the sensor is amplified. ISO 100 is the base sensitivity of many cameras; ISO 3200 amplifies it 32 times.</p>
<ul>
<li><strong>Low ISO (100–400)</strong>: clean image. For sunny days or a tripod.</li>
<li><strong>High ISO (1600 and up)</strong>: lets you shoot in low light, at the cost of grain.</li>
</ul>
<p><strong>Side effect: noise.</strong> The higher the ISO, the more grain and the less detail in the shadows. How much ISO a camera can handle depends on its sensor: full-frame cameras usually cope better than small-sensor cameras or phones. The general rule is to use the lowest ISO the situation allows.</p>

<h2>How they trade off: stops</h2>
<p>Each of the three settings moves in <strong>stops</strong>. One stop doubles or halves the light.</p>
<div class="table-wrap"><table>
<thead><tr><th>Setting</th><th>Full-stop values (from more light to less light)</th></tr></thead>
<tbody>
<tr><td>Aperture</td><td>f/1.4 · f/2 · f/2.8 · f/4 · f/5.6 · f/8 · f/11 · f/16</td></tr>
<tr><td>Shutter</td><td>1/30 · 1/60 · 1/125 · 1/250 · 1/500 · 1/1000 · 1/2000</td></tr>
<tr><td>ISO</td><td>3200 · 1600 · 800 · 400 · 200 · 100</td></tr>
</tbody></table></div>
<p>The key is that they are interchangeable. Close the aperture one stop and you lose half the light; you get it back by slowing the shutter one stop or raising the ISO one stop. These three combinations give <strong>the same exposure</strong>:</p>
<div class="table-wrap"><table>
<thead><tr><th>Aperture</th><th>Shutter</th><th>ISO</th><th>What changes in the photo</th></tr></thead>
<tbody>
<tr><td>f/8</td><td>1/250</td><td>100</td><td>Starting point</td></tr>
<tr><td>f/5.6</td><td>1/500</td><td>100</td><td>Softer background, motion more frozen</td></tr>
<tr><td>f/11</td><td>1/250</td><td>200</td><td>More depth of field, slightly more noise</td></tr>
</tbody></table></div>
<p>The amount of light is the same. What changes is how the image looks. That is the photographer's decision.</p>

<h2>In what order to decide</h2>
<ol>
<li><strong>Ask yourself what you want to show.</strong> If the background matters (soft or sharp), aperture comes first. If motion matters (frozen or blurred), shutter speed comes first.</li>
<li><strong>Set that one</strong> and choose the other so the exposure works.</li>
<li><strong>Use ISO as the last resort</strong>: as low as possible, raised only when aperture and shutter leave you no room.</li>
</ol>

<h2>Starting points for common situations</h2>
<div class="table-wrap"><table>
<thead><tr><th>Situation</th><th>Priority</th><th>Suggested settings</th></tr></thead>
<tbody>
<tr><td>Street portrait</td><td>Soft background</td><td>f/2.8–f/4 · 1/250 or faster · auto ISO</td></tr>
<tr><td>Landscape or street by day</td><td>Everything sharp</td><td>f/8–f/11 · whatever shutter results · ISO 100</td></tr>
<tr><td>Waves, surf or sport</td><td>Freeze</td><td>1/1000–1/2000 · wide aperture · ISO as needed</td></tr>
<tr><td>Sunset</td><td>Keep the sky from blowing out</td><td>f/8 · ISO 100 · meter on the sky</td></tr>
<tr><td>City at night</td><td>Lights and detail</td><td>Tripod · f/8 · ISO 100 · several seconds</td></tr>
</tbody></table></div>
<p>These are starting points, not rules. Every scene has its own light, and the camera's histogram tells you whether you got close.</p>

<h2>A reference without a light meter: the sunny 16 rule</h2>
<p>On a bright sunny day, at f/16, the correct shutter speed is roughly 1 over the ISO. At ISO 100, 1/100 (or 1/125, the nearest value). It is a good way to understand how stops work and to check whether your camera is metering correctly.</p>

<h2>Practice exercise</h2>
<p>Pick a scene with a nearby subject and a distant background: a plant, a person, a post. Take the same photo three times in aperture priority mode, at <strong>f/4</strong>, <strong>f/8</strong> and <strong>f/16</strong>. Then compare how soft the background gets and look at which shutter speed the camera chose each time. In ten minutes you will understand the triangle better than from any manual.</p>
<p class="next">Read next: <a href="/en/blog/modos-de-la-camara/">Camera modes: when to use A, S, M and P</a>.</p>
"""
 },
},
{
 "slug": "modos-de-la-camara",
 "date": "2026-10-28",
 "image": "forte-bruma",
 "es": {
  "title": "Modos de la cámara: cuándo usar A, S, M y P (Av y Tv en Canon)",
  "desc": "Qué hace cada modo de disparo, cómo se llama en Sony, Canon, Nikon y Fujifilm, y cuál conviene en cada situación para dejar el automático.",
  "cat": "Fundamentos",
  "body": """
<p class="lead">El dial de modos es lo primero que asusta de una cámara nueva. En realidad dice algo simple: <strong>quién decide cada ajuste</strong>, vos o la cámara.</p>
<p>Este artículo parte del <a href="/blog/triangulo-de-exposicion/">triángulo de exposición</a>. Si todavía no está claro qué hacen la apertura, la velocidad y el ISO, conviene leerlo primero.</p>

<h2>Cómo se llama cada modo según la marca</h2>
<div class="table-wrap"><table>
<thead><tr><th>Modo</th><th>Sony</th><th>Nikon</th><th>Canon</th><th>Fujifilm</th></tr></thead>
<tbody>
<tr><td>Prioridad de apertura</td><td>A</td><td>A</td><td>Av</td><td>A en el dial de velocidad</td></tr>
<tr><td>Prioridad de velocidad</td><td>S</td><td>S</td><td>Tv</td><td>A en el anillo de apertura</td></tr>
<tr><td>Manual</td><td>M</td><td>M</td><td>M</td><td>Los dos ajustes en valores fijos</td></tr>
<tr><td>Programa</td><td>P</td><td>P</td><td>P</td><td>Los dos en A</td></tr>
</tbody></table></div>
<p>En muchas Fujifilm no hay dial de modos: se elige con el dial de velocidad y el anillo de apertura. Poner uno en <strong>A</strong> significa que la cámara calcula ese valor. En los celulares, el modo "Pro" o "Manual" da acceso a la velocidad y al ISO; la apertura suele ser fija.</p>

<h2>Automático: por qué conviene dejarlo</h2>
<p>En automático la cámara elige todo, y casi siempre logra una foto bien expuesta. El problema es que no sabe qué querés mostrar: no sabe si el fondo tiene que desenfocarse o si la ola tiene que quedar congelada. Elige un promedio seguro. Además, en muchas cámaras el automático bloquea el formato RAW y otros ajustes.</p>

<h2>P · Programa</h2>
<p>La cámara elige la apertura y la velocidad, pero vos controlás el ISO, la compensación de exposición y el resto. En la mayoría de las cámaras, girando una rueda cambiás la combinación sin cambiar la exposición.</p>
<p><strong>Cuándo usarlo:</strong> para fotos rápidas donde lo único que importa es no perder el momento. Es un buen paso intermedio, pero conviene no quedarse ahí.</p>

<h2>A / Av · Prioridad de apertura</h2>
<p>Vos elegís la apertura y la cámara calcula la velocidad. Es el modo que más usan los fotógrafos, porque la apertura define el aspecto de la imagen: cuánto se desenfoca el fondo.</p>
<p><strong>Cuándo usarlo:</strong> retratos, calle, paisaje, viaje. Casi todo lo que no se mueve rápido.</p>
<p><strong>Lo que hay que vigilar:</strong> la velocidad que elige la cámara. Si con poca luz baja de 1/60, la foto puede salir movida. La solución es abrir el diafragma o subir el ISO, o configurar el ISO automático con una velocidad mínima, una opción que tienen muchas cámaras.</p>

<h2>S / Tv · Prioridad de velocidad</h2>
<p>Vos elegís la velocidad y la cámara calcula la apertura. Sirve cuando el movimiento es lo principal.</p>
<p><strong>Cuándo usarlo:</strong> surf, olas, deporte, animales, autos. También para lo contrario: velocidades lentas para barrer el agua o las luces.</p>
<p><strong>Lo que hay que vigilar:</strong> si pedís una velocidad muy alta con poca luz, la cámara abre el diafragma al máximo y, si no alcanza, la foto sale oscura. Ahí entra el ISO.</p>

<figure class="fig"><img src="/img/forte-bruma.jpg" alt="Olas grandes rompiendo frente al Forte de São Miguel Arcanjo en Nazaré, con la bruma cubriendo el acantilado." loading="lazy" width="1440" height="960"><figcaption>En un día de olas, la prioridad es la velocidad. Forte de São Miguel Arcanjo, Nazaré.</figcaption></figure>

<h2>M · Manual</h2>
<p>Vos elegís la apertura y la velocidad. La cámara te muestra un indicador de exposición, una escala de −3 a +3, que te dice si la foto va a salir clara u oscura.</p>
<p><strong>Cuándo usarlo:</strong> cuando la luz no cambia y querés resultados idénticos en toda la serie. Fotografía nocturna con trípode, estudio, flash, panorámicas, o escenas donde el fotómetro se engaña.</p>
<p><strong>Un truco útil: manual con ISO automático.</strong> Fijás la apertura y la velocidad, que son las que definen la imagen, y dejás que el ISO se ajuste solo a la luz. Para surf funciona muy bien: 1/2000 fijo para congelar, la apertura que quieras, y el ISO acompaña cuando pasa una nube.</p>

<h2>La compensación de exposición</h2>
<p>En los modos P, A y S la cámara decide la exposición midiendo la luz, y a veces se equivoca. El botón o la rueda marcados con <strong>+/−</strong> le dicen "más clara" o "más oscura".</p>
<ul>
<li><strong>Escenas muy claras</strong> (playa, espuma, nieve): la cámara las oscurece porque cree que hay demasiada luz. Corregí con <strong>+0,7 o +1</strong>.</li>
<li><strong>Escenas oscuras o atardeceres</strong>: la cámara intenta aclararlas y quema el cielo. Corregí con <strong>−0,7 o −1</strong>.</li>
</ul>
<p>Después de usarla, volvé a 0. Olvidarla en −1 es uno de los errores más comunes: todas las fotos siguientes salen oscuras.</p>

<h2>Por dónde empezar</h2>
<ol>
<li><strong>Primeras semanas: A / Av.</strong> Aprendés a decidir la profundidad de campo y a mirar qué velocidad elige la cámara.</li>
<li><strong>Cuando fotografíes movimiento: S / Tv.</strong></li>
<li><strong>Cuando ya entiendas los pasos: M</strong>, primero con ISO automático y después con todo fijo.</li>
</ol>

<h2>Ejercicio para practicar</h2>
<p>Buscá algo que se mueva de forma constante: una fuente de agua, autos pasando, gente caminando. En modo S / Tv, sacá la misma escena a <strong>1/1000</strong>, <strong>1/125</strong> y <strong>1/15</strong>. Mirá cómo cambia el movimiento y qué apertura e ISO eligió la cámara en cada caso. Después repetí en M, ajustando vos todo.</p>
<p class="next">Lectura anterior: <a href="/blog/triangulo-de-exposicion/">Triángulo de exposición: apertura, velocidad e ISO</a>. Siguiente: <a href="/blog/como-leer-el-histograma/">Cómo leer el histograma</a>.</p>
"""
 },
 "en": {
  "title": "Camera modes: when to use A, S, M and P (Av and Tv on Canon)",
  "desc": "What each shooting mode does, what it is called on Sony, Canon, Nikon and Fujifilm, and which one to use in each situation to get off auto.",
  "cat": "Fundamentals",
  "body": """
<p class="lead">The mode dial is the first thing that intimidates people about a new camera. It actually says something simple: <strong>who decides each setting</strong>, you or the camera.</p>
<p>This article builds on the <a href="/en/blog/triangulo-de-exposicion/">exposure triangle</a>. If it is not yet clear what aperture, shutter speed and ISO do, read that first.</p>

<h2>What each mode is called by brand</h2>
<div class="table-wrap"><table>
<thead><tr><th>Mode</th><th>Sony</th><th>Nikon</th><th>Canon</th><th>Fujifilm</th></tr></thead>
<tbody>
<tr><td>Aperture priority</td><td>A</td><td>A</td><td>Av</td><td>A on the shutter dial</td></tr>
<tr><td>Shutter priority</td><td>S</td><td>S</td><td>Tv</td><td>A on the aperture ring</td></tr>
<tr><td>Manual</td><td>M</td><td>M</td><td>M</td><td>Both set to fixed values</td></tr>
<tr><td>Program</td><td>P</td><td>P</td><td>P</td><td>Both on A</td></tr>
</tbody></table></div>
<p>Many Fujifilm cameras have no mode dial: you choose with the shutter speed dial and the aperture ring. Setting either one to <strong>A</strong> means the camera works out that value. On phones, "Pro" or "Manual" mode gives you shutter speed and ISO; the aperture is usually fixed.</p>

<h2>Auto: why it is worth leaving</h2>
<p>In auto the camera picks everything, and it almost always gets a well-exposed photo. The problem is that it does not know what you want to show: whether the background should go soft or the wave should be frozen. It picks a safe average. On many cameras, auto also locks out RAW and other settings.</p>

<h2>P · Program</h2>
<p>The camera picks aperture and shutter speed, but you control ISO, exposure compensation and everything else. On most cameras, turning a dial shifts the combination without changing the exposure.</p>
<p><strong>When to use it:</strong> quick shots where the only thing that matters is not missing the moment. It is a good intermediate step, but do not stay there.</p>

<h2>A / Av · Aperture priority</h2>
<p>You choose the aperture and the camera works out the shutter speed. It is the mode photographers use most, because aperture defines the look of the image: how soft the background gets.</p>
<p><strong>When to use it:</strong> portraits, street, landscape, travel. Almost anything that is not moving fast.</p>
<p><strong>What to watch:</strong> the shutter speed the camera picks. If it drops below 1/60 in low light, the photo may come out blurred. Open the aperture or raise the ISO, or set auto ISO with a minimum shutter speed, an option many cameras offer.</p>

<h2>S / Tv · Shutter priority</h2>
<p>You choose the shutter speed and the camera works out the aperture. Use it when motion is the main thing.</p>
<p><strong>When to use it:</strong> surf, waves, sport, animals, cars. Also for the opposite: slow speeds to blur water or lights.</p>
<p><strong>What to watch:</strong> if you ask for a very fast speed in low light, the camera opens the aperture all the way and, if that is not enough, the photo comes out dark. That is where ISO comes in.</p>

<figure class="fig"><img src="/img/forte-bruma.jpg" alt="Big waves breaking in front of the Forte de São Miguel Arcanjo in Nazaré, with spray covering the cliff." loading="lazy" width="1440" height="960"><figcaption>On a big wave day, shutter speed comes first. Forte de São Miguel Arcanjo, Nazaré.</figcaption></figure>

<h2>M · Manual</h2>
<p>You choose both aperture and shutter speed. The camera shows an exposure indicator, a scale from −3 to +3, that tells you whether the photo will come out bright or dark.</p>
<p><strong>When to use it:</strong> when the light is not changing and you want identical results across a series. Night photography on a tripod, studio, flash, panoramas, or scenes that fool the meter.</p>
<p><strong>A useful trick: manual with auto ISO.</strong> You fix aperture and shutter speed, the two that define the image, and let ISO follow the light. It works very well for surf: 1/2000 fixed to freeze the action, whatever aperture you want, and ISO adjusts when a cloud passes.</p>

<h2>Exposure compensation</h2>
<p>In P, A and S the camera decides the exposure by metering the light, and sometimes it gets it wrong. The button or dial marked <strong>+/−</strong> tells it "brighter" or "darker".</p>
<ul>
<li><strong>Very bright scenes</strong> (beach, white water, snow): the camera darkens them because it thinks there is too much light. Correct with <strong>+0.7 or +1</strong>.</li>
<li><strong>Dark scenes or sunsets</strong>: the camera tries to brighten them and blows out the sky. Correct with <strong>−0.7 or −1</strong>.</li>
</ul>
<p>Set it back to 0 afterwards. Leaving it at −1 is one of the most common mistakes: every photo after that comes out dark.</p>

<h2>Where to start</h2>
<ol>
<li><strong>First few weeks: A / Av.</strong> You learn to decide depth of field and to watch which shutter speed the camera picks.</li>
<li><strong>When you shoot motion: S / Tv.</strong></li>
<li><strong>Once you understand stops: M</strong>, first with auto ISO, then with everything fixed.</li>
</ol>

<h2>Practice exercise</h2>
<p>Find something that moves steadily: a fountain, passing cars, people walking. In S / Tv, shoot the same scene at <strong>1/1000</strong>, <strong>1/125</strong> and <strong>1/15</strong>. See how the motion changes and which aperture and ISO the camera chose each time. Then repeat in M, setting everything yourself.</p>
<p class="next">Previous: <a href="/en/blog/triangulo-de-exposicion/">The exposure triangle: aperture, shutter speed and ISO</a>. Next: <a href="/en/blog/como-leer-el-histograma/">How to read a histogram</a>.</p>
"""
 },
},
{
 "slug": "como-leer-el-histograma",
 "date": "2026-11-03",
 "image": "forte-dorado",
 "es": {
  "title": "Cómo leer el histograma: la herramienta para no quemar ni empastar una foto",
  "desc": "Qué muestra el histograma de la cámara, cómo detectar luces quemadas y sombras empastadas, y cuándo una montaña pegada a un borde está bien. Sirve para cualquier cámara.",
  "cat": "Fundamentos",
  "body": """
<p class="lead">La pantalla de la cámara engaña. Con sol se ve oscura, de noche se ve brillante, y una foto que parece bien en la mano puede estar quemada en la computadora. El histograma no depende de la pantalla ni de la luz que haya alrededor: es la forma más confiable de saber si la exposición está bien.</p>
<p>Este artículo sigue a <a href="/blog/triangulo-de-exposicion/">Triángulo de exposición</a> y <a href="/blog/modos-de-la-camara/">Modos de la cámara</a>. Con el histograma sabés si los ajustes que elegiste funcionaron.</p>

<h2>Qué muestra</h2>
<p>El histograma es un gráfico de cuántos píxeles de la foto hay en cada nivel de brillo.</p>
<ul>
<li><strong>Eje horizontal</strong>: el brillo. A la izquierda, el negro puro. A la derecha, el blanco puro. En el medio, los tonos intermedios.</li>
<li><strong>Altura</strong>: cuántos píxeles tienen ese brillo. Una montaña alta en un punto significa que gran parte de la foto tiene ese tono.</li>
</ul>
<p>No muestra <em>dónde</em> está cada tono en la imagen, solo cuánto hay de cada uno. Un cielo claro y una pared blanca suman en el mismo lugar del gráfico.</p>

<div class="table-wrap"><table>
<thead><tr><th>Zona del gráfico</th><th>Qué representa</th><th>Ejemplos</th></tr></thead>
<tbody>
<tr><td>Borde izquierdo</td><td>Negros</td><td>Siluetas, noche, sombras profundas</td></tr>
<tr><td>Izquierda</td><td>Sombras</td><td>Árboles a contraluz, interiores</td></tr>
<tr><td>Centro</td><td>Medios tonos</td><td>Piel, pasto, cielo azul, asfalto</td></tr>
<tr><td>Derecha</td><td>Luces</td><td>Nubes, arena con sol</td></tr>
<tr><td>Borde derecho</td><td>Blancos</td><td>Espuma de las olas, el sol, la nieve</td></tr>
</tbody></table></div>

<h2>Los dos problemas que detecta</h2>
<p><strong>1. Luces quemadas.</strong> Si la montaña choca contra el borde derecho y se corta, una parte de la foto quedó en blanco puro, sin información. Es lo que pasa con un cielo de atardecer que sale blanco, o con la espuma de una ola sin textura. En edición no se recupera: no hay datos para recuperar.</p>
<p><strong>2. Sombras empastadas.</strong> Si la montaña choca contra el borde izquierdo, una parte quedó en negro puro. Se recupera un poco más que las luces, sobre todo en RAW, pero al aclararla aparece ruido.</p>
<p>Muchas cámaras tienen además una <strong>alerta de luces altas</strong>: al ver la foto, las zonas quemadas parpadean. Se activa en el menú de reproducción, con nombres como "Alerta de altas luces", "Destellos" o "Resaltar zonas quemadas", según la marca.</p>

<figure class="fig"><img src="/img/familia.jpg" alt="Familia caminando hacia el mar al atardecer en contraluz, en una calle de Nazaré." loading="lazy" width="1440" height="961"><figcaption>En un contraluz, la montaña se reparte hacia los dos bordes: sombras oscuras y el cielo cerca del blanco. Lo importante es que el sol sea lo único que toque el borde derecho. Nazaré.</figcaption></figure>

<h2>No existe un histograma correcto</h2>
<p>El error más común es pensar que la montaña tiene que estar centrada. No es así: el histograma correcto depende de la escena.</p>
<ul>
<li><strong>Escena clara</strong> (playa con sol, nieve, una pared blanca): la montaña va a la derecha, y está bien.</li>
<li><strong>Escena oscura</strong> (la ciudad de noche, un interior con poca luz): la montaña va a la izquierda, y está bien.</li>
<li><strong>Escena con mucho contraste</strong> (un contraluz al atardecer): la montaña se reparte hacia los dos bordes. Ahí hay que decidir qué se sacrifica.</li>
</ul>
<p>La pregunta no es "¿está centrada?", sino <strong>"¿se cortó algo importante?"</strong>. Si lo único que toca el borde derecho es el sol, no importa. Si es la cara de una persona o la cresta de la ola, hay que corregir.</p>

<h2>Cómo corregir</h2>
<div class="table-wrap"><table>
<thead><tr><th>Lo que ves</th><th>En A/Av, S/Tv o P</th><th>En manual</th></tr></thead>
<tbody>
<tr><td>Montaña cortada a la derecha</td><td>Compensación de exposición en −0,7 o −1</td><td>Velocidad más alta o diafragma más cerrado</td></tr>
<tr><td>Montaña cortada a la izquierda (y la sombra importa)</td><td>Compensación en +0,7 o +1</td><td>Velocidad más baja, diafragma más abierto o más ISO</td></tr>
<tr><td>Cortada en los dos lados</td><td colspan="2">La escena tiene más contraste del que el sensor registra. Elegí qué proteger (casi siempre las luces) o hacé varias fotos con distinta exposición para combinarlas.</td></tr>
</tbody></table></div>

<h2>Histograma RGB</h2>
<p>Muchas cámaras ofrecen dos versiones: <strong>luminosidad</strong> (un solo gráfico) y <strong>RGB</strong> (uno por cada color: rojo, verde y azul). Conviene usar el RGB: en un atardecer, el canal rojo se quema antes que el resto, y en el gráfico de luminosidad no se ve. El resultado es un naranja plano, sin degradé.</p>

<h2>Un detalle si sacás en RAW</h2>
<p>El histograma de la cámara se calcula sobre la vista previa en JPEG, no sobre el archivo RAW. El RAW suele guardar un poco más de información en las luces de lo que muestra el gráfico. Por eso, si el histograma toca apenas el borde derecho, muchas veces se recupera en edición. Sirve como margen, no como excusa: lo seguro es no cortar.</p>

<h2>Dónde verlo</h2>
<ul>
<li><strong>Al revisar la foto</strong>: en casi todas las cámaras, presionando el botón de información (INFO o DISP) varias veces en reproducción.</li>
<li><strong>Antes de disparar</strong>: las cámaras sin espejo y muchas réflex en visión directa lo muestran en vivo, en la pantalla o en el visor electrónico. Es la forma más rápida de trabajar.</li>
<li><strong>En el celular</strong>: las apps de cámara con modo profesional o manual suelen mostrarlo; la cámara nativa del iPhone y de muchos Android, no.</li>
</ul>

<h2>Ejercicio para practicar</h2>
<p>Buscá una escena con cielo y sombra a la vez: una calle a la tarde, un árbol contra el cielo. Sacá la misma foto con la compensación de exposición en <strong>−1</strong>, <strong>0</strong> y <strong>+1</strong>. Mirá cómo se corre la montaña en cada caso y en cuál de las tres el cielo deja de tocar el borde derecho. Después compará las tres en la computadora.</p>
<p class="next">Lectura anterior: <a href="/blog/modos-de-la-camara/">Modos de la cámara: cuándo usar A, S, M y P</a>.</p>
"""
 },
 "en": {
  "title": "How to read a histogram: the tool that keeps you from blowing out or crushing a photo",
  "desc": "What the camera histogram shows, how to spot blown highlights and crushed shadows, and when a peak against one edge is fine. Works with any camera.",
  "cat": "Fundamentals",
  "body": """
<p class="lead">The camera screen lies. In sunlight it looks dark, at night it looks bright, and a photo that looks fine in your hand can turn out blown on the computer. The histogram does not depend on the screen or the light around you: it is the most reliable way to know whether the exposure is right.</p>
<p>This article follows <a href="/en/blog/triangulo-de-exposicion/">The exposure triangle</a> and <a href="/en/blog/modos-de-la-camara/">Camera modes</a>. The histogram tells you whether the settings you chose worked.</p>

<h2>What it shows</h2>
<p>A histogram is a graph of how many pixels in the photo sit at each brightness level.</p>
<ul>
<li><strong>Horizontal axis</strong>: brightness. Pure black on the left, pure white on the right, midtones in between.</li>
<li><strong>Height</strong>: how many pixels have that brightness. A tall peak at one point means a large part of the photo has that tone.</li>
</ul>
<p>It does not show <em>where</em> each tone is in the image, only how much of each there is. A bright sky and a white wall add up in the same place on the graph.</p>

<div class="table-wrap"><table>
<thead><tr><th>Area of the graph</th><th>What it represents</th><th>Examples</th></tr></thead>
<tbody>
<tr><td>Left edge</td><td>Blacks</td><td>Silhouettes, night, deep shadow</td></tr>
<tr><td>Left</td><td>Shadows</td><td>Backlit trees, interiors</td></tr>
<tr><td>Centre</td><td>Midtones</td><td>Skin, grass, blue sky, asphalt</td></tr>
<tr><td>Right</td><td>Highlights</td><td>Clouds, sunlit sand</td></tr>
<tr><td>Right edge</td><td>Whites</td><td>White water, the sun, snow</td></tr>
</tbody></table></div>

<h2>The two problems it reveals</h2>
<p><strong>1. Blown highlights.</strong> If the graph runs into the right edge and gets cut off, part of the photo is pure white with no information. That is what happens when a sunset sky turns white, or the foam on a wave has no texture. It cannot be recovered in editing: there is no data to recover.</p>
<p><strong>2. Crushed shadows.</strong> If the graph runs into the left edge, part of the photo is pure black. Shadows recover a little better than highlights, especially in RAW, but brightening them brings out noise.</p>
<p>Many cameras also have a <strong>highlight warning</strong>: when you review the photo, blown areas blink. It is switched on in the playback menu, under names like "Highlight alert", "Blinkies" or "Highlight warning", depending on the brand.</p>

<figure class="fig"><img src="/img/familia.jpg" alt="A backlit family walking toward the sea at sunset on a street in Nazaré." loading="lazy" width="1440" height="961"><figcaption>In a backlit scene, the graph spreads toward both edges: dark shadows and a sky near white. What matters is that the sun is the only thing touching the right edge. Nazaré.</figcaption></figure>

<h2>There is no correct histogram</h2>
<p>The most common mistake is thinking the graph should sit in the middle. It should not: the right histogram depends on the scene.</p>
<ul>
<li><strong>Bright scene</strong> (sunny beach, snow, a white wall): the graph sits to the right, and that is fine.</li>
<li><strong>Dark scene</strong> (a city at night, a dim interior): the graph sits to the left, and that is fine.</li>
<li><strong>High-contrast scene</strong> (a sunset backlight): the graph spreads toward both edges. You have to decide what to give up.</li>
</ul>
<p>The question is not "is it centred?" but <strong>"did something important get cut off?"</strong> If the only thing touching the right edge is the sun, it does not matter. If it is someone's face or the crest of the wave, correct it.</p>

<h2>How to correct it</h2>
<div class="table-wrap"><table>
<thead><tr><th>What you see</th><th>In A/Av, S/Tv or P</th><th>In manual</th></tr></thead>
<tbody>
<tr><td>Graph cut off on the right</td><td>Exposure compensation at −0.7 or −1</td><td>Faster shutter or smaller aperture</td></tr>
<tr><td>Graph cut off on the left (and the shadow matters)</td><td>Compensation at +0.7 or +1</td><td>Slower shutter, wider aperture or higher ISO</td></tr>
<tr><td>Cut off on both sides</td><td colspan="2">The scene has more contrast than the sensor can record. Choose what to protect (usually the highlights) or take several exposures to blend later.</td></tr>
</tbody></table></div>

<h2>RGB histogram</h2>
<p>Many cameras offer two versions: <strong>luminance</strong> (a single graph) and <strong>RGB</strong> (one per colour channel: red, green and blue). Use RGB: at sunset the red channel blows out before the others, and the luminance graph does not show it. The result is a flat orange with no gradation.</p>

<h2>A note if you shoot RAW</h2>
<p>The camera histogram is calculated from the JPEG preview, not from the RAW file. The RAW usually holds a little more highlight information than the graph shows. So if the histogram just touches the right edge, it can often be recovered in editing. Treat it as a margin, not an excuse: the safe option is not to clip.</p>

<h2>Where to see it</h2>
<ul>
<li><strong>When reviewing a photo</strong>: on almost every camera, press the information button (INFO or DISP) a few times in playback.</li>
<li><strong>Before you shoot</strong>: mirrorless cameras and many DSLRs in live view show it live, on the screen or in the electronic viewfinder. It is the fastest way to work.</li>
<li><strong>On a phone</strong>: camera apps with a pro or manual mode usually show it; the built-in camera on iPhone and many Android phones does not.</li>
</ul>

<h2>Practice exercise</h2>
<p>Find a scene with both sky and shade: a street in the afternoon, a tree against the sky. Take the same photo with exposure compensation at <strong>−1</strong>, <strong>0</strong> and <strong>+1</strong>. Watch how the graph shifts each time and in which of the three the sky stops touching the right edge. Then compare all three on the computer.</p>
<p class="next">Previous: <a href="/en/blog/modos-de-la-camara/">Camera modes: when to use A, S, M and P</a>.</p>
"""
 },
},
{
 "slug": "temporada-de-olas-en-nazare",
 "date": "2026-11-06",
 "image": "praia-do-norte",
 "es": {
  "title": "Temporada de olas grandes en Nazaré 2026/27: cuándo ir, dónde pararse y cómo saber si va a haber olas",
  "desc": "Guía práctica de la temporada de olas gigantes en Praia do Norte: meses, Nazaré Big Wave Challenge 2026/27, cómo leer el pronóstico, dónde ver las olas y cómo fotografiarlas.",
  "cat": "Nazaré",
  "body": """
<p class="lead">De noviembre a febrero, Praia do Norte puede recibir las olas más grandes que se surfean en el mundo. No hay fecha fija: aparecen cuando una tormenta del Atlántico Norte manda el mar de fondo justo hacia Nazaré. Esta guía resume cuándo ir, cómo saber si va a haber olas y dónde pararse para verlas y fotografiarlas.</p>

<h2>Por qué en Nazaré</h2>
<p>Frente a Praia do Norte nace el <strong>Cañón de Nazaré</strong>, una grieta submarina de unos 230 kilómetros de largo que llega a cerca de 5.000 metros de profundidad. El cañón lleva la energía del mar de fondo casi intacta hasta muy cerca de la costa, y ahí la ola crece de golpe. Por eso, con la misma tormenta, en Nazaré rompen olas mucho más grandes que en el resto de la costa portuguesa.</p>

<figure class="fig"><img src="/img/praia-norte-arriba.jpg" alt="Praia do Norte vista desde el acantilado, con el mar de fondo rompiendo en largas líneas de espuma y gente en el borde." loading="lazy" width="960" height="1280"><figcaption>Un día de mar de fondo visto desde el acantilado: la espuma ocupa toda la playa. Praia do Norte, Nazaré.</figcaption></figure>

<h2>Cuándo es la temporada</h2>
<div class="table-wrap"><table>
<thead><tr><th>Meses</th><th>Qué esperar</th></tr></thead>
<tbody>
<tr><td>Noviembre a febrero</td><td>La mayor probabilidad de olas gigantes. Es cuando se concentran las tormentas del Atlántico Norte.</td></tr>
<tr><td>Octubre y marzo</td><td>Puede haber días grandes, pero son menos frecuentes.</td></tr>
<tr><td>Abril a septiembre</td><td>Mar mayormente tranquilo. Buena época para la playa, la luz y las calles.</td></tr>
</tbody></table></div>
<p>Aunque vayas en plena temporada, no hay olas gigantes todos los días. Entre un swell y otro pueden pasar semanas de mar normal. Si el viaje es solo por las olas, conviene tener flexibilidad de unos días y decidir con el pronóstico.</p>

<h2>La competencia: Nazaré Big Wave Challenge 2026/27</h2>
<p>La World Surf League organiza cada invierno el <strong>Nazaré Big Wave Challenge</strong>. Para la temporada 2026/27, el período de espera va del <strong>1 de noviembre de 2026 al 31 de marzo de 2027</strong>. La competencia se hace en un solo día, cuando llega un swell de al menos 25 pies (unos 7,6 metros) y el viento, la marea y la seguridad lo permiten.</p>
<ul>
<li><strong>Alerta amarilla</strong>: se emite hasta 72 horas antes y avisa que el evento podría activarse.</li>
<li><strong>Alerta verde</strong>: confirma que la competencia se hace en las 24 horas siguientes, si las condiciones se mantienen.</li>
</ul>
<p>Compiten nueve equipos invitados de surf remolcado: seis masculinos y tres femeninos. El día de la competencia el Forte se llena desde muy temprano.</p>

<figure class="fig"><img src="/img/portico-big-wave.jpg" alt="Pórtico del Tudor Nazaré Big Wave Challenge con el período de espera del 1 de noviembre al 31 de marzo y el mar al fondo." loading="lazy" width="960" height="1280"><figcaption>El pórtico de la competencia en el camino al Forte, con el período de espera: del 1 de noviembre al 31 de marzo.</figcaption></figure>

<h2>El récord</h2>
<p>El récord Guinness de la ola más grande surfeada lo tiene el alemán <strong>Sebastian Steudtner</strong>: <strong>26,21 metros</strong>, el 29 de octubre de 2020, en Praia do Norte. En 2024 surfeó en el mismo lugar una ola medida en 28,57 metros, que según la información disponible todavía no fue homologada como récord.</p>

<h2>Cómo saber si va a haber olas</h2>
<p>Las olas grandes se ven venir con varios días de anticipación en cualquier pronóstico de surf. Estos son los datos que importan:</p>
<div class="table-wrap"><table>
<thead><tr><th>Dato</th><th>Lo que buscás</th><th>Por qué</th></tr></thead>
<tbody>
<tr><td>Período</td><td>13 segundos o más</td><td>Cuanto más largo el período, más energía trae el mar de fondo y más crece en el cañón.</td></tr>
<tr><td>Dirección del swell</td><td>Oeste o noroeste</td><td>Es la dirección que entra de lleno por el cañón hacia Praia do Norte.</td></tr>
<tr><td>Viento</td><td>Suave, del este o sudeste</td><td>Viento de tierra: ordena la ola y levanta el spray de la cresta.</td></tr>
<tr><td>Marea</td><td>Media, subiendo</td><td>Suele dar las series más fuertes.</td></tr>
</tbody></table></div>
<p>La altura sola engaña. Un pronóstico de 5 metros con 18 segundos de período en Nazaré es mucho más que uno de 6 metros con 10 segundos. Si el período es corto y el viento sopla del oeste, el mar va a estar grande pero desordenado.</p>

<figure class="fig"><img src="/img/acantilado-olas.jpg" alt="Dos personas caminan hacia el borde del acantilado mientras el mar golpea la roca en Praia do Norte, Nazaré." loading="lazy" width="1440" height="960"><figcaption>Desde el sendero que baja a Praia do Norte se ve la fuerza del mar contra la roca. Nazaré.</figcaption></figure>

<h2>Dónde pararse</h2>
<div class="table-wrap"><table>
<thead><tr><th>Lugar</th><th>Para qué sirve</th><th>A tener en cuenta</th></tr></thead>
<tbody>
<tr><td>Explanada del Forte de São Miguel Arcanjo</td><td>Ver romper la ola de frente, con el faro en primer plano. Es el lugar clásico.</td><td>En días grandes se llena. Llegá a primera hora.</td></tr>
<tr><td>Acantilado y sendero hacia Praia do Norte</td><td>Ver la ola de costado y la escala de la gente contra el mar.</td><td>Mantenete lejos del borde y de las zonas cerradas.</td></tr>
<tr><td>Arena de Praia do Norte</td><td>Textura del agua y del spray, a nivel del mar.</td><td>Quedate muy lejos de la orilla. En días grandes el agua sube sin aviso.</td></tr>
<tr><td>Sítio y Miradouro do Suberco</td><td>Vista general del pueblo, la playa y el Forte.</td><td>Desde ahí no se ve bien la ola, pero sirve para ubicarse y para el atardecer.</td></tr>
</tbody></table></div>

<h2>Cómo organizarse ese día</h2>
<ul>
<li><strong>Llegá temprano.</strong> Estacionar cerca del Forte es casi imposible en días grandes. Muchos dejan el auto en el pueblo, suben al Sítio en el ascensor y caminan desde ahí.</li>
<li><strong>Abrigo y protección para la lluvia.</strong> Se pasan horas parado al viento y el spray llega lejos.</li>
<li><strong>Paciencia.</strong> Las series grandes vienen cada tanto. Entre una y otra pueden pasar varios minutos.</li>
<li><strong>Seguí los avisos locales.</strong> La policía marítima cierra zonas cuando el mar está peligroso. Respetarlas no es opcional.</li>
</ul>

<figure class="fig"><img src="/img/tablas-forte.jpg" alt="Tablas de surf de grandes olas exhibidas en el túnel de piedra del Forte de São Miguel Arcanjo, Nazaré." loading="lazy" width="960" height="1280"><figcaption>Dentro del Forte se exhiben tablas usadas en Praia do Norte. Vale la visita aunque no haya olas.</figcaption></figure>

<figure class="fig"><img src="/img/arcoiris-forte.jpg" alt="Multitud mirando el mar desde el Forte de Nazaré en un día de olas, con un arcoíris sobre el horizonte." loading="lazy" width="720" height="1280"><figcaption>Un día de olas en el Forte: la gente espera las series y el tiempo cambia en minutos.</figcaption></figure>

<h2>Para fotografiarlas</h2>
<ul>
<li><strong>Lente</strong>: para los surfistas hace falta un teleobjetivo largo, entre 400 y 600 mm, porque muchas olas rompen lejos. Para la escala del lugar alcanza con un zoom estándar.</li>
<li><strong>Velocidad</strong>: 1/2000 o más para congelar la ola y el spray. Lo más práctico es el modo manual con ISO automático, como se explica en <a href="/blog/modos-de-la-camara/">Modos de la cámara</a>.</li>
<li><strong>Exposición</strong>: la espuma engaña al fotómetro. Mirá el <a href="/blog/como-leer-el-histograma/">histograma</a> para no quemar la cresta.</li>
<li><strong>Equipo</strong>: llevá un paño para el frente del lente. La sal del spray se pega y arruina la nitidez sin que lo notes en la pantalla.</li>
</ul>
<p>Más allá de la ola, el día de mar grande tiene otras fotos: la gente en el Forte, las motos de agua, la bruma sobre el pueblo. Muchas veces son las que mejor cuentan lo que se vive ahí.</p>
<p class="next">Para ver fotos de Nazaré y la guía para fotografiarla, visitá la <a href="/">página principal</a>.</p>
"""
 },
 "en": {
  "title": "Nazaré big wave season 2026/27: when to go, where to stand and how to tell if the waves are coming",
  "desc": "A practical guide to the giant wave season at Praia do Norte: months, the 2026/27 Nazaré Big Wave Challenge, how to read the forecast, where to watch and how to photograph the waves.",
  "cat": "Nazaré",
  "body": """
<p class="lead">From November to February, Praia do Norte can get the biggest waves ever surfed. There is no fixed date: they show up when a North Atlantic storm sends its swell straight at Nazaré. This guide covers when to go, how to tell whether the waves are coming and where to stand to watch and photograph them.</p>

<h2>Why Nazaré</h2>
<p>Off Praia do Norte lies the <strong>Nazaré Canyon</strong>, an underwater gorge about 230 kilometres long that reaches depths of around 5,000 metres. The canyon carries the swell's energy almost intact to very close to the shore, where the wave suddenly grows. That is why, with the same storm, Nazaré gets much bigger waves than the rest of the Portuguese coast.</p>

<figure class="fig"><img src="/img/praia-norte-arriba.jpg" alt="Praia do Norte seen from the cliff, with the swell breaking in long lines of white water and people at the edge." loading="lazy" width="960" height="1280"><figcaption>A swell day seen from the cliff: white water fills the whole beach. Praia do Norte, Nazaré.</figcaption></figure>

<h2>When the season is</h2>
<div class="table-wrap"><table>
<thead><tr><th>Months</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>November to February</td><td>The best chance of giant waves. This is when North Atlantic storms are most frequent.</td></tr>
<tr><td>October and March</td><td>Big days are possible, but less frequent.</td></tr>
<tr><td>April to September</td><td>Mostly calm sea. A good time for the beach, the light and the streets.</td></tr>
</tbody></table></div>
<p>Even in peak season there are not giant waves every day. Weeks of ordinary sea can pass between swells. If the trip is only about the waves, keep a few days of flexibility and decide with the forecast.</p>

<h2>The contest: Nazaré Big Wave Challenge 2026/27</h2>
<p>Every winter the World Surf League runs the <strong>Nazaré Big Wave Challenge</strong>. For the 2026/27 season the waiting period runs from <strong>1 November 2026 to 31 March 2027</strong>. The contest takes place on a single day, when a swell of at least 25 feet (about 7.6 metres) arrives and wind, tide and safety allow it.</p>
<ul>
<li><strong>Yellow alert</strong>: issued up to 72 hours ahead, it signals that the event may be activated.</li>
<li><strong>Green alert</strong>: confirms the contest will run within the next 24 hours, as long as conditions hold.</li>
</ul>
<p>Nine invited tow-surfing teams compete: six men's and three women's. On contest day the Forte fills up from very early.</p>

<figure class="fig"><img src="/img/portico-big-wave.jpg" alt="Gate of the Tudor Nazaré Big Wave Challenge showing the waiting period from 1 November to 31 March, with the sea behind." loading="lazy" width="960" height="1280"><figcaption>The contest gate on the road to the Forte, showing the waiting period: 1 November to 31 March.</figcaption></figure>

<h2>The record</h2>
<p>The Guinness record for the largest wave surfed belongs to Germany's <strong>Sebastian Steudtner</strong>: <strong>26.21 metres</strong>, on 29 October 2020, at Praia do Norte. In 2024 he rode a wave measured at 28.57 metres at the same spot, which, according to available information, has not yet been ratified as a record.</p>

<h2>How to tell whether the waves are coming</h2>
<p>Big waves show up several days ahead in any surf forecast. These are the numbers that matter:</p>
<div class="table-wrap"><table>
<thead><tr><th>Data</th><th>What you want</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Period</td><td>13 seconds or more</td><td>The longer the period, the more energy the swell carries and the more it grows in the canyon.</td></tr>
<tr><td>Swell direction</td><td>West or northwest</td><td>It is the direction that runs straight up the canyon to Praia do Norte.</td></tr>
<tr><td>Wind</td><td>Light, from the east or southeast</td><td>Offshore wind: it cleans up the wave and lifts the spray off the crest.</td></tr>
<tr><td>Tide</td><td>Mid, rising</td><td>It often brings the strongest sets.</td></tr>
</tbody></table></div>
<p>Height alone is misleading. A 5-metre forecast with an 18-second period in Nazaré is far more than 6 metres at 10 seconds. If the period is short and the wind blows from the west, the sea will be big but messy.</p>

<figure class="fig"><img src="/img/acantilado-olas.jpg" alt="Two people walk toward the cliff edge as the sea hits the rock at Praia do Norte, Nazaré." loading="lazy" width="1440" height="960"><figcaption>From the trail down to Praia do Norte you can see the force of the sea against the rock. Nazaré.</figcaption></figure>

<h2>Where to stand</h2>
<div class="table-wrap"><table>
<thead><tr><th>Spot</th><th>What it is good for</th><th>Keep in mind</th></tr></thead>
<tbody>
<tr><td>Forte de São Miguel Arcanjo esplanade</td><td>Watching the wave break head-on, with the lighthouse in the foreground. The classic spot.</td><td>It gets packed on big days. Arrive first thing.</td></tr>
<tr><td>Cliff and trail toward Praia do Norte</td><td>A side view of the wave and the scale of people against the sea.</td><td>Stay away from the edge and from closed areas.</td></tr>
<tr><td>Praia do Norte sand</td><td>Texture of the water and spray, at sea level.</td><td>Stay well back from the shoreline. On big days the water surges without warning.</td></tr>
<tr><td>Sítio and Miradouro do Suberco</td><td>An overview of the town, the beach and the Forte.</td><td>You cannot see the wave well from there, but it is good for getting your bearings and for sunset.</td></tr>
</tbody></table></div>

<h2>Planning the day</h2>
<ul>
<li><strong>Arrive early.</strong> Parking near the Forte is almost impossible on big days. Many people leave the car in town, take the funicular up to the Sítio and walk from there.</li>
<li><strong>Warm clothes and rain gear.</strong> You will stand for hours in the wind, and the spray carries far.</li>
<li><strong>Patience.</strong> Big sets come now and then. Several minutes can pass between them.</li>
<li><strong>Follow local warnings.</strong> The maritime police close areas when the sea is dangerous. Respecting them is not optional.</li>
</ul>

<figure class="fig"><img src="/img/tablas-forte.jpg" alt="Big wave surfboards displayed in the stone tunnel of the Forte de São Miguel Arcanjo, Nazaré." loading="lazy" width="960" height="1280"><figcaption>Inside the Forte, boards ridden at Praia do Norte are on display. Worth the visit even without waves.</figcaption></figure>

<figure class="fig"><img src="/img/arcoiris-forte.jpg" alt="Crowd watching the sea from the Forte in Nazaré on a wave day, with a rainbow over the horizon." loading="lazy" width="720" height="1280"><figcaption>A wave day at the Forte: people wait for the sets and the weather changes within minutes.</figcaption></figure>

<h2>Photographing them</h2>
<ul>
<li><strong>Lens</strong>: for the surfers you need a long telephoto, between 400 and 600 mm, because many waves break far out. For the scale of the place a standard zoom is enough.</li>
<li><strong>Shutter speed</strong>: 1/2000 or faster to freeze the wave and the spray. The most practical setup is manual mode with auto ISO, as explained in <a href="/en/blog/modos-de-la-camara/">Camera modes</a>.</li>
<li><strong>Exposure</strong>: white water fools the light meter. Check the <a href="/en/blog/como-leer-el-histograma/">histogram</a> so you do not blow out the crest.</li>
<li><strong>Gear</strong>: bring a cloth for the front element. Salt from the spray sticks to it and ruins sharpness without showing on the screen.</li>
</ul>
<p>Beyond the wave, a big-sea day has other photographs: the crowd at the Forte, the jet skis, the mist over the town. Often they tell the story of the day best.</p>
<p class="next">To see photographs of Nazaré and the guide to photographing it, visit the <a href="/en/">home page</a>.</p>
"""
 },
},
{
 "slug": "que-camara-comprar-para-empezar",
 "date": "2026-11-13",
 "image": "arco",
 "es": {
  "title": 'Qué cámara comprar para empezar a fotografiar en 2026 (con precios en Argentina)',
  "desc": 'Cómo elegir tu primera cámara según presupuesto: celular, usada, sin espejo de entrada o cuadro completo. Precios de referencia en Argentina y errores que conviene evitar.',
  "cat": "Equipo",
  "body": """
<p class="lead">La mejor cámara para empezar no es la más cara ni la que más megapíxeles tiene. Es la que vas a llevar encima y te deja aprender a decidir la exposición. Esta guía ordena las opciones por presupuesto, con precios de referencia en Argentina, para que elijas sin gastar de más.</p>

<h2>Antes de mirar modelos: cuatro preguntas</h2>
<ol>
<li><strong>¿Qué querés fotografiar?</strong> Retrato y calle piden poco. Deporte, surf o animales piden buen enfoque y, más adelante, un teleobjetivo.</li>
<li><strong>¿Cuánto podés gastar en total?</strong> Contá el cuerpo y el lente juntos. Un cuerpo caro con un lente malo rinde menos que al revés.</li>
<li><strong>¿Cuánto peso vas a cargar?</strong> Una cámara que queda en el cajón no saca fotos.</li>
<li><strong>¿Tenés un celular reciente?</strong> Si la respuesta es sí, ya tenés una cámara para empezar.</li>
</ol>

<h2>Lo que importa y lo que no</h2>
<div class="table-wrap"><table>
<thead><tr><th>Concepto</th><th>Qué es</th><th>Cuánto pesa en la decisión</th></tr></thead>
<tbody>
<tr><td>Sin espejo o réflex</td><td>Las sin espejo muestran en el visor la foto como va a salir. Las réflex muestran la escena a través de un espejo.</td><td>Hoy conviene sin espejo: las marcas ya casi no lanzan réflex nuevas. Una réflex usada sigue siendo una buena forma barata de aprender.</td></tr>
<tr><td>Tamaño del sensor</td><td>APS-C es el formato de las cámaras de entrada. Cuadro completo (full frame) es más grande.</td><td>El cuadro completo rinde mejor con poca luz y desenfoca más el fondo, pero el equipo cuesta y pesa más. Para aprender, APS-C alcanza.</td></tr>
<tr><td>Montura</td><td>El sistema de lentes de cada marca.</td><td>Importa más que el cuerpo. Vas a cambiar de cámara, pero los lentes se quedan.</td></tr>
<tr><td>Visor</td><td>La ventanita para mirar con el ojo.</td><td>Muy útil a pleno sol, cuando la pantalla no se ve.</td></tr>
<tr><td>Megapíxeles</td><td>La resolución del sensor.</td><td>Poco. Entre 20 y 26 MP sobran para redes, web e impresiones grandes.</td></tr>
</tbody></table></div>

<h2>Opciones por presupuesto</h2>
<p>Precios aproximados en dólares, en Argentina, en noviembre de 2026. Varían según la tienda y el tipo de cambio, así que conviene comparar antes de comprar.</p>
<div class="table-wrap"><table>
<thead><tr><th>Presupuesto</th><th>Opción</th><th>Referencia</th><th>Para quién</th></tr></thead>
<tbody>
<tr><td>Sin gastar</td><td>El celular que ya tenés, con una app de modo manual</td><td>US$ 0</td><td>Para aprender composición y luz desde hoy.</td></tr>
<tr><td>Bajo</td><td>Réflex o sin espejo usada, con lente de kit</td><td>Variable</td><td>Para aprender exposición con controles reales sin gastar mucho.</td></tr>
<tr><td>Entrada</td><td>Canon EOS R50 con 18-45 mm</td><td>≈ US$ 1.000</td><td>La más simple para empezar. Buen enfoque y menús que explican cada ajuste.</td></tr>
<tr><td>Entrada</td><td>Sony a6400 con 16-50 mm</td><td>≈ US$ 1.200</td><td>Enfoque muy bueno y acceso a todos los lentes de montura E.</td></tr>
<tr><td>Entrada</td><td>Nikon Z50 II con 16-50 mm</td><td>≈ US$ 1.350</td><td>Buen agarre y enfoque moderno, con montura compatible con los lentes Z de cuadro completo.</td></tr>
<tr><td>Cuadro completo</td><td>Canon EOS RP con 24-105 mm</td><td>≈ US$ 1.450</td><td>La forma más barata de entrar al cuadro completo con lente incluido.</td></tr>
<tr><td>Cuadro completo</td><td>Sony A7 III (solo cuerpo)</td><td>≈ US$ 1.650</td><td>Para quien ya sabe que la fotografía va en serio y quiere rendimiento con poca luz.</td></tr>
</tbody></table></div>
<p>Si buscás lo más barato en nuevo, la Canon EOS R100 suele ser la sin espejo con visor de menor precio. Es más lenta y tiene menos funciones, pero cumple para aprender.</p>

<figure class="fig"><img src="/img/tuktuk.jpg" alt="Un tuk-tuk en la calle del acantilado de Nazaré, con un hombre al teléfono y dos personas caminando." loading="lazy" width="1440" height="960"><figcaption>Una escena de calle y buena luz no necesitan una cámara cara. Nazaré.</figcaption></figure>

<h2>Por qué elegí la Sony A7 III</h2>
<p>Aprendí con una Canon Rebel T5i, una réflex de entrada. Me sirvió para entender la exposición, pero en Nazaré se quedaba corta con poca luz y con el agua en movimiento. Cuando decidí dar el paso, elegí la Sony A7 III por tres motivos:</p>
<ul>
<li><strong>Cuadro completo con buen rendimiento en poca luz</strong>, para atardeceres, noches y días grises de invierno.</li>
<li><strong>La montura E</strong>, que tiene lentes de Sony y también de Sigma y Tamron, con opciones para todos los presupuestos.</li>
<li><strong>Precio</strong>: salió en 2018, y hoy cuesta mucho menos que un modelo nuevo, con prestaciones que siguen vigentes.</li>
</ul>
<p>Para empezar no hace falta tanto. Una sin espejo de entrada con un buen lente te deja aprender todo lo que importa.</p>

<h2>Si comprás usada</h2>
<ul>
<li><strong>Contador de disparos</strong>: pedilo. Cada modelo tiene una vida útil estimada del obturador y conviene estar lejos de ese número.</li>
<li><strong>Sensor y lente</strong>: sacá una foto a f/16 contra el cielo. Las manchas oscuras son polvo en el sensor; los hongos en el lente se ven como telarañas al mirarlo a contraluz.</li>
<li><strong>Enfoque y botones</strong>: probá que enfoque rápido y que todas las ruedas y botones respondan.</li>
<li><strong>Papeles</strong>: factura o garantía, si existen. Desconfiá de precios muy por debajo del mercado.</li>
</ul>

<h2>El lente importa más de lo que parece</h2>
<p>El lente que viene en el kit sirve para empezar. Pero el cambio más grande en tus fotos suele llegar con un <strong>50 mm f/1.8</strong>: es barato, liviano, muy nítido y desenfoca el fondo como ningún zoom de kit. Fue el primer lente que compré para la Sony.</p>

<h2>Tres errores comunes</h2>
<ol>
<li><strong>Gastar todo en el cuerpo</strong> y quedarse sin presupuesto para un buen lente.</li>
<li><strong>Elegir por megapíxeles o por video 8K</strong> cuando lo que se quiere es sacar fotos.</li>
<li><strong>Comprar accesorios antes de usar la cámara</strong>. Primero salí a fotografiar; después vas a saber qué te falta.</li>
</ol>

<h2>En resumen</h2>
<p>Si recién empezás, aprendé con lo que tengas y, cuando quieras dar el paso, elegí una sin espejo de entrada con un buen lente. El cuadro completo es para cuando ya sabés que la fotografía va a ser parte de tu vida. Sea cual sea la cámara, lo que hace la diferencia es entender el <a href="/blog/triangulo-de-exposicion/">triángulo de exposición</a> y salir a usarla seguido.</p>
<p class="next">Siguiente lectura: <a href="/blog/como-configurar-una-camara-nueva/">Cómo configurar una cámara nueva: 10 ajustes para el primer día</a>.</p>
"""
 },
 "en": {
  "title": 'Which camera to buy to start photographing in 2026',
  "desc": 'How to choose your first camera by budget: phone, used, entry-level mirrorless or full frame. Reference prices from Argentina and mistakes worth avoiding.',
  "cat": "Gear",
  "body": """
<p class="lead">The best camera to start with is not the most expensive one or the one with the most megapixels. It is the one you will actually carry and that lets you learn to control exposure. This guide sorts the options by budget, with reference prices from Argentina, so you can choose without overspending.</p>

<h2>Before looking at models: four questions</h2>
<ol>
<li><strong>What do you want to photograph?</strong> Portraits and street ask for little. Sport, surf or wildlife need good autofocus and, later on, a telephoto lens.</li>
<li><strong>What is your total budget?</strong> Count body and lens together. An expensive body with a poor lens delivers less than the other way round.</li>
<li><strong>How much weight will you carry?</strong> A camera left in a drawer takes no photographs.</li>
<li><strong>Do you have a recent phone?</strong> If so, you already have a camera to start with.</li>
</ol>

<h2>What matters and what does not</h2>
<div class="table-wrap"><table>
<thead><tr><th>Concept</th><th>What it is</th><th>How much it should weigh in</th></tr></thead>
<tbody>
<tr><td>Mirrorless or DSLR</td><td>Mirrorless cameras show the photo in the viewfinder as it will come out. DSLRs show the scene through a mirror.</td><td>Today mirrorless is the better choice: brands have almost stopped releasing new DSLRs. A used DSLR is still a cheap way to learn.</td></tr>
<tr><td>Sensor size</td><td>APS-C is the format of entry-level cameras. Full frame is larger.</td><td>Full frame performs better in low light and blurs the background more, but the gear costs and weighs more. To learn, APS-C is enough.</td></tr>
<tr><td>Mount</td><td>Each brand's lens system.</td><td>It matters more than the body. You will change cameras, but the lenses stay.</td></tr>
<tr><td>Viewfinder</td><td>The small window you look through.</td><td>Very useful in bright sun, when the screen is hard to see.</td></tr>
<tr><td>Megapixels</td><td>The sensor's resolution.</td><td>Not much. Between 20 and 26 MP is plenty for social media, the web and large prints.</td></tr>
</tbody></table></div>

<h2>Options by budget</h2>
<p>Approximate prices in US dollars, in Argentina, in November 2026. They vary by store, so compare before buying.</p>
<div class="table-wrap"><table>
<thead><tr><th>Budget</th><th>Option</th><th>Reference</th><th>Who it suits</th></tr></thead>
<tbody>
<tr><td>Free</td><td>The phone you already have, with a manual-mode app</td><td>US$ 0</td><td>To start learning composition and light today.</td></tr>
<tr><td>Low</td><td>A used DSLR or mirrorless with a kit lens</td><td>Varies</td><td>To learn exposure with real controls without spending much.</td></tr>
<tr><td>Entry</td><td>Canon EOS R50 with 18-45 mm</td><td>≈ US$ 1,000</td><td>The simplest way to start. Good autofocus and menus that explain each setting.</td></tr>
<tr><td>Entry</td><td>Sony a6400 with 16-50 mm</td><td>≈ US$ 1,200</td><td>Very good autofocus and access to every E-mount lens.</td></tr>
<tr><td>Entry</td><td>Nikon Z50 II with 16-50 mm</td><td>≈ US$ 1,350</td><td>Good grip and modern autofocus, on a mount shared with Nikon's full-frame Z lenses.</td></tr>
<tr><td>Full frame</td><td>Canon EOS RP with 24-105 mm</td><td>≈ US$ 1,450</td><td>The cheapest way into full frame with a lens included.</td></tr>
<tr><td>Full frame</td><td>Sony A7 III (body only)</td><td>≈ US$ 1,650</td><td>For those who already know photography is serious and want low-light performance.</td></tr>
</tbody></table></div>
<p>If you want the cheapest new option, the Canon EOS R100 is usually the lowest-priced mirrorless camera with a viewfinder. It is slower and has fewer features, but it does the job for learning.</p>

<figure class="fig"><img src="/img/tuktuk.jpg" alt="A tuk-tuk on the cliff-top street in Nazaré, with a man on the phone and two people walking." loading="lazy" width="1440" height="960"><figcaption>A street scene and good light do not need an expensive camera. Nazaré.</figcaption></figure>

<h2>Why I chose the Sony A7 III</h2>
<p>I learned on a Canon Rebel T5i, an entry-level DSLR. It taught me exposure, but in Nazaré it fell short in low light and with moving water. When I decided to take the step, I chose the Sony A7 III for three reasons:</p>
<ul>
<li><strong>Full frame with good low-light performance</strong>, for sunsets, nights and grey winter days.</li>
<li><strong>The E mount</strong>, with lenses from Sony and also from Sigma and Tamron, at every price point.</li>
<li><strong>Price</strong>: it came out in 2018 and today costs far less than a new model, with features that still hold up.</li>
</ul>
<p>You do not need that much to start. An entry-level mirrorless camera with a good lens lets you learn everything that matters.</p>

<h2>If you buy used</h2>
<ul>
<li><strong>Shutter count</strong>: ask for it. Each model has an estimated shutter life, and you want to be well below it.</li>
<li><strong>Sensor and lens</strong>: take a photo at f/16 against the sky. Dark spots are dust on the sensor; fungus in a lens looks like cobwebs when you hold it up to the light.</li>
<li><strong>Focus and controls</strong>: check that it focuses quickly and that every dial and button responds.</li>
<li><strong>Paperwork</strong>: an invoice or warranty, if there is one. Be wary of prices far below the market.</li>
</ul>

<h2>The lens matters more than it seems</h2>
<p>The kit lens is fine to start. But the biggest change in your photos often comes with a <strong>50 mm f/1.8</strong>: it is cheap, light, very sharp and blurs the background like no kit zoom can. It was the first lens I bought for the Sony.</p>

<h2>Three common mistakes</h2>
<ol>
<li><strong>Spending everything on the body</strong> and having nothing left for a good lens.</li>
<li><strong>Choosing by megapixels or 8K video</strong> when what you want is to take photographs.</li>
<li><strong>Buying accessories before using the camera</strong>. Go out and shoot first; then you will know what you are missing.</li>
</ol>

<h2>In short</h2>
<p>If you are just starting, learn with what you have and, when you want to take the step, choose an entry-level mirrorless camera with a good lens. Full frame is for when you already know photography will be part of your life. Whatever the camera, what makes the difference is understanding the <a href="/en/blog/triangulo-de-exposicion/">exposure triangle</a> and going out to use it often.</p>
<p class="next">Read next: <a href="/en/blog/como-configurar-una-camara-nueva/">How to set up a new camera: 10 settings for day one</a>.</p>
"""
 },
},
{
 "slug": "como-configurar-una-camara-nueva",
 "date": "2026-11-20",
 "image": "farol",
 "es": {
  "title": 'Cómo configurar una cámara nueva: 10 ajustes para el primer día',
  "desc": 'Los diez ajustes que conviene cambiar al sacar una cámara de la caja: RAW, enfoque con botón trasero, exposición en pantalla y más. Para cualquier marca, con ejemplos en la Sony A7 III.',
  "cat": "Equipo",
  "body": """
<p class="lead">Una cámara nueva sale de la caja configurada para no equivocarse, no para sacar las mejores fotos. Estos diez ajustes llevan diez minutos y cambian cómo trabajás desde la primera salida. Sirven para cualquier marca. Como ejemplo uso la Sony A7 III, con el nombre de cada opción en inglés, que es como aparece en la mayoría de las guías.</p>
<p>Si tu cámara está en español, los nombres pueden variar un poco. Buscá la idea, no la palabra exacta.</p>

<h2>1. Fecha, hora y zona horaria</h2>
<p>Cada foto guarda la fecha y la hora en sus datos internos (EXIF). Si están mal, después no vas a poder ordenar ni encontrar nada. Si viajás, cambiá la zona horaria al llegar.</p>
<p><strong>Sony A7 III:</strong> Setup → Area Setting y Date/Time Setup.</p>

<h2>2. Tu nombre en cada archivo</h2>
<p>La mayoría de las cámaras permite grabar el nombre del autor y el copyright dentro de cada foto. Si una imagen circula sin crédito, ese dato sigue ahí.</p>
<p><strong>Sony A7 III:</strong> Setup → Copyright Info → Write Copyright Info: On, y completá Set Photographer y Set Copyright.</p>

<h2>3. Formatear la tarjeta en la cámara</h2>
<p>Antes de usar una tarjeta nueva, o una que estuvo en otra cámara, formateala desde el menú. Evita errores de escritura y archivos dañados. Ojo: borra todo lo que tenga.</p>
<p><strong>Sony A7 III:</strong> Setup → Format.</p>

<h2>4. Que no dispare sin tarjeta</h2>
<p>Muchas cámaras vienen preparadas para disparar sin tarjeta, como modo de demostración. Es la forma más triste de perder una sesión entera.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Release w/o Card: Disable.</p>

<h2>5. Sacar en RAW</h2>
<p>El JPEG es una foto ya procesada por la cámara. El RAW guarda todos los datos del sensor y deja mucho más margen para recuperar luces y sombras al editar. Si querés tener las dos cosas, elegí RAW + JPEG.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → Quality: RAW (o RAW &amp; JPEG). En RAW File Type, Compressed ocupa la mitad de espacio; Uncompressed conserva el máximo de datos.</p>

<h2>6. Ver en pantalla la exposición real</h2>
<p>En una cámara sin espejo, la pantalla y el visor pueden mostrar la foto tal como va a salir. Si esta opción está apagada, siempre ves una imagen "correcta", aunque la foto vaya a salir oscura.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Live View Display → Setting Effect ON.</p>

<h2>7. Histograma y cuadrícula a la vista</h2>
<p>El <a href="/blog/como-leer-el-histograma/">histograma</a> te dice si estás quemando luces antes de disparar. La cuadrícula ayuda a mantener derecho el horizonte y a ubicar el sujeto.</p>
<p><strong>Sony A7 III:</strong> el botón DISP cambia la información en pantalla; en Camera Settings 2 → DISP Button podés elegir cuáles vistas aparecen. La cuadrícula está en Camera Settings 2 → Grid Line: Rule of 3rds Grid.</p>

<h2>8. Apagar la revisión automática y el sonido</h2>
<p>Ver cada foto después de disparar te saca de la escena justo cuando puede venir la siguiente. El pitido de enfoque molesta en la calle, en un evento o en una ceremonia.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Auto Review: Off, y Audio signals: Off.</p>

<h2>9. Enfoque continuo y detección de ojos</h2>
<p>El enfoque continuo sigue al sujeto mientras se mueve. La detección de rostro y ojos hace casi todo el trabajo en retratos.</p>
<p><strong>Sony A7 III:</strong> Focus Mode: AF-C (Continuous AF) y Focus Area: Wide o Zone para empezar. Con el firmware actualizado, la detección de ojos se activa en Face/Eye AF Set.</p>

<h2>10. Enfoque con el botón trasero</h2>
<p>Separar el enfoque del disparo es el ajuste que más cambia la forma de trabajar. El botón trasero enfoca; el disparador solo dispara. Así podés enfocar una vez, recomponer y disparar varias veces sin que la cámara vuelva a enfocar, o mantener el botón apretado para seguir a un sujeto en movimiento.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → AF w/ shutter: Off. El botón AF-ON ya viene asignado a enfocar.</p>

<h2>Uno más, si usás ISO automático</h2>
<p>En los modos A, S o M con ISO automático, la cámara puede elegir una velocidad demasiado lenta y la foto sale movida. Muchas cámaras permiten fijar una velocidad mínima.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → ISO AUTO Min. SS: Faster, o un valor fijo como 1/125.</p>

<h2>Antes de salir</h2>
<ul>
<li>Cargá la batería completa y, si podés, llevá una de repuesto.</li>
<li>Revisá que la compensación de exposición esté en 0.</li>
<li>Elegí un modo y quedate con él toda la salida. Para empezar, <a href="/blog/modos-de-la-camara/">prioridad de apertura</a>.</li>
</ul>
<p>Con estos ajustes la cámara deja de decidir por vos. Lo que queda es salir a fotografiar.</p>
<p class="next">Lectura anterior: <a href="/blog/que-camara-comprar-para-empezar/">Qué cámara comprar para empezar a fotografiar</a>. Siguiente: <a href="/blog/que-lente-comprar/">Qué lente comprar</a>.</p>
"""
 },
 "en": {
  "title": 'How to set up a new camera: 10 settings for day one',
  "desc": 'The ten settings worth changing when a camera comes out of the box: RAW, back-button focus, exposure preview and more. For any brand, with examples on the Sony A7 III.',
  "cat": "Gear",
  "body": """
<p class="lead">A new camera comes out of the box set up not to make mistakes, not to take the best photographs. These ten settings take ten minutes and change how you work from your very first outing. They apply to any brand. As an example I use the Sony A7 III, with each option named as it appears in the menu.</p>
<p>On other cameras the names may differ a little. Look for the idea, not the exact word.</p>

<h2>1. Date, time and time zone</h2>
<p>Every photo stores the date and time in its internal data (EXIF). If they are wrong, you will not be able to sort or find anything later. If you travel, change the time zone when you arrive.</p>
<p><strong>Sony A7 III:</strong> Setup → Area Setting and Date/Time Setup.</p>

<h2>2. Your name in every file</h2>
<p>Most cameras can write the author's name and copyright into every photo. If an image circulates without credit, that information is still there.</p>
<p><strong>Sony A7 III:</strong> Setup → Copyright Info → Write Copyright Info: On, then fill in Set Photographer and Set Copyright.</p>

<h2>3. Format the card in the camera</h2>
<p>Before using a new card, or one that has been in another camera, format it from the menu. It prevents write errors and corrupted files. Careful: it erases everything on the card.</p>
<p><strong>Sony A7 III:</strong> Setup → Format.</p>

<h2>4. No shooting without a card</h2>
<p>Many cameras are set to fire without a card, as a demo mode. It is the saddest way to lose a whole session.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Release w/o Card: Disable.</p>

<h2>5. Shoot RAW</h2>
<p>A JPEG is a photo already processed by the camera. RAW keeps all the sensor data and leaves far more room to recover highlights and shadows when editing. If you want both, choose RAW + JPEG.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → Quality: RAW (or RAW &amp; JPEG). Under RAW File Type, Compressed takes half the space; Uncompressed keeps the most data.</p>

<h2>6. See the real exposure on screen</h2>
<p>On a mirrorless camera, the screen and viewfinder can show the photo exactly as it will come out. With this option off, you always see a "correct" image, even if the photo will come out dark.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Live View Display → Setting Effect ON.</p>

<h2>7. Histogram and grid in view</h2>
<p>The <a href="/en/blog/como-leer-el-histograma/">histogram</a> tells you whether you are blowing highlights before you shoot. The grid helps keep the horizon straight and place the subject.</p>
<p><strong>Sony A7 III:</strong> the DISP button cycles the on-screen information; in Camera Settings 2 → DISP Button you choose which views appear. The grid is in Camera Settings 2 → Grid Line: Rule of 3rds Grid.</p>

<h2>8. Turn off auto review and the beep</h2>
<p>Looking at every photo after you take it pulls you out of the scene just when the next shot may come. The focus beep is a nuisance on the street, at an event or at a ceremony.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 2 → Auto Review: Off, and Audio signals: Off.</p>

<h2>9. Continuous focus and eye detection</h2>
<p>Continuous focus follows the subject as it moves. Face and eye detection does almost all the work in portraits.</p>
<p><strong>Sony A7 III:</strong> Focus Mode: AF-C (Continuous AF) and Focus Area: Wide or Zone to start. With up-to-date firmware, eye detection is enabled under Face/Eye AF Set.</p>

<h2>10. Back-button focus</h2>
<p>Separating focus from the shutter is the setting that changes your way of working the most. The rear button focuses; the shutter button only fires. You can focus once, recompose and shoot several frames without the camera refocusing, or hold the button down to track a moving subject.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → AF w/ shutter: Off. The AF-ON button is already assigned to focusing.</p>

<h2>One more, if you use auto ISO</h2>
<p>In A, S or M mode with auto ISO, the camera may pick a shutter speed that is too slow and the photo comes out blurred. Many cameras let you set a minimum speed.</p>
<p><strong>Sony A7 III:</strong> Camera Settings 1 → ISO AUTO Min. SS: Faster, or a fixed value such as 1/125.</p>

<h2>Before you head out</h2>
<ul>
<li>Fully charge the battery and, if you can, carry a spare.</li>
<li>Check that exposure compensation is at 0.</li>
<li>Pick one mode and stick with it for the whole outing. To start, <a href="/en/blog/modos-de-la-camara/">aperture priority</a>.</li>
</ul>
<p>With these settings the camera stops deciding for you. What is left is to go out and photograph.</p>
<p class="next">Previous: <a href="/en/blog/que-camara-comprar-para-empezar/">Which camera to buy to start photographing</a>. Next: <a href="/en/blog/que-lente-comprar/">Which lens to buy</a>.</p>
"""
 },
},
{
 "slug": "que-lente-comprar",
 "date": "2026-11-27",
 "image": "tablas-forte",
 "es": {
  "title": 'Qué lente comprar: para qué sirve cada focal y cuál conviene primero',
  "desc": 'Distancia focal, apertura, zoom o fijo, sensor recortado y precios aproximados. Una guía simple para elegir tu primer lente y el siguiente.',
  "cat": "Equipo",
  "body": """
<p class="lead">Después de la cámara, el lente es la compra que más cambia tus fotos. Antes de gastar, conviene entender dos números y para qué sirve cada distancia focal. Con eso, la elección se hace mucho más simple.</p>

<h2>Los dos números de un lente</h2>
<p><strong>La distancia focal</strong>, en milímetros (24 mm, 50 mm, 200 mm), dice cuánto de la escena entra en la foto. Un número chico abarca mucho; uno grande acerca lo que está lejos.</p>
<p><strong>La apertura máxima</strong> (f/1.8, f/2.8, f/4) dice cuánta luz deja pasar. Cuanto más chico el número, más luz y más fondo desenfocado. Si no tenés claro qué es, empezá por el <a href="/blog/triangulo-de-exposicion/">triángulo de exposición</a>.</p>
<p>Un lente <strong>zoom</strong> (por ejemplo 28-70 mm) cambia de focal girando un anillo. Un lente <strong>fijo</strong> (por ejemplo 50 mm) tiene una sola focal: no hace zoom, pero suele ser más luminoso, más chico y más barato.</p>

<h2>Si tu cámara tiene sensor recortado</h2>
<p>En cámaras APS-C, como la mayoría de las de entrada, el sensor es más chico y recorta la imagen. Para saber cómo se comporta un lente, multiplicá la focal por 1,5 (por 1,6 en Canon). Un 50 mm en APS-C encuadra como un 75 mm. Un 35 mm, como un 50 mm.</p>

<h2>Para qué sirve cada focal</h2>
<ul>
<li><strong>14 a 24 mm, gran angular:</strong> paisajes, arquitectura e interiores. Entra todo, pero deforma lo que está cerca: no sirve para retratos de cara.</li>
<li><strong>28 a 35 mm:</strong> calle y fotografía documental. Muestra a la persona y su contexto, parecido a como lo vemos al caminar.</li>
<li><strong>50 mm:</strong> la focal "normal". Sirve para casi todo: calle, retrato de medio cuerpo, detalles. Es la mejor escuela.</li>
<li><strong>85 mm:</strong> el retrato clásico. Favorece las caras y separa al sujeto de un fondo desenfocado.</li>
<li><strong>70 a 300 mm, teleobjetivo:</strong> deporte, surf, fauna y detalles lejanos. Comprime la distancia: las olas de Nazaré y el faro parecen estar uno encima del otro.</li>
<li><strong>Macro:</strong> enfoca muy cerca y muestra texturas que a simple vista no se ven.</li>
</ul>

<h2>El lente del kit no es malo</h2>
<p>El zoom que viene con la cámara (18-55 mm, 28-70 mm o similar) cubre de gran angular a retrato suave y alcanza para aprender. Su límite es la luz: con f/3.5 a f/5.6, de noche o en interiores tenés que subir mucho el ISO, y el fondo casi nunca queda desenfocado.</p>
<p>Antes de comprar otro, usalo a fondo. Fijate en qué focal sacás tus fotos favoritas: el dato está en la información de cada archivo. Esa es la focal que te conviene comprar.</p>

<h2>El primer lente: un 50 mm f/1.8</h2>
<p>Para casi cualquiera, la mejor primera compra es un fijo luminoso. En cuadro completo, un 50 mm f/1.8; en APS-C, un 35 mm f/1.8 encuadra parecido. Es chico, liviano y barato, y te da tres cosas que el kit no tiene: fondo desenfocado, buena calidad y fotos sin flash cuando hay poca luz.</p>
<p>Además, al no tener zoom, te obliga a moverte para encuadrar. Ese ejercicio mejora la composición más rápido que cualquier lente caro. Es el que uso en la Sony A7 III para retratos.</p>

<h2>Precios aproximados</h2>
<p>Valores orientativos en dólares, para lentes nuevos en Estados Unidos. En Argentina suelen ser más altos; usados, bastante más bajos.</p>
<ul>
<li><strong>50 mm f/1.8 de marca</strong> (Canon RF, Sony FE, Nikon Z): entre USD 200 y 300.</li>
<li><strong>50 mm f/1.8 de marcas alternativas</strong> (Viltrox, 7Artisans, Yongnuo, con autofoco): entre USD 100 y 200.</li>
<li><strong>Zoom luminoso f/2.8</strong> (Tamron 28-75 mm, Sigma 28-70 mm): entre USD 700 y 900.</li>
<li><strong>Teleobjetivo básico</strong> (70-300 mm o 75-300 mm): entre USD 250 y 550.</li>
<li><strong>Gran angular</strong> (por ejemplo 10-18 mm para APS-C o 16-35 mm f/4 para cuadro completo): entre USD 300 y 1.000.</li>
</ul>

<h2>Marcas alternativas y usados</h2>
<p>Sigma, Tamron, Samyang y Viltrox fabrican lentes para las monturas de Sony, Canon, Nikon y Fujifilm, muchas veces a la mitad de precio que los de la marca de la cámara y con muy buena calidad. Fijate siempre que digan la montura exacta de tu cámara.</p>
<p>Si comprás usado, revisalo contra la luz: que no tenga hongos (manchas como telarañas), rayas profundas ni polvo excesivo adentro. Probalo en tu cámara y verificá que enfoque rápido y que el diafragma funcione en todas las aperturas.</p>

<h2>Después del primero</h2>
<p>El segundo lente depende de lo que fotografiás, no de lo que tiene otra gente:</p>
<ul>
<li>Retratos: un 85 mm f/1.8.</li>
<li>Calle y viajes: un 28 o 35 mm, o un zoom f/2.8 para no cambiar lentes.</li>
<li>Deporte, surf o fauna: un teleobjetivo.</li>
<li>Paisaje, arquitectura o propiedades: un gran angular.</li>
</ul>

<h2>Un ejercicio antes de comprar</h2>
<p>Durante una semana, sacá todas tus fotos en una sola focal. Si tenés zoom, dejalo fijo en 35 o 50 mm y no lo toques. Al principio incomoda; al tercer día empezás a ver encuadres que antes no veías. Al final de la semana vas a saber si esa focal es para vos.</p>
<p class="next">Lectura anterior: <a href="/blog/como-configurar-una-camara-nueva/">Cómo configurar una cámara nueva</a>. Siguiente: <a href="/blog/areas-de-enfoque/">Áreas de enfoque</a>.</p>
"""
 },
 "en": {
  "title": 'Which lens to buy: what each focal length is for and which to get first',
  "desc": 'Focal length, aperture, zoom or prime, crop sensors and approximate prices. A simple guide to choosing your first lens and the next one.',
  "cat": "Gear",
  "body": """
<p class="lead">After the camera, the lens is the purchase that changes your photographs the most. Before spending, it helps to understand two numbers and what each focal length is for. With that, the choice becomes much simpler.</p>

<h2>The two numbers on a lens</h2>
<p><strong>Focal length</strong>, in millimetres (24 mm, 50 mm, 200 mm), tells you how much of the scene fits in the frame. A small number takes in a lot; a large one brings distant things closer.</p>
<p><strong>Maximum aperture</strong> (f/1.8, f/2.8, f/4) tells you how much light it lets in. The smaller the number, the more light and the more background blur. If that is not clear yet, start with the <a href="/en/blog/triangulo-de-exposicion/">exposure triangle</a>.</p>
<p>A <strong>zoom</strong> lens (for example 28-70 mm) changes focal length when you turn a ring. A <strong>prime</strong> lens (for example 50 mm) has a single focal length: it does not zoom, but it is usually brighter, smaller and cheaper.</p>

<h2>If your camera has a crop sensor</h2>
<p>APS-C cameras, like most entry-level models, have a smaller sensor that crops the image. To know how a lens behaves, multiply its focal length by 1.5 (1.6 on Canon). A 50 mm on APS-C frames like a 75 mm. A 35 mm, like a 50 mm.</p>

<h2>What each focal length is for</h2>
<ul>
<li><strong>14 to 24 mm, wide angle:</strong> landscapes, architecture and interiors. Everything fits, but it distorts what is close: not for face portraits.</li>
<li><strong>28 to 35 mm:</strong> street and documentary photography. It shows the person and their context, much as we see them when walking.</li>
<li><strong>50 mm:</strong> the "normal" focal length. It works for almost everything: street, half-body portraits, details. It is the best school.</li>
<li><strong>85 mm:</strong> the classic portrait lens. It flatters faces and separates the subject from a blurred background.</li>
<li><strong>70 to 300 mm, telephoto:</strong> sport, surf, wildlife and distant details. It compresses distance: the waves of Nazaré and the lighthouse look stacked on top of each other.</li>
<li><strong>Macro:</strong> it focuses very close and shows textures you cannot see with the naked eye.</li>
</ul>

<h2>The kit lens is not bad</h2>
<p>The zoom that comes with the camera (18-55 mm, 28-70 mm or similar) covers wide angle to gentle portrait and is enough to learn. Its limit is light: at f/3.5 to f/5.6, at night or indoors you have to raise ISO a lot, and the background rarely blurs.</p>
<p>Before buying another, use it fully. Check which focal length your favourite photographs were taken at: it is in each file's information. That is the focal length worth buying.</p>

<h2>The first lens: a 50 mm f/1.8</h2>
<p>For almost anyone, the best first purchase is a bright prime. On full frame, a 50 mm f/1.8; on APS-C, a 35 mm f/1.8 frames similarly. It is small, light and cheap, and it gives you three things the kit lens does not: background blur, good image quality and photographs without flash in low light.</p>
<p>Also, because it does not zoom, it makes you move to frame. That exercise improves composition faster than any expensive lens. It is the one I use on the Sony A7 III for portraits.</p>

<h2>Approximate prices</h2>
<p>Guide prices in US dollars, for new lenses in the United States. Used lenses cost considerably less.</p>
<ul>
<li><strong>Brand 50 mm f/1.8</strong> (Canon RF, Sony FE, Nikon Z): USD 200 to 300.</li>
<li><strong>Third-party 50 mm f/1.8</strong> (Viltrox, 7Artisans, Yongnuo, with autofocus): USD 100 to 200.</li>
<li><strong>Bright f/2.8 zoom</strong> (Tamron 28-75 mm, Sigma 28-70 mm): USD 700 to 900.</li>
<li><strong>Basic telephoto</strong> (70-300 mm or 75-300 mm): USD 250 to 550.</li>
<li><strong>Wide angle</strong> (for example 10-18 mm for APS-C or 16-35 mm f/4 for full frame): USD 300 to 1,000.</li>
</ul>

<h2>Third-party brands and used lenses</h2>
<p>Sigma, Tamron, Samyang and Viltrox make lenses for Sony, Canon, Nikon and Fujifilm mounts, often at half the price of the camera brand's own and with very good quality. Always check that they state your camera's exact mount.</p>
<p>If you buy used, hold the lens up to the light: no fungus (marks like cobwebs), no deep scratches and no excessive dust inside. Try it on your camera and check that it focuses quickly and that the aperture works at every setting.</p>

<h2>After the first one</h2>
<p>The second lens depends on what you photograph, not on what other people own:</p>
<ul>
<li>Portraits: an 85 mm f/1.8.</li>
<li>Street and travel: a 28 or 35 mm, or an f/2.8 zoom so you do not change lenses.</li>
<li>Sport, surf or wildlife: a telephoto.</li>
<li>Landscape, architecture or property: a wide angle.</li>
</ul>

<h2>One exercise before buying</h2>
<p>For a week, take all your photographs at a single focal length. If you have a zoom, leave it at 35 or 50 mm and do not touch it. At first it feels awkward; by the third day you start seeing frames you did not see before. By the end of the week you will know whether that focal length is for you.</p>
<p class="next">Previous: <a href="/en/blog/como-configurar-una-camara-nueva/">How to set up a new camera</a>. Next: <a href="/en/blog/areas-de-enfoque/">Focus areas</a>.</p>
"""
 },
},
{
 "slug": "como-hacer-un-buen-retrato",
 "date": "2026-12-11",
 "image": "familia",
 "es": {
  "title": 'Cómo hacer un buen retrato con luz natural',
  "desc": 'Luz de ventana, distancia y lente, ajustes, encuadre y cómo dirigir a alguien que no es modelo. Lo esencial para retratar mejor.',
  "cat": "Fundamentos",
  "body": """
<p class="lead">Un buen retrato depende menos del equipo que de tres decisiones: dónde está la luz, a qué distancia te parás y cómo hacés sentir a la persona. Las tres se pueden aprender con una ventana y alguien que quiera posar.</p>

<h2>1. Buscá luz suave</h2>
<p>La luz dura del mediodía marca ojeras y hace entrecerrar los ojos. Para retratos sirve la luz grande y suave:</p>
<ul>
<li><strong>Una ventana sin sol directo.</strong> Ubicá a la persona a uno o dos metros, girada unos 45 grados hacia la luz. Un lado de la cara queda iluminado y el otro en sombra suave.</li>
<li><strong>Sombra abierta.</strong> La sombra de un árbol o un alero, con cielo abierto adelante. La luz es pareja a cualquier hora.</li>
<li><strong>Hora dorada.</strong> La última hora antes de la puesta del sol: luz baja, cálida y lateral.</li>
</ul>
<p>Si el lado oscuro queda muy negro, poné una cartulina blanca del otro lado para devolver luz. Y fijate que en los ojos aparezca el reflejo de la ventana o del cielo: es lo que hace que una mirada parezca viva.</p>

<h2>2. Alejate y usá una focal más larga</h2>
<p>Muy cerca y con gran angular, la nariz crece y las orejas se achican. No es el lente el que deforma, es la distancia. Para cara y hombros funciona un 50 u 85 mm a dos o tres metros. Con el celular, pasá al 2x o 3x y alejate un paso. Si tenés dudas sobre qué lente usar, está explicado en <a href="/blog/que-lente-comprar/">qué lente comprar</a>.</p>

<h2>3. Los ajustes</h2>
<ul>
<li><strong>Prioridad de apertura</strong>, entre f/1.8 y f/2.8 para una persona; f/4 a f/5.6 para un grupo.</li>
<li><strong>Velocidad de 1/200 o más rápida.</strong> La gente se mueve más de lo que parece.</li>
<li><strong>Foco en el ojo más cercano a la cámara.</strong> Activá la detección de ojos si tu cámara la tiene. Con aperturas abiertas, un error de pocos centímetros deja el ojo borroso.</li>
</ul>

<h2>4. Encuadre y fondo</h2>
<p>Cámara a la altura de los ojos. No cortes en las articulaciones: ni cuello, ni codos, ni rodillas. Si la persona mira hacia un costado, dejá aire de ese lado. Y antes de disparar, mirá los bordes: un poste que sale de la cabeza arruina un buen retrato. Cuanto más lejos esté el fondo, más se desenfoca.</p>

<h2>5. Dirigí hablando, no posando</h2>
<p>Casi nadie está cómodo frente a una cámara. Lo que más ayuda es conversar mientras disparás y mostrar una foto que te guste a los pocos minutos. Algunas indicaciones simples:</p>
<ul>
<li>Mentón un poco adelante y abajo.</li>
<li>Peso en la pierna de atrás.</li>
<li>Manos ocupadas: un bolsillo, el pelo, una taza.</li>
<li>Mirar lejos y volver a la cámara cuando contás tres.</li>
</ul>
<p>Evitá pedir "sonreí". La sonrisa que sirve es la que aparece cuando la persona se ríe de verdad.</p>

<h2>Un ejercicio</h2>
<p>Con la misma persona y la misma ventana, hacé tres fotos: de frente a la luz, a 45 grados y de costado. Ponelas una al lado de la otra. En esa comparación está la mitad de lo que hay que saber sobre retrato.</p>
<p>Y antes de publicar el retrato de alguien, pedile permiso.</p>
<p class="next">Lectura anterior: <a href="/blog/areas-de-enfoque/">Áreas de enfoque</a>.</p>
"""
 },
 "en": {
  "title": 'How to take a good portrait with natural light',
  "desc": 'Window light, distance and lens, settings, framing and how to direct someone who is not a model. The essentials for better portraits.',
  "cat": "Fundamentals",
  "body": """
<p class="lead">A good portrait depends less on gear than on three decisions: where the light is, how far away you stand and how you make the person feel. All three can be learned with a window and someone willing to pose.</p>

<h2>1. Look for soft light</h2>
<p>Hard midday light marks dark circles and makes people squint. Portraits need large, soft light:</p>
<ul>
<li><strong>A window without direct sun.</strong> Place the person one or two metres away, turned about 45 degrees towards the light. One side of the face is lit and the other falls into soft shadow.</li>
<li><strong>Open shade.</strong> The shade of a tree or an awning, with open sky in front. The light is even at any time of day.</li>
<li><strong>Golden hour.</strong> The last hour before sunset: low, warm, side light.</li>
</ul>
<p>If the dark side is too black, put a white card on the other side to bounce light back. And check that the reflection of the window or the sky appears in the eyes: it is what makes a gaze look alive.</p>

<h2>2. Step back and use a longer focal length</h2>
<p>Very close and with a wide angle, the nose grows and the ears shrink. It is not the lens that distorts, it is the distance. For head and shoulders, a 50 or 85 mm at two or three metres works well. With a phone, switch to 2x or 3x and take a step back. If you are unsure which lens to use, see <a href="/en/blog/que-lente-comprar/">which lens to buy</a>.</p>

<h2>3. Settings</h2>
<ul>
<li><strong>Aperture priority</strong>, between f/1.8 and f/2.8 for one person; f/4 to f/5.6 for a group.</li>
<li><strong>Shutter speed of 1/200 or faster.</strong> People move more than it seems.</li>
<li><strong>Focus on the eye closest to the camera.</strong> Turn on eye detection if your camera has it. At wide apertures, a few centimetres of error leaves the eye blurred.</li>
</ul>

<h2>4. Framing and background</h2>
<p>Camera at eye level. Do not crop at the joints: not the neck, elbows or knees. If the person looks to one side, leave space on that side. And before shooting, check the edges: a post growing out of someone's head ruins a good portrait. The further away the background, the more it blurs.</p>

<h2>5. Direct by talking, not posing</h2>
<p>Almost no one is comfortable in front of a camera. What helps most is talking while you shoot and showing a photo you like after a few minutes. A few simple directions:</p>
<ul>
<li>Chin slightly forward and down.</li>
<li>Weight on the back leg.</li>
<li>Busy hands: a pocket, hair, a cup.</li>
<li>Look away and come back to the camera on the count of three.</li>
</ul>
<p>Avoid asking people to "smile". The smile that works is the one that appears when they actually laugh.</p>

<h2>One exercise</h2>
<p>With the same person and the same window, take three photos: facing the light, at 45 degrees and side-on. Put them next to each other. Half of what there is to know about portraits is in that comparison.</p>
<p>And before publishing someone's portrait, ask for their permission.</p>
<p class="next">Previous: <a href="/en/blog/areas-de-enfoque/">Focus areas</a>.</p>
"""
 },
},
{
 "slug": "areas-de-enfoque",
 "date": "2026-12-04",
 "image": "gato-muro",
 "es": {
  "title": 'Áreas de enfoque: dónde enfoca tu cámara y cuál elegir',
  "desc": 'Ancho, Zona, Centro, Punto flexible, Punto flexible expandido y Seguimiento, explicados con la Sony A7 III. Cuándo usar cada una.',
  "cat": "Fundamentos",
  "body": """
<p class="lead">Una foto puede estar perfectamente enfocada y aun así estar mal: nítida en la pared de atrás y borrosa en la cara. Casi siempre el problema es el área de enfoque, la parte de la imagen donde la cámara busca enfocar. Elegirla bien es una de las decisiones que más cambian tus fotos.</p>

<h2>Qué es el área de enfoque</h2>
<p>Cuando apretás el botón de enfoque, la cámara no mira toda la escena por igual. Busca qué enfocar dentro de una zona del cuadro. Esa zona puede ser toda la imagen, un recuadro, el centro o un punto pequeño, y la elegís vos.</p>
<p>Va de la mano con el modo de enfoque: AF-S enfoca una vez y se queda quieto; AF-C sigue enfocando mientras el sujeto se mueve. Uno define <em>cuándo</em> enfoca la cámara; el área define <em>dónde</em>.</p>
<p>En la Sony A7 III se cambia en MENU → Ajustes de cámara1 → Área de enfoque, o desde el menú Fn. Los nombres de este artículo son los que aparecen en el menú en español.</p>

<h2>Ancho</h2>
<p>La cámara busca en toda la imagen y decide sola qué enfocar. Suele elegir lo más cercano o lo que tiene más contraste.</p>
<p><strong>Cuándo sirve:</strong> sujetos que se mueven de forma imprevisible, como chicos o animales, o cuando no tenés tiempo de mover el punto. Con la detección de ojos activada funciona mejor, porque la cámara prioriza las caras.</p>
<p><strong>El problema:</strong> a veces enfoca el fondo, una rama o un objeto en primer plano en vez de la persona.</p>

<h2>Zona</h2>
<p>Ubicás un recuadro en una parte del cuadro y la cámara elige qué enfocar dentro de él. Es un punto medio: vos decís dónde está el sujeto, la cámara se ocupa del detalle.</p>
<p><strong>Cuándo sirve:</strong> personas, eventos, deporte y todo lo que se mueve dentro de una parte conocida del encuadre. Un patinador que entra por la izquierda de la rampa, alguien que camina hacia vos. Con AF-C, es la opción más confiable para movimiento.</p>

<h2>Centro</h2>
<p>La cámara enfoca solo lo que está en el centro del cuadro. Es la opción más simple y predecible.</p>
<p><strong>Cuándo sirve:</strong> cuando el sujeto está en el medio, o con la técnica de enfocar y recomponer: centrás, enfocás, mantenés el enfoque y movés la cámara para encuadrar. Con aperturas muy abiertas y de cerca, al recomponer el foco se puede correr un poco.</p>

<h2>Punto flexible</h2>
<p>Elegís un punto exacto y lo movés con el joystick (multiselector) o tocando la pantalla. Tiene tres tamaños: S, M y L.</p>
<p><strong>Cuándo sirve:</strong> objetos quietos, detalles, interiores, retratos posados y cualquier escena donde haya varias cosas a distinta distancia y quieras decidir vos cuál queda nítida. Un gato sobre un muro con ramas adelante, el ojo de una persona, una textura.</p>

<h2>Punto flexible expandido</h2>
<p>En el menú aparece como "Punto flex. expandid.". Funciona como el punto flexible, pero si la cámara no logra enfocar en ese punto, usa los puntos de alrededor como respaldo.</p>
<p><strong>Cuándo sirve:</strong> sujetos chicos que se mueven un poco, como un pájaro en una rama, o cuando el punto exacto tiene poco contraste.</p>

<h2>Seguimiento (o AF de bloqueo)</h2>
<p>Según la versión del menú, aparece como "Seguimiento" o como "AF de bloqueo": por ejemplo, "AF de bloqueo: Punto flex. expan.". No es un área más, sino una forma de usarlas. Elegís dónde empieza (Ancho, Zona, Centro, Punto flexible o Punto flexible expandido) y, mientras mantenés el enfoque en AF-C, la cámara sigue al sujeto por todo el cuadro aunque se aleje del punto inicial.</p>
<p><strong>Cuándo sirve:</strong> sujetos que cruzan el encuadre, deporte, mascotas corriendo.</p>

<h2>Una regla para empezar</h2>
<p>Si se mueve, Zona con AF-C. Si está quieto, Punto flexible con AF-S. Con esas dos combinaciones resolvés casi todas las situaciones. Ancho y Seguimiento quedan para cuando el sujeto es imprevisible.</p>
<p>Un consejo más: si separás el enfoque del disparador y enfocás con el botón trasero, el área de enfoque se vuelve todavía más útil. Está explicado en <a href="/blog/como-configurar-una-camara-nueva/">cómo configurar una cámara nueva</a>.</p>

<h2>Un ejercicio</h2>
<p>Buscá una escena con algo adelante y algo atrás, por ejemplo una persona frente a una reja. Sacá la misma foto en Ancho y en Punto flexible sobre los ojos. Compará dónde quedó el foco en cada una.</p>
<p class="next">Lectura anterior: <a href="/blog/que-lente-comprar/">Qué lente comprar</a>.</p>
"""
 },
 "en": {
  "title": 'Focus areas: where your camera focuses and which one to choose',
  "desc": 'Wide, Zone, Center, Flexible Spot, Expanded Flexible Spot and Tracking, explained with the Sony A7 III. When to use each one.',
  "cat": "Fundamentals",
  "body": """
<p class="lead">A photo can be perfectly focused and still be wrong: sharp on the wall behind and blurred on the face. Almost always the problem is the focus area, the part of the frame where the camera looks for focus. Choosing it well is one of the decisions that changes your photos the most.</p>

<h2>What the focus area is</h2>
<p>When you press the focus button, the camera does not look at the whole scene equally. It looks for something to focus on inside a part of the frame. That part can be the whole image, a box, the centre or a small point, and you choose it.</p>
<p>It works together with the focus mode: AF-S focuses once and stays put; AF-C keeps focusing while the subject moves. One defines <em>when</em> the camera focuses; the area defines <em>where</em>.</p>
<p>On the Sony A7 III it is set in MENU → Camera Settings1 → Focus Area, or from the Fn menu. The names below are the ones in the English menu, with the Spanish menu names in brackets.</p>

<h2>Wide (Ancho)</h2>
<p>The camera searches the whole frame and decides on its own what to focus on. It tends to pick whatever is closest or has the most contrast.</p>
<p><strong>When it works:</strong> subjects that move unpredictably, like children or animals, or when you have no time to move the point. It works better with eye detection on, because the camera gives priority to faces.</p>
<p><strong>The problem:</strong> sometimes it focuses on the background, a branch or something in the foreground instead of the person.</p>

<h2>Zone (Zona)</h2>
<p>You place a box in part of the frame and the camera chooses what to focus on inside it. It is a middle ground: you say where the subject is, the camera handles the detail.</p>
<p><strong>When it works:</strong> people, events, sport and anything that moves within a known part of the frame. A skater coming in from the left of the ramp, someone walking towards you. With AF-C, it is the most reliable option for movement.</p>

<h2>Center (Centro)</h2>
<p>The camera focuses only on what is in the centre of the frame. It is the simplest and most predictable option.</p>
<p><strong>When it works:</strong> when the subject is in the middle, or with focus and recompose: centre, focus, hold focus and move the camera to frame. At very wide apertures and close distances, recomposing can shift the focus slightly.</p>

<h2>Flexible Spot (Punto flexible)</h2>
<p>You choose an exact point and move it with the joystick (multi-selector) or by touching the screen. It comes in three sizes: S, M and L.</p>
<p><strong>When it works:</strong> still objects, details, interiors, posed portraits and any scene with several things at different distances where you want to decide which one is sharp. A cat on a wall with branches in front, a person's eye, a texture.</p>

<h2>Expanded Flexible Spot (Punto flexible expandido)</h2>
<p>It works like Flexible Spot, but if the camera cannot focus on that point, it uses the surrounding points as a backup.</p>
<p><strong>When it works:</strong> small subjects that move a little, like a bird on a branch, or when the exact point has little contrast.</p>

<h2>Tracking (Seguimiento or AF de bloqueo)</h2>
<p>Depending on the menu version, it appears as "Tracking" or as "Lock-on AF" ("AF de bloqueo" in Spanish). It is not another area but a way of using them. You choose where it starts (Wide, Zone, Center, Flexible Spot or Expanded Flexible Spot) and, while you hold focus in AF-C, the camera follows the subject across the frame even if it moves away from the starting point.</p>
<p><strong>When it works:</strong> subjects crossing the frame, sport, pets running.</p>

<h2>A rule to start with</h2>
<p>If it moves, Zone with AF-C. If it is still, Flexible Spot with AF-S. Those two combinations cover almost every situation. Wide and Tracking are for when the subject is unpredictable.</p>
<p>One more tip: if you separate focus from the shutter and focus with the back button, the focus area becomes even more useful. It is explained in <a href="/en/blog/como-configurar-una-camara-nueva/">how to set up a new camera</a>.</p>

<h2>One exercise</h2>
<p>Find a scene with something in front and something behind, for example a person in front of a fence. Take the same photo in Wide and in Flexible Spot on the eyes. Compare where the focus landed in each.</p>
<p class="next">Previous: <a href="/en/blog/que-lente-comprar/">Which lens to buy</a>.</p>
"""
 },
},
]

# Publicación programada: solo se publican los artículos cuya fecha ya llegó (hora de Buenos Aires).
import datetime as _dt
import os as _os
_HOY = _os.environ.get("HOY") or (_dt.datetime.utcnow() - _dt.timedelta(hours=3)).date().isoformat()
POSTS = [p for p in POSTS if p["date"] <= _HOY]
