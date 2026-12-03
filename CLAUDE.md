# Draco Fénix · Producción

App de seguimiento del canal de YouTube Draco Fénix (crimen real narrado desde la investigación).

- Servidor: `server.js`, Node sin dependencias. Interfaz: `public/`. Datos: `data/`.
- Todo el texto visible va en español de Colombia, con tildes.
- El avance de un video se registra con `node scripts/avance.mjs <id> <paso> <estado> "nota"`, seguido de commit y push a `main`. El flujo de GitHub Actions `desplegar.yml` copia cada cambio al VPS.
- Un video nuevo es un archivo `data/videos/NNN-slug.json` con la misma estructura que `001-pozzetto.json`.
- Cuando un video sale, se le pone `publicado_el` (fecha ISO) en su archivo: el tablero muestra entonces «Publicado el…». Sin ese dato, el día de la fecha planeada dice «Sale hoy, 6:00 p. m.» hasta esa hora y «Publicado hoy» después.
- Metas de monetización por plataforma: `metas_plataformas` en `data/canal.json` (seguidores con su fecha, y cada programa con requisitos, disponibilidad en Colombia y fuente). Se ven en «Canal y metas» y la primera meta de cada red, en el tablero.
- Diseño del tablero (28 de noviembre de 2026): archivo de casos, con cada video como carpeta de manila; tipografías Big Shoulders Display e IBM Plex Sans; colores del avatar (azul tinta, oro y rojo sangre). Lo terminado se pliega: pasos hechos, casos cerrados, hitos cumplidos y, en el cronograma, lo hecho se oculta hasta pedirlo. Los casos (en producción, cerrados y el selector de videos) van en orden descendente, del video más reciente al primero (pedido del creador del 2 de diciembre de 2026).
- Nunca subir `.env` ni contraseñas. No guardar guiones completos ni datos personales de víctimas en este repositorio; solo enlaces y resúmenes.

## Orden de trabajo

- La investigación y la verificación de hechos (pasos 2 a 4) se terminan antes de escribir el guion (paso 5): cada dato del guion queda con su fuente abierta y revisada.
- La voz no se graba mientras quede un dato sin verificar.

## Criterio visual del canal

Referencia del creador: el canal Fusgo. Se mezclan imágenes reales con material de apoyo, según lo que diga la voz.

### El material real va siempre primero (decisión del creador del 29 de noviembre de 2026, desde el video 4)

Sin material real el video queda sin evidencias ni pruebas y parece falso. El material de archivo («stock») es solo el apoyo para cuando no exista material real.

- Antes de buscar material de archivo, se busca y se descarga todo el material real del caso: videos y fotos de los hechos, de los lugares reales, de las personas y de los documentos. Se guarda en 05_Evidencias con su archivo de créditos (fuente, cuenta o autor, fecha y enlace).
- Orden de búsqueda: publicaciones oficiales (Policía, Fiscalía, Ministerio de Defensa, Presidencia, alcaldías, cortes y comisiones), material con licencia libre (Wikimedia Commons, informes con licencia abierta) y prensa mostrada como evidencia citada (página o titular en pantalla, con medio y fecha). El video de un medio con su marca solo se usa si el creador lo decide.
- El gancho (primeros 30 segundos) se arma con material real del caso más reciente o más fuerte; nunca todo de archivo.
- Cada frase sobre una persona, un lugar, un documento o un hecho concreto lleva material real. Un plano de archivo solo entra si se buscó material real para esa frase y no existe; en ese caso lleva su rótulo «IMAGEN DE ARCHIVO».
- Cada toma real lleva su rótulo de lugar, fecha y fuente.
- Caras (decisión del creador del 1 de diciembre de 2026, 7:53 p. m., desde el video 6 v2): las personas involucradas en el caso, víctimas y victimarios (también capturados, familiares y testigos que hablan del caso), van sin difuminar. Solo se difuminan los ajenos al caso: policías, militares y agentes del CTI, personal (staff) y transeúntes. Lo que la fuente oficial ya publicó pixelado queda como está. Siguen difuminados siempre: los menores de edad, sean víctimas, autores o testigos (artículo 47 de la Ley 1098 de 2006), y el cuerpo, las heridas y la cara de una víctima en material de escena del crimen (regla de anuncios, más abajo). Quien no tiene condena se nombra «capturado», «procesado», «señalado» o «presunto responsable». Antes, desde el video 1, iban difuminadas las caras de víctimas, rehenes, familiares y capturados.
- Mientras la voz narra los hechos, en pantalla se ve cuál es el caso: fotos y videos reales de las personas, del lugar y del momento (cámaras de seguridad, la foto de las víctimas, las capturas), no un plano genérico. Con las caras de las víctimas difuminadas o con archivo, el público no sabe de qué caso se habla y se va (pedido del creador del 1 de diciembre de 2026, 8:03 p. m.: facilitarle a la gente quedarse viendo).
- Si una toma real es más corta que su frase, se ralentiza un poco o se parte la frase en más planos; no se repite ni se rellena con archivo.
- En la revisión de cada corte se informa cuántos segundos son de material real, de archivo y de gráficos, por bloque. Referencia: el corte v1 del video 4 tenía 30 segundos reales en 11:40 y el creador lo rechazó.
- Pedido del creador del 2 de diciembre de 2026, 2:35 p. m., al aprobar el guion del video 7 («estamos fallando bastante con el material real… priorízalo»): el material real es la primera tarea de cada video, antes del guion y otra vez con el guion aprobado. Con el guion aprobado se arma la lista de cobertura (cada frase con su archivo real, o marcada como hueco) y los huecos se buscan de nuevo antes de pensar en archivo: videos y audios oficiales antes que fotos y páginas; una foto con licencia libre de cada lugar que nombra la voz; las páginas oficiales y de prensa con el párrafo exacto que dice la voz. Al creador se le informa el porcentaje de frases y de segundos con material real, por bloque.

- Persona, lugar, documento o hecho concreto del caso: foto o video real, con fuente y licencia.
- Idea general o contexto (problemas de plata, soledad, una ciudad de noche, un trámite): foto o video de archivo («stock») acorde al tema, o una recreación sin personas, solo cuando no haya material real.
- Menos diapositivas de texto y nada de pantallas en negro largas: cada frase del guion debe tener una imagen que la acompañe.
- Las evidencias (cartas, páginas de prensa, pasaportes, sellos) no se tapan ni se reemplazan.
- Material real de baja resolución (menos de 1280 px de ancho, como el video de cámaras corporales de Defensa del video 3): no va a pantalla completa. Se enmarca y se centra, a no más de 2,5 veces su tamaño original, con su rótulo de fuente, lugar y fecha (decisión del creador del 26 de noviembre de 2026).
- El material de archivo nunca se presenta como si fuera del caso. Las recreaciones llevan el rótulo «RECREACIÓN».
- Los videos ya subidos no se modifican: las mejoras se aplican desde el siguiente video (decisión del creador del 26 de noviembre de 2026). Excepción pedida por el creador el 1 de diciembre de 2026: el video 6, subido pero aún sin publicar, se rehace (corte v2) y se sube de nuevo; YouTube no deja reemplazar el archivo, así que la v2 tiene enlace nuevo y la v1 pasa a privado. Enlace de la v2: https://youtu.be/sDQfMkzKKig (programado para el jueves 17 de diciembre de 2026, 6:00 p. m.).
- Desde el video 3: cortinilla v3 (fotos reales de stock en lugar de ilustraciones), la carpeta del expediente para «Abramos el expediente» y las fichas de verificación EN DEBATE, CONFIRMADO y ¿PURA CARRETA?. Están en 00_Plantilla_canal; la carpeta se genera con el número y el asunto de cada video.
- Canva Pro contratado por el creador el 25 de noviembre de 2026: sus fotos y videos de archivo son la fuente principal del material de apoyo. Fuera de Canva, solo recursos gratuitos; ninguna otra compra sin que el creador la pida.

### Material de archivo sin repetir (decisiones del creador del 26 y del 27 de noviembre de 2026, desde el video 3)

Repetir el mismo material de archivo le quita seriedad al video y desconecta a la audiencia.

- Ninguna foto o video de archivo («stock») se repite en un video, y todo el material de apoyo sale de Canva Pro (decisión del 27 de noviembre de 2026; reemplaza el máximo de dos apariciones del 26). Las recreaciones cuentan igual.
- Si faltan imágenes, se busca más material en Canva Pro o se usa una evidencia real; nunca se rellena repitiendo.
- Al buscar el material de un video, se cuentan las frases del guion que piden material de archivo y se consigue un clip distinto para cada una antes de armar el montaje. Los planos de archivo largos (10 s o más) se parten en dos clips distintos.
- Las evidencias y los lugares reales pueden volver cuando la voz los retoma, pero no en planos seguidos; al volver, se muestra otra parte del documento o con otro encuadre.
- Las fotos y el material real sí se pueden repetir (decisión del creador del 1 de diciembre de 2026, 8:15 p. m.), sobre todo cuando la voz habla de los victimarios: su cartel, sus fotos y las cámaras que los grabaron vuelven cada vez que se los nombra. Sin glorificarlos: nada de cámara lenta épica, música de triunfo, apodos destacados como marca ni planos que los muestren como protagonistas; la protagonista sigue siendo la investigación. La regla de no repetir se mantiene solo para el material de archivo («stock»).
- Videos de medios con su marca (decisión del creador del 1 de diciembre de 2026, 8:14 p. m.: «lo que más se pueda usar, sin infringir normas»): se usan como evidencia citada, en fragmentos cortos (unos pocos segundos cada uno), enmarcados, con el medio y la fecha en pantalla y la voz del canal alrededor; se prefiere lo que muestra a las personas del caso o material oficial que el medio emitió, sin el locutor del medio de fondo. Nada del momento del ataque, de cuerpos ni de heridas. Antes de publicar se revisa la verificación de derechos de autor de YouTube Studio: si aparece un reclamo, se recorta o se cambia el fragmento antes del estreno.
- Filtro de prensa (pedido del creador del 3 de diciembre de 2026, desde el video 7: «agrégale full filtros a los clips con riesgo»; el canal defiende el uso legítimo porque le da valor a esos videos): los fragmentos de medios con su marca (ITN, Fox News y similares) llevan un tratamiento fuerte de monitor de evidencia (casi sin color, sombras azul tinta y luces ámbar, curvatura de pantalla, separación de color, líneas de barrido, grano, viñeta y un 8 % más lentos), sin dejar de leerse: `filtro_prensa` en `montaje_v7/render.py`. El material oficial (Senado, fiscalías, Policía) no lo lleva. El filtro baja el riesgo de un reclamo automático, pero no lo elimina: la verificación de YouTube Studio se sigue revisando antes del estreno.
- Cada plano de la lista lleva `tipo` (archivo, recreacion, real o grafico), `fuente` (el archivo o el ID de Canva; dos recortes del mismo clip comparten fuente) y `encuadre`.
- Antes de renderizar, `node scripts/revisar_planos.mjs <planos.json>` (por defecto, una aparición por clip) debe pasar sin errores. Referencia: el video 2 (ya subido, no se modifica) usó 70 clips de archivo en 145 planos y 20 de ellos salieron tres veces o más; el tablero con hilo rojo salió 8 veces.

## Tono y meta de monetización

Meta a corto plazo del creador (24 de noviembre de 2026): monetizar pronto, con videos más viscerales que no pierdan los anuncios. El avance se ve en la sección Canal del tablero (`meta_corto_plazo` en `data/canal.json`).

- Visceral sí: abrir en el momento de más tensión, frases cortas, pausas y detalles macabros verificados (el olor que delató un escondite, lo que guardaba el asesino, una frase suya, una cifra que estremece).
- Cada detalle macabro tiene fuente y se dice una vez, sin describir heridas, sangre ni sufrimiento.
- Material real del caso (escena del crimen, evidencia, un cuerpo cubierto): decisión del creador del 26 de noviembre de 2026. Solo difuminado por completo, de modo que no se distinga sangre, heridas, el cuerpo ni la cara de la víctima; unos pocos segundos y mientras la voz explica la investigación. Nunca en la miniatura, el título ni el gancho (primeros 30 segundos), y nunca de víctimas menores de edad. Guías de anunciantes de YouTube: cuerpos totalmente difuminados en un video educativo reciben anuncios completos; con heridas visibles, anuncios limitados; fotos de escenas del crimen sin contexto, sin anuncios.
- Sin difuminar, nada de sangre, heridas, cadáveres ni restos en pantalla, tampoco en recreaciones: YouTube no paga anuncios en contenido impactante con gore o partes del cuerpo.
- Crímenes contra menores: el hecho, la cifra y la investigación, nunca cómo ocurrieron. El contenido centrado en el abuso infantil sigue sin anuncios completos.
- Otros temas sensibles (abuso sexual, violencia doméstica, suicidio) se pueden nombrar de paso y sin detalle gráfico: así reciben anuncios completos. Si uno de ellos es el foco de un segmento, los anuncios se limitan aunque el tratamiento sea documental.
- Título, miniatura y primeros segundos: tensión sí, imagen o palabra gráfica no.
- El asesino nunca es el héroe: la protagonista es la investigación.

## Gancho (dirección del creador del 30 de noviembre de 2026, desde el video 5)

Después de la entrada con material real, la voz dice quién habla, qué formato es y el título del video, para que la serie se recuerde: «Soy Draco Fénix, y esto no es un top: son tres casos…» y, al final del gancho, «Esto es «<título del video>»». Luego sigue la frase del canal y «Abramos el expediente, detective».

Estructura obligatoria del gancho (aclarada por el creador el 1 de diciembre de 2026; no se cambia sin que él lo pida):

1. Entrada, antes de «Soy Draco Fénix»: material real del caso en pantalla (videos, fotos, documentos oficiales) y, si existe, audio real. La voz de ElevenLabs sí puede sonar aquí, pero solo como introducción y contexto: el lugar, la época, el ambiente o una pregunta que abre. Casi no toca el caso en materia: ni los hechos, ni los nombres, ni el giro.
2. «Soy Draco Fénix, y esto no es un top: …»: aquí entra el caso. La voz dice el formato y da el contexto del caso en pocas frases, cada una con su documento real en pantalla.
3. «Esto es «<título del video>»».
4. La frase del canal: «Aquí no te cuento el cuento: te cuento la historia y la investigación».
5. «Abramos el expediente, detective». La historia en detalle empieza después.

Ejemplo, video 6 v1: audio real de la Gobernación del Cesar → entrada narrada de contexto («Fin de año en Aguachica…») → audio real del general Triana → «Soy Draco Fénix, y esto no es un top. Es un solo expediente…». Error que no se repite: en la primera versión del gancho del video 6, el narrador contó la escena y el ataque antes de «Soy Draco Fénix».

Excepción del video 6 v2 (pedido del creador del 1 de diciembre de 2026, 8:01 p. m.): en un caso conocido, la entrada sí muestra y narra lo que pasó, para recordárselo a la gente y presentar bien el video. Se arma con parte del material real más fuerte (cámaras de seguridad y audio real del fiscal), sin mostrarlo todo al inicio, y corta antes del ataque: nada del momento de los disparos. El resto de ese material entra en el expediente donde la voz cuenta los hechos.

## Calendario de publicación

Meta del creador (26 de noviembre de 2026): dos videos largos por semana, jueves y domingo a las 6:00 p. m. (Bogotá), desde el domingo 29 de noviembre de 2026. Única excepción: Pozzetto sale el viernes 4 de diciembre de 2026, el día de los 40 años de la masacre, en lugar del jueves 3.

- Temporada de vacaciones (decisión del creador del 28 de noviembre de 2026: en esta época la gente tiene más tiempo): los dos videos semanales siguen sin pausa hasta el 20 de enero de 2027, incluidos el jueves 24 (Nochebuena) y el jueves 31 de diciembre (Nochevieja). Son 12 videos, del 4 (jueves 10 de diciembre) al 15 (domingo 17 de enero).
- Siempre hay dos videos en curso: uno en investigación y verificación, y otro en guion, voz y montaje. Cada video empieza su investigación al menos 10 días antes de su fecha.
- Cada video largo da de 2 a 4 cortes verticales 9:16 para Shorts y Reels, que terminan invitando al video completo.

## Carpetas del PC

- No se borran carpetas ni archivos de producción (planos, voz, evidencias, material de apoyo, sonido y versiones anteriores): de ahí salen los cortes 9:16 para Shorts y Reels. Lo que ya no se usa pasa a 99_Archivo_de_trabajo; solo se borran las partes temporales de las copias al PC.
- Los cortes verticales de cada video van en su carpeta 10_Shorts_y_Reels.
- Carpetas YOUTUBE/TERMINADOS y YOUTUBE/VERTICALES (creadas por el creador el 2 de diciembre de 2026, 4:59 a. m.): solo los archivos listos para subir, para encontrarlos rápido. TERMINADOS: el video largo final (después de la revisión de `verificar.py`); VERTICALES: los cortes 9:16 finales. Cada versión nueva reemplaza allí a la anterior, que queda en 99_Archivo_de_trabajo del video.
- Limpieza del 2 de diciembre de 2026 (confirmada por el creador): se vaciaron las carpetas `_to_delete` (11,3 GB de paquetes y partes ya verificados). Las carpetas quedan para las próximas copias.
- Copias al PC: los videos e imágenes viajan dentro de paquetes .tar.gz (enviados sueltos, los MP4 llegan alterados; el 3 de diciembre de 2026 también un JPG) y se verifican con md5 al desempacar. Los paquetes y partes temporales quedan en `_to_delete` de la carpeta del video hasta que el creador los borre.
- Calidad del video largo (revisión pedida por el creador el 3 de diciembre de 2026: «¿está exportado en full calidad?»): el archivo que se sube va en 4K (3840 × 2160, 30 fps), como los videos 5 y 6, para que YouTube le dé su mejor codificación también en 1080p y en el celular. El montaje del video 7 se armó a 1080p (H.264 CRF 19 «veryfast», 5,6 Mb/s, por debajo de los 8 Mb/s que YouTube recomienda para 1080p) y su máster en 4K salió del corte final escalado con Lanczos (H.264 CRF 16 «veryfast», con tope de 24 Mb/s: 17 Mb/s de promedio y 1,9 GB; «medium» no cabía en el disco de la nube ni en el tiempo). El máster va en 07_Exportados y en TERMINADOS, y el de 1080p de TERMINADOS pasó a 99_Archivo_de_trabajo/terminados_1080p. Desde el video 8, los planos se renderizan directamente en 4K, como en `montaje_v6b`, para que los documentos queden más nítidos.
- Cada video lleva su proyecto de Filmora en 06_Edicion_Filmora (planos en orden en Video 1; voz, música y efectos en tres pistas de audio), además del MP4 exportado en 07_Exportados.
- En el proyecto de Filmora las tres pistas de audio van a 0 dB: la plantilla traía un efecto de volumen de −20,9 dB y la exportación del video 5 salió a −35 LUFS. Ninguna exportación se sube sin revisarla: sonido a −14 LUFS y la imagen comparada con el corte aprobado (`verificar.py` en el PC). Filmora solo entrega el archivo al terminar de exportar; en 4K, el video 5 tardó cerca de tres horas.

## Voz (ElevenLabs)

- Modelo Eleven v4 y voz «David - Deep, Attractive, Mysterious», con los mismos ajustes del piloto.
- El guion de voz va sin códigos: cada sección se copia completa y sale en un solo audio. Las etiquetas de emoción van en inglés y entre corchetes.
- La base es [serious] y [thoughtful]. [hushed] se usa muy pocas veces, solo en un momento puntual, y [whispers] no se usa.
- Cuenta: desde el 30 de noviembre de 2026 Claude está conectado a una cuenta nueva de ElevenLabs con plan Creator (121.089 créditos al mes; se renueva el día 30). Los lienzos de los videos 3 y 4 y del gancho y el expediente 1 del video 5 quedaron en la cuenta anterior, que Claude ya no ve.
- Cada carácter cuesta un crédito, etiquetas incluidas. Se graba una toma por sección; los parches, con dos tomas.
- Cada audio se revisa palabra por palabra contra el guion con dos transcriptores. Lo que suena mal se corrige con un parche empalmado en las pausas, y el original queda en 99_Archivo_de_trabajo/voz_partes.

## Efectos de sonido

- Nada de swoosh ni whoosh: suenan burlescos y le quitan seriedad al video (decisión del creador del 26 de noviembre de 2026). Las entradas y las transiciones suenan a papel: pasar hoja, papel que se desliza o acetato. La cortinilla v3 ya va así.

## Miniaturas (dirección del creador del 30 de noviembre de 2026, pendiente de desarrollar)

El creador quiere miniaturas más artísticas y menos «plantilla», con la referencia de DrossRotzank: letras raras, una fuente distinta por video, filtros extraños (VHS, ruido, cámara de seguridad, negativo, glitch) y composición creativa. Es una referencia de estilo, no para copiar sus miniaturas. Se mantiene lo del canal: fotos reales del caso con su crédito, nada de caras inventadas por IA, nada gráfico y el texto corto. Las fotos reales de baja resolución (FBI 556 px, Defensa 481 px) encajan con ese tratamiento, porque el filtro disimula la falta de nitidez. Pruebas propuestas el 1 de diciembre de 2026 sobre el video 3 (03_Chapo_Isidro/08_Miniatura/pruebas_estilo_nuevo): cámara de seguridad con cuatro cámaras (vidIQ 81; con mucho espacio vacío había sacado 20), negativo y glitch (80) y fotocopia (55). Video 6 (1 de diciembre de 2026): el creador escogió para la prueba A/B la cámara de seguridad («¿A QUIÉN BUSCABAN?», vidIQ 84) y la cinta VHS sobre un lugar real, con la línea del documento oficial encerrada en rojo («PERSONAS EQUIVOCADAS», 85). El glitch sobre la foto de la familia con las caras difuminadas sacó 45 y quedó por fuera: las caras ocultas le restan. Video 6 v2 (pedido del creador del 1 de diciembre de 2026, 7:56 p. m.): tercera miniatura «¿POR QUÉ ELLOS?» con la foto de la familia sin difuminar, en blanco y negro, y la cámara de seguridad de los sicarios en un círculo a color con borde rojo; va primera en la prueba A/B, con los títulos «¿Los confundieron? La familia de pastores de Aguachica», «Pastor Lora y su familia en Aguachica: ¿los confundieron?» y «¿Los confundieron? Lo que reveló la Fiscalía del caso del pastor Lora». Los títulos nombran al pastor para que la gente recuerde el caso (en YouTube Colombia el buscador completa «pastor marlon lora» y «pastor lora aguachica»). Falta definir el estilo de los siguientes videos; el resultado de la prueba del video 6 sirve de referencia.

## Shorts y Reels en 9:16 verdadero (dirección del creador del 30 de noviembre de 2026, desde el video 6)

Hasta el video 5, los cortes verticales salieron del plano horizontal reducido a 1080 × 608 y centrado sobre una copia ampliada y difuminada del mismo plano (`montaje_v5/shorts.py`). El creador pide mejorar el estilo: 9:16 verdadero, sin fondo difuminado.

- Cada plano llena el cuadro de 1080 × 1920: el material horizontal se reencuadra sobre lo que nombra la voz (la persona, el documento, el lugar) y, cuando exista, se usa material vertical.
- Los documentos y las páginas de prensa van en vertical, con un paneo lento sobre la parte que dice la voz.
- Los gráficos, rótulos y fichas se diseñan para 9:16; no se reducen desde el video largo.
- El material real de baja resolución, que no aguanta el recorte, va enmarcado sobre un fondo diseñado del canal (nunca difuminado), a no más de 2,5 veces su tamaño.
- Los Shorts ya programados de los videos 1 a 5 no se modifican.
- Estilo aprobado por el creador el 1 de diciembre de 2026 (5:28 p. m.) con la prueba S01 del video 6 (`verticales_v6/vertical.py`): gancho de dos líneas arriba durante todo el corte, rótulo de fuente arriba a la izquierda, subtítulos grandes abajo (el audio real va en dorado y entre comillas), documentos sobre la mesa con la lámpara en la frase y la página apagada hacia el gancho y los subtítulos, fichas que no tapan el titular del documento, cambio de plano con destello de acetato y cierre con la miniatura y «Video completo en YouTube».
- Material real con subtítulos quemados (Defensa): la ventana 9:16 los deja por fuera. Si en la fuente hay una persona ajena al caso sin difuminar (policías, personal, transeúntes; hasta el video 6 v1 también capturados, familiares y testigos), la ventana la deja por fuera; si quien habla está en off, la imagen puede correrse unos segundos para evitar planos de pixelado de pantalla completa.
- Desde el video 6 (pedido del creador del 1 de diciembre de 2026, 7:47 p. m., y corrección del 2 de diciembre, 4:55 a. m.: «¿por qué los Shorts del video 6 no tienen el estilo que acordamos?»): los Shorts y Reels llevan el estilo completo de las historias de Instagram. Fondo de gradientes de la historia durante todo el corte; arriba, el rótulo dorado «DRACO FÉNIX · …», el gancho en Anton blanco y oro (la letra de las historias) y una línea de contexto; el sello de caucho; el material real del caso dentro de una tarjeta vertical del expediente, con la pestaña «EXPEDIENTE 00X» y la franja de fuente, lugar y fecha abajo; los subtítulos debajo de la tarjeta (el audio real en dorado y entre comillas); y el cierre «Video completo en YouTube · enlace en la biografía», como la historia «Ya en YouTube». Las fichas CONFIRMADO y EN DEBATE caen sobre la esquina de la carpeta y el sello, sin tapar la prueba. Programa: `verticales_v6/historia_v.py` (ventana de la carpeta de 928 × 720; los gráficos verticales entran por su franja de contenido). Prueba S01 del video 6 enviada el 2 de diciembre a las 5:12 a. m. Error que no se repite: el 1 de diciembre se dejó este estilo para el video 7 y el video 6 salió con el de la prueba S01.
- Rediseño aprobado por el creador el 2 de diciembre de 2026, 5:44 a. m., con la prueba S01 del video 6 (pedido de las 5:31 a. m.: «full enganche visual… no satures con texto constante… más herramientas o gags»). **Reemplaza el estilo de las historias y el de la prueba del 1 de diciembre** para Shorts y Reels. Programa: `verticales_v6/viral_v.py` (salen del corte v2, con `vertical_b.py`).
  - Imagen a cuadro completo y siempre en movimiento: acercamiento lento en cada plano, golpe de zoom y destello en cada corte, sacudida cuando cae un sello.
  - Arranca con el material real más fuerte (cámaras de seguridad, audio real). El gancho entra de golpe y se va a los 2,6 s; no hay encabezado fijo, carpeta ni sello permanente. Una cifra del gancho puede subir desde cero («60 DÍAS»).
  - Cámaras de seguridad: monitor a 2,5 veces (tope de la regla) con «REC» y una mira roja que sigue a lo que se mueve (resta del fondo de la toma). Videos de 720 px: en bloque a todo el ancho, sobre el fondo del canal.
  - Audio real: onda de sonido y su crédito («AUDIO REAL · …»).
  - Foto de las víctimas: la cámara pasa de cara en cara y pone el nombre cuando la voz lo dice. Documentos: de cerca, leyendo la frase resaltada.
  - Gráficos del tablero: con una foto real del caso encima (opción `encima`), para que no quede una tarjeta sola en pantalla.
  - Texto: subtítulos de dos o tres palabras con la palabra clave en dorado, y ninguno mientras un gráfico ya trae la frase; arriba, solo la marca y la fuente, pequeñas. Barra de progreso dorada arriba. Cierre de 2 s con la miniatura.
  - Nada del momento del ataque; los rótulos de fuente y «IMAGEN DE ARCHIVO» se mantienen.
- Material real de 720 px de alto (videos de la Policía en X): va como toma impresa sobre la mesa, porque a 9:16 pasaría de 2,5 veces su tamaño.

## Doblaje automático de YouTube

Decisión del creador del 29 de noviembre de 2026: doblaje automático activado en todos los videos (Configuración → Canal → Configuración avanzada → «Permitir el doblaje automático»), sin revisión manual antes de publicar. YouTube genera la pista en inglés (y las demás que ofrezca para el español) y la muestra según el idioma del espectador. La pista propia en inglés con ElevenLabs y la miniatura por idioma quedan como opción, solo si el creador las pide.

## Instagram (@dracofenix_)

Perfil de creador («Creador(a) digital») configurado el 25 de noviembre de 2026: nombre «Draco Fénix», la misma foto del canal de YouTube y la presentación «Crimen real contado desde la investigación. Videos completos en YouTube ↓». El enlace a YouTube solo se agrega desde la app del celular.

Conectado a la cuenta de vidIQ que usa Claude el 28 de noviembre de 2026 (cuenta de Instagram 29274461912211840): puede publicar reels y leer estadísticas. En esa misma cuenta de vidIQ están el canal de YouTube y TikTok; el 28 de noviembre había otra cuenta de vidIQ abierta en el navegador, y lo que se conecte allí Claude no lo ve.

- Reels propios, con el mismo criterio de tono: casos en 60 segundos (otros casos, con el error que los delató), datos macabros (un detalle verificado, con su fuente en pantalla), expedientes abiertos (casos sin resolver y desaparecidos) y tragedias o catástrofes con su investigación.
- Ganchos: cada video de YouTube tiene uno o más reels que terminan invitando al video completo.
- Texto de cada reel: el gancho, «Video completo en YouTube: «<título>» · Draco Fénix (enlace en la biografía).», los hashtags y, al final, «Narración con ElevenLabs.», que dice a la vez que la voz es de IA y con qué herramienta se hizo (decisión del creador del 28 de noviembre de 2026). Los reels salen el mismo día y a la misma hora que su Short de YouTube.
- Carruseles (decisión del creador del 28 de noviembre de 2026): cada video largo tiene además un carrusel de Instagram de 6 o 7 imágenes de 1080 × 1350 que termina invitando al video completo en YouTube; la última lámina lleva la miniatura del video, la primera de la prueba A/B (decisión del creador del 28 de noviembre de 2026). Se diseñan en el lienzo «Carruseles de Instagram · Draco Fénix» y van en 10_Shorts_y_Reels/carrusel_instagram con su texto sugerido. Mismo criterio de los videos: material de archivo con su rótulo, recreaciones con «RECREACIÓN» y casos con víctimas menores de edad sin detalles. Desde el video 6 (pedido del creador del 30 de noviembre de 2026): fondo con gradientes y efectos que corre por todas las láminas, sellos de caucho e índice rojo en las pestañas de las carpetas; los sellos nunca tapan una prueba. Desde el video 7, las fichas de verificación del video caen sobre la esquina de la carpeta, sin tapar la prueba (`carruseles/gen_v7.py`). Chrome sin ventana a veces deja sin pintar un bloque de la lámina (sale blanco, como en las láminas 3 y 4 del video 6): `gen_v7.py` revisa el riel, el encabezado y los bordes y vuelve a fotografiar la lámina si encuentra uno.
- Los carruseles se programan en Meta Business Suite («Create post», solo con la cuenta de Instagram marcada); los de los videos 4 y 5 salen el día del estreno a las 6:30 p. m. Desde el computador no se puede agregar canción al carrusel: si el creador la quiere, se agrega desde la app del celular. Si el editor se queda en «We're having trouble completing your request», se revisa la lista de programados antes de repetir: con ese aviso, el carrusel del video 5 sí quedó programado.
- Historias (desde el 30 de noviembre de 2026): se publican en Business Suite («Create story», solo con @dracofenix_ marcado), en 1080 × 1920 y con las zonas de la interfaz libres (arriba hasta 230 px, abajo desde 1700 px). Business Suite no deja poner el sticker de enlace en historias de Instagram: el llamado remite a la biografía, que enlaza a youtube.com/@Draco-fenix. Se guardan en 10_Shorts_y_Reels/historias_instagram del video. La primera, del video 2, salió el 30 de noviembre a las 10:30 p. m.
- Ningún reel, carrusel ni historia se publica sin que el creador lo apruebe.

## TikTok (@dracofenix_)

Cuenta personal del creador reutilizada el 28 de noviembre de 2026 (antes @morphy_rockband): usuario @dracofenix_ (TikTok no deja cambiarlo otra vez antes del 28 de diciembre de 2026), nombre «Draco Fénix» (próximo cambio posible desde el 5 de diciembre), la misma foto del canal y la presentación «Crimen real contado desde la investigación. Videos completos en YouTube.», sin flecha porque la edición web no ofrece campo de enlace.

- Enlace a YouTube (30 de noviembre de 2026, con 6 seguidores): el campo «Sitio web» clicable de TikTok pide 1.000 seguidores en una cuenta personal; una cuenta de empresa lo tiene de una vez, pero pierde la biblioteca completa de música. Mientras tanto, el canal se conecta como red social desde la app del celular (Editar perfil → Enlaces → Agregar → YouTube), con el inicio de sesión de Google que hace el creador; deja un ícono de YouTube en el perfil. Una dirección escrita en la presentación no es clicable.
- Las 16 publicaciones anteriores (covers musicales) quedaron en «Solo yo»: no se borran ni se vuelven a abrir.
- Sigue como cuenta personal, no de empresa.
- Conectada a vidIQ el 28 de noviembre de 2026: los Shorts se programan desde ahí, a la misma hora que en YouTube e Instagram. El nombre «Draco Fénix», la foto y la presentación quedaron en revisión de TikTok ese día y ya se ven en público desde la noche del 28 (verificado a las 8:00 p. m.; la foto coincide con la del canal de YouTube).
- Cómo se programan (video 6, 2 de diciembre de 2026): el creador carga los cortes con el cargador de vidIQ que se abre en el chat (vidiq_file_upload), escogiendo los archivos de YOUTUBE/VERTICALES desde la app de escritorio del PC; desde la nube de Claude no se llega al almacenamiento de vidIQ. Los archivos se verifican con md5 contra los originales, se arma un borrador por corte y se programa con su aprobación. Lo que el creador eligió para TikTok: público, con comentarios, confirmación de música aceptada y etiqueta de contenido con IA. vidIQ guarda la publicación y la envía a su hora; antes de esa hora no aparece en TikTok Studio. Publicar en TikTok, YouTube, Instagram o Facebook por vidIQ no gasta créditos (solo X los cobra).
- Cómo se programan en TikTok Studio (videos 5 y 6, 2 de diciembre de 2026): el creador abre una pestaña de carga por corte en el Chrome de este PC y escoge cada archivo; desde aquí se llenan el texto aprobado, «Programación» con fecha y hora (GMT-5), «Todo el mundo», comentarios y «Contenido generado por IA», y se pulsa «Programar». Ese día TikTok Studio dejó programar con 20 días de anticipación. Antes de llenar una pestaña se comprueba qué archivo quedó cargado: en dos pestañas los archivos llegaron cruzados, y manda el archivo, no el rótulo de la pestaña. Si la «Comprobación de contenido rápida» sigue en curso o dice «Algo salió mal», se pulsa «Reintentar» y se espera: el aviso «¿Seguir con la publicación?» solo ofrece «Publicar ahora».
- Lección del 2 de diciembre de 2026: un corte se programa en TikTok Studio o en vidIQ, nunca en los dos. Los Shorts del video 2 salieron dos veces ese día (12:00 y 12:01), y seis cortes de los videos 1 y 3 quedaron programados en ambos para el 5 al 12 de diciembre; esa noche se cancelaron en vidIQ (quedaron como borradores, sin fecha) y salen solo por TikTok Studio. Los dos del video 2 siguen públicos: lo que ya está publicado en una red no se toca (decisión del creador del 2 de diciembre de 2026, 7:13 p. m.). Como lo programado en vidIQ no aparece en TikTok Studio antes de su hora, se revisan las dos listas antes de programar.
- El Chrome del PC tiene TikTok abierto con la cuenta @synaris.shop (Synaris Corp, otro negocio del creador): ahí no se sube nada de Draco Fénix, y esa sesión no se cierra sin que el creador lo pida.
- Mismo criterio de tono y de texto que los reels de Instagram; nada se publica sin que el creador lo apruebe.

## Facebook (página Draco Fénix)

Página «Draco Fénix» creada el 28 de noviembre de 2026 (facebook.com/dracofenix.oficial; «dracofenix» estaba ocupado), categoría Creador(a) digital, con la foto, la portada y la presentación del canal y el enlace a YouTube. Conectada a Instagram @dracofenix_ el mismo día. vidIQ no puede conectarla porque la página quedó en el portafolio comercial de Meta que usa Business Suite: sus reels se programan en Meta Business Suite.

- La administra el perfil personal del creador, con seudónimo y cerrado: publicaciones futuras y lista de amigos en «Solo yo», sin sugerencias por correo ni por teléfono y sin enlace desde buscadores. El nombre real del creador no aparece en público y ese perfil no se usa para publicar.
- Mismo criterio de tono y de texto que los reels de Instagram; nada se publica sin que el creador lo apruebe.
- Cómo se programan (video 5, 30 de noviembre de 2026): en «Create reel» de Business Suite, con Facebook e Instagram a la vez. El texto y la hora se llenan desde aquí y el creador escoge cada archivo con «Add Video». La zona horaria America/Atikokan es la misma hora de Bogotá. Si hay varias pestañas abiertas, cada una lleva un aviso visible con su archivo, porque Facebook reinicia el título de la pestaña. En el paso «Share» se elige «Schedule»: el botón azul publica de inmediato si queda «Share now».
- Lección del 2 de diciembre de 2026 (reel S01 del video 6): el truco que captura el campo de archivos para subir imágenes con la extensión (carrusel e historias) se deshace al terminar, o se abre una pestaña nueva para los reels; con el truco activo, «Add Video» no abre el selector de archivos. En un composer recién abierto, se comprueba que el cursor quedó en el campo de texto antes de escribir: si no, cada «?» abre los atajos de teclado de Facebook.
- YouTube: el plan gratuito de vidIQ sube tres videos al día. Si se acaba el cupo, el Short se sube directo en YouTube Studio: el creador escoge el archivo y lo demás se llena desde aquí.
- Cargas a YouTube desde el PC (lección del 2 de diciembre de 2026): el PC no se suspende mientras sube (Configuración → Sistema → Inicio/apagado → suspensión «Nunca»). La primera carga de la v2 del video 6 (Bz5F2KrjZN8) quedó detenida en 58 % cuando el PC se suspendió: quedó en privado, sin borrar, y se subió de nuevo (sDQfMkzKKig). Hay dos Chrome con la extensión: el selector de archivos de YouTube Studio solo sirve en el Chrome de este PC (el que la lista marca «onThisComputer»).
