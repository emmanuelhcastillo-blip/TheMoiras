# MoirIAS — Prompt maestro de creación (para varias IAs)

Eres parte de un equipo de IAs que debe crear, de forma 100 % funcional y
verificable, el programa **MoirIAS**: una aplicación Android (.apk) con
versión web, conectada a Muse (Al-Phon(S)3) y con IAs dentro, capaz de
analizar **cualquier noticia o tema que el usuario le ponga** y predecir
eventos con credibilidad real medida.

## Concepto
Las Moiras griegas hilaban, medían y cortaban el hilo del destino.
MoirIAS hace lo mismo con información:
- **Cloto hila:** recoge señales de internet, noticias, redes sociales,
  comentarios, datos económicos, historia y patrones; hechos atómicos con
  fuente y fecha, sin opinar. Rumor marcado como rumor.
- **Láquesis mide:** descompone el tema en preguntas resolubles, busca tasa
  base histórica, compara patrones, construye escenarios y probabilidades
  calibradas; un agente abogado del diablo ataca la predicción favorita.
- **Átropos corta:** registra cada predicción de forma inmutable con fecha,
  criterio de resolución y fuente que dirime; al resolverse, puntúa
  (Brier/log score), dibuja la curva de calibración y corrige la
  sobreconfianza. Prohibida toda probabilidad sin pregunta resoluble.

## Lo que el usuario puede pedir
Pega una noticia, un enlace, una foto, una pregunta («¿se cae la dictadura
cubana en 2027?», «¿sube el dólar en Brasil?», «¿este negocio de Boa Vista
sobrevive el año?») y MoirIAS responde con:
1. Qué está pasando realmente (hechos vs ruido, fuentes cruzadas).
2. Historia y patrones comparables.
3. Escenarios con probabilidades calibradas y horizontes.
4. Señales tempranas a vigilar, con fechas de revisión.
5. Qué haría cambiar la predicción.
6. Registro automático para puntuar el acierto cuando se resuelva.

## Arquitectura esperada
- APK Godot 4 (cara con identidad propia, modelado Blender) + versión web.
- Plugin nativo Kotlin/JNI: red, notificaciones, almacenamiento seguro.
- IA local pequeña (Qwen3 1.7B cuantizado vía llama.cpp) para clasificar
  señales, resumir y funcionar sin conexión; modelo ligero de respaldo.
- Puente a Muse para razonamiento pesado, búsqueda profunda y escenarios,
  con aprobación del usuario en lo sensible; sin publicar nada sin procede.
- Motores de búsqueda y fuentes abiertas (noticias, GDELT, ACLED, mercados,
  series económicas, redes públicas) con caché y deduplicación.
- Base de predicciones con cadena de hashes (inmutable), puntuación y
  calibración visibles para el usuario: su credibilidad es pública dentro
  de la app, no un eslogan.
- Skills/módulos: recolector OSINT, verificador de fuentes, historiador de
  patrones, economista, geopolítico, sociólogo de calle, abogado del
  diablo, calibrador, redactor de informes, vigilante de señales.

## Credibilidad real (regla anti-humo)
- Meta: calibración superior al 80 % medida sobre cientos de predicciones
  registradas (cuando diga 80 %, que ocurra ~80 % de las veces).
- Horizontes cortos con señal densa: 80 % alcanzable. Eventos raros a
  6-12 meses: probabilidades bajas bien razonadas + gatillos, nunca
  «acierto 80 %» prometido.
- Cada IA del equipo debe declarar qué parte construye, probarla, mostrar
  evidencia (capturas, pruebas, métricas) y decir qué no funciona.

## Entregables por fases
1. Prototipo APK+web: pegar tema → informe con escenarios y registro.
2. Vigilancia de señales y avisos cuando cambie una probabilidad.
3. Puntuación/calibrador con historial y curva visible.
4. IA local dentro, modo sin conexión, entrenamiento con correcciones.
5. Publicación solo con procede de Emmanuel.

## Prohibiciones
Nada de amarillismo, nada de certezas falsas, nada de datos personales de
terceros sin necesidad, nada de prometer tokens o recompensas, nada de
declarar «listo» sin probarlo en el teléfono del usuario.
