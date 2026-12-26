# INSTRUCCIONES MEGA — Construir MoirIAS 100 % funcional

Documento para cualquier IA o humano que tome este repo. Objetivo: programa
real, verificable, sin humo. Lee primero todo `docs/`.

## 1. Producto
- APK Android + versión web. Usuario pega noticia/enlace/foto/pregunta.
- Respuesta: hechos vs ruido con fuentes cruzadas; historia y patrones;
  escenarios con probabilidades calibradas; señales tempranas con fechas
  de revisión; qué haría cambiar la predicción; registro automático.
- Vigilancia: avisar cuando una probabilidad cambie por señales nuevas.
- Historial público dentro de la app: predicciones, scores, calibración.

## 2. Arquitectura
- Cara: Godot 4 (identidad propia, assets Blender) exportando APK; web
  equivalente. Plugin nativo Kotlin/JNI (red, notificaciones, almacén).
- IA local: Qwen3 1.7B cuantizado vía llama.cpp (clasificar señales,
  resumir, offline) + modelo ligero de respaldo. El modelo se descarga
  tras instalar, no infla el APK.
- Puente a Muse: razonamiento pesado, búsqueda profunda, escenarios.
  Aprobación del usuario en lo sensible; nada se publica sin su procede.
- Fuentes abiertas: noticias, GDELT, ACLED, mercados, series económicas,
  redes públicas. Caché, deduplicación, marca de fuente y fecha en todo.
  Vigilar muerte silenciosa de fuentes (lección GDELT jun-2025).

## 3. Las tres Moiras como módulos puntuados
- Cloto (señales): hechos atómicos con fuente, sin opinar; rumor = rumor.
- Láquesis (medición): tasa base primero, descomposición en preguntas
  resolubles, medidores independientes, abogado del diablo obligatorio,
  agregación ponderada por Brier histórico; extremizar solo con
  independencia real (lección doble conteo).
- Átropos (corte): registro inmutable con cadena de hashes, resolución con
  fuente pactada, Brier/log score, curva de calibración, corrección de
  sobreconfianza. Baseline tonto siempre presente (persistencia/tasa base)
  para no disfrazar inercia de acierto.

## 4. Skills a construir
Recolector OSINT · verificador de fuentes · historiador de patrones ·
economista · geopolítico · sociólogo de calle · abogado del diablo ·
calibrador · redactor de informes · vigilante de señales. Cada skill:
entrada/salida estructurada, pruebas, métricas propias.

## 5. Credibilidad
- Meta: calibración >80 % medida sobre cientos de predicciones.
- Validación: 100+ preguntas cortas (1-8 semanas) al arrancar; año 1
  Brier ≤0,18 en ≤3 meses; bins 80-90 % ocurriendo 70-90 % con n≥30.
- Eventos raros 6-12 meses: probabilidades bajas + gatillos, jamás
  «acierto 80 %» prometido. Separar habilidad real exige ~350 resueltas.

## 6. Errores de otros que no repetir (ver docs/REPOS-Y-PROGRAMAS.md)
Fuga temporal de etiquetas · persistencia disfrazada · LLM que categoriza
en vez de pronosticar · doble conteo de evidencia · fuentes que mueren en
silencio · licencias trampa (AGPL/CC-NC si se monetiza) · coste por
pregunta descontrolado · sesgo de deseo · brecha aviso-respuesta ·
abandono post-torneo. Copiar: método IARPA ACE, diseño anti-contaminación
ForecastBench, ontología CAMEO, corrector de argumentación REASON.

## 7. Fases y criterios de aceptación
1. Prototipo APK+web: tema → informe + registro. Probado en Redmi del
   usuario con capturas.
2. Vigilancia de señales y avisos.
3. Puntuación/calibración con historial visible.
4. IA local dentro, offline, entrenamiento con correcciones del usuario.
5. Publicación solo con procede de Emmanuel.
Cada fase: qué funciona, qué no, evidencia. Sin evidencia no está hecho.

## 8. Prohibiciones
Amarillismo, certezas falsas, datos personales innecesarios de terceros,
prometer tokens/recompensas, ejecutar código de terceros sin auditar,
declarar listo sin probar en el teléfono.

## 9. Para el modelo constructor (Claude Opus / frontera de código)
Estas instrucciones están escritas para que un modelo de programación de
máxima capacidad construya MoirIAS completo y funcional, explotando los
límites conocidos del área de predicción. No es un programa sobre Cuba:
Cuba 2027 es solo la primera ficha. MoirIAS predice cualquier cosa que el
usuario le ponga —política, economía, deporte, negocios locales, clima
social, tecnología— buscando por todos los lugares de internet: noticias,
redes sociales, comentarios, mercados, datos oficiales, historia y
patrones comparables.

Exigencias al constructor:
- Trabaja por fases verificables; cada fase compila, corre y se prueba en
  el teléfono del usuario antes de seguir. Nada de maquetas disfrazadas.
- Explota lo mejor conocido: método IARPA ACE, anti-contaminación
  ForecastBench, calibración Brier, agregación de medidores independientes,
  abogado del diablo, registro inmutable, vigilancia de señales.
- Donde la literatura se detiene, experimenta con honestidad: hipótesis,
  medición, resultado. Si una técnica no supera al baseline tonto, se
  descarta y se documenta.
- Código limpio, modular por Moiras y skills, con pruebas automáticas.
- Documenta cada decisión, cada límite y cada fallo en el repo.
- El éxito no es que parezca oráculo: es que su calibración medida supere
  a la multitud y a los modelos sueltos, pregunta tras pregunta.
