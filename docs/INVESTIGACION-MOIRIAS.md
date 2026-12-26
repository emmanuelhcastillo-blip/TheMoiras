# MoirIAS — investigación y diseño concreto

Fecha: 2026-12-25. Proyecto: APK Android conectado a Muse, con IAs dentro,
concepto griego de las Moiras (Cloto hila, Láquesis mide, Átropos corta),
capaces de predecir eventos con credibilidad real alta. Base técnica:
`~/workspace/editor-apk-castle/INVESTIGACION.md` y `PLAN.md` (Godot 4,
plugin Kotlin v2 + JNI, llama.cpp + Qwen3 pequeño local, puente a Muse
por mensajería/tareas sin API directa).

## Veredicto honesto en una frase

MoirIAS es construible como **sistema de forecasting científico serio**
—probabilidades calibradas, registro inmutable, puntuación pública
interna— y puede acercarse al nivel de superforecasters en horizontes
cortos y preguntas bien formuladas; **no** puede prometer «+80% de
acierto» en eventos políticos raros a un año (p. ej. caída de un régimen
en 2027), porque nadie en la literatura lo logra: quien lo prometa vende
humo. Lo que sí puede prometer y medir es calibración: cuando diga 80%,
que ocurra ~80% de las veces, en cientos de predicciones registradas.

---

## 1. Qué significa «80%» y dónde es realista

Hay tres cosas distintas que la gente confunde:

1. **Acierto binario (accuracy)**: % de veces que el «sí/no» acierta.
   Trivial de inflar: predecir siempre «no cae el régimen» acierta ~95%
   de los años en casi cualquier país y no dice nada.
2. **Calibración**: de todo lo que marcas 70%, ocurre ~70%; de lo que
   marcas 90%, ocurre ~90%. Es la credibilidad real.
3. **Resolución/discriminación**: atreverse a alejarse de la tasa base
   y acertar al hacerlo. Sin esto, calibración perfecta = decir siempre
   50% (inútil). El **Brier score** (error cuadrático medio de la
   probabilidad; 0 perfecto, 0.25 = siempre 50%) combina ambas y es el
   estándar: superforecasters ~0.12-0.15 en torneos geopolíticos,
   comunidad Metaculus ~0.15-0.18, LLM frontera solos ~0.17-0.20 en
   estudios comparables; híbrido humano+LLM mejor que ambos por separado.
   Fuentes: Halawi et al. resumido en
   https://datafield.dev/learning-prediction-markets/part-07/chapter-41/case-study-01.html
   y https://www.replenum.com/learn/forecasters-and-forecasting-accuracy

Estado del arte 2026 (verificado en búsqueda 25-dic-2026):
- **ForecastBench** (Forecasting Research Institute): en julio 2026
  varios sistemas de IA quedaron estadísticamente indistinguibles de los
  superforecasters en el leaderboard de torneo; modelos «de caja», sin
  herramientas ni multitud, quedaron por debajo de la mediana del
  público. La lección: el sistema (búsqueda + agregación + actualización)
  gana, no el chatbot solo.
  Fuentes: https://rillor.com/insights/llm-forecasting-accuracy-benchmarks/report
  y https://predictiontool.ai/blog/ai-forecasting-accuracy-2026
- **Metaculus FutureEval**: la ventaja de los 10 Pro Forecasters sobre el
  equipo de bots cayó de 20 puntos/pregunta (2025) a 1.25 (primavera
  2026) y 0.26 (verano 2026), no significativa: empate técnico.
  Fuente: https://horusanalytics.ai/articles/can-ai-forecast-real-world-events
- **Mercados de predicción** siguen igualando o ganando a los modelos en
  la mayoría de comparaciones; son una señal a ingerir, no un rival.
- Separar a un buen forecaster de uno mediocre exige **cientos** de
  preguntas resueltas (~350 para detectar una ventaja Brier de 0.02 con
  potencia 80%). Cualquier «tasa de acierto» con 20 predicciones es ruido.
  Fuente: https://rillor.com/insights/llm-forecasting-accuracy-benchmarks/report

### Horizontes realistas

| Horizonte / tipo | Qué es alcanzable | «80%» honesto |
|---|---|---|
| Días-semanas, eventos con señal densa (protestas anunciadas, apagones, precios, clima político) | Calibración buena, Brier 0.10-0.18 | Sí: lo marcado 80% ocurre ~75-85% |
| 1-3 meses, política/economía con datos | Nivel comunidad Metaculus / cerca de superforecasters con sistema híbrido | Parcial: bins 70-90% razonablemente calibrados |
| 6-12 meses, eventos raros (caída de régimen, guerra, golpe) | Probabilidades bajas bien razonadas (5-35%), escenarios, indicadores gatillo | No como acierto: nadie calibra 80% ahí; la credibilidad es decir 15% y que sea 15% |
| >1 año / «qué pasará en Cuba en 2027» en bloque | Escenarios con probabilidades por rama + señales a vigilar | No. Se descompone en preguntas resolubles |

**Regla MoirIAS:** prohibido publicar una probabilidad sin pregunta
resoluble, fecha, criterio de resolución y fuente que lo dirima. Sin eso
no es predicción, es opinión con disfraz.

## 2. Método científico que hay que copiar (no reinventar)

Del Good Judgment Project / Tetlock y la práctica Metaculus:

1. **Vista exterior primero (outside view)**: tasa base de la clase de
   referencia antes de mirar el caso. Ej.: regímenes de partido único
   duran en promedio ~30 años (Geddes); la probabilidad anual base de
   caída es baja aunque el malestar sea altísimo. Luego ajustar con la
   vista interior (señales del caso).
2. **Descomposición**: partir la pregunta grande en sub-preguntas
   resolubles («¿habrá protesta >10.000 personas antes de marzo?»,
   «¿defección pública de un alto mando en 2027?», «¿apagón >24h en La
   Habana en el trimestre?»). Cada una con su probabilidad; el árbol
   compone el escenario.
3. **Actualización frecuente y pequeña** (bayesiana de bolsillo): los
   superforecasters actualizan mucho y de a poco; cada señal mueve la
   probabilidad unos puntos, no la voltea.
4. **Agregación con extremización**: promediar forecasters calibrados es
   demasiado tímido; se extremiza el agregado (elevar odds a potencia
   >1) solo cuando las fuentes son independientes de verdad. Si todas
   leen las mismas noticias, no extremizar: es la misma evidencia
   contada varias veces (error naive Bayes).
   Fuente: https://deliberus.com/docs/research/how-independent-reasons-add/literature-pooling-and-dependence.md
5. **Ponderar por historial**: quien mejor Brier trae, más pesa; pesos
   recalculados con cada resolución.
6. **Premortem y abogado del diablo**: un agente obligado a argumentar
   el resultado contrario con la misma evidencia.
7. **Registro y puntuación sin trampas**: timestamp, probabilidad,
   evidencia citada, actualizaciones versionadas; al resolver, Brier +
   log score + curva de calibración por agente y por horizonte. Nada se
   edita a posteriori: se añade versión nueva.

## 3. Las tres Moiras como agentes (diseño)

No tres chatbots con nombres bonitos: tres funciones con salidas
estructuradas y puntuación separada.

### Cloto — la que hila (señales)
- Ingiere y normaliza señales: noticias (RSS/APIs), GDELT (eventos y
  tono cada 15 min, >100 idiomas; alto recall, mucho ruido/duplicados),
  ACLED (protestas/conflictos codificados por humanos, semanal, alta
  precisión), mercados de predicción (Metaculus, Polymarket, Manifold
  como señal), series económicas (FRED, Banco Mundial, precios
  informales cuando haya fuente citable), redes públicas con filtros.
  Fuentes: https://www.mdpi.com/2306-5729/11/7/158 y
  https://iris.unito.it/bitstream/2318/2030830/1/SLIDES_JT_Peace_Science_Conference.pdf
- Extrae hechos atómicos con fuente y fecha; deduplica; clasifica por
  tema/país/actor; detecta anomalías (tono, volumen de protestas,
  precios) contra su propia línea base.
- Salida: **hilo de evidencia** JSON (hecho, fuente, fecha, fiabilidad,
  dirección: sube/baja qué hipótesis). Nunca opina probabilidad.

### Láquesis — la que mide (probabilidad)
- Recibe pregunta resoluble + hilo de Cloto. Busca clase de referencia y
  tasa base; descompone; consulta pronósticos externos (Metaculus/
  mercados) como un forecaster más.
- Varios «medidores» independientes (distintos modelos/prompts/datos:
  uno solo historia, uno solo señales recientes, uno solo mercados, uno
  abogado del diablo) dan probabilidad + razonamiento corto; Láquesis
  agrega con pesos por historial y extremización condicionada a
  independencia.
- Salida: probabilidad calibrada, intervalo, qué señal la movería ±10
  puntos (gatillos), fecha de revisión.

### Átropos — la que corta (resolución y auditoría)
- Vigila fechas de resolución; dirime con la fuente pactada; calcula
  Brier/log score por agente, horizonte y tema; publica curva de
  calibración; detecta sobreconfianza sistemática y aplica corrección
  de calibración (p. ej. Platt/isotónica sobre el historial propio).
- Corta el hilo cuando la pregunta estaba mal formulada: la marca
  inválida con motivo, sin puntuar (y eso también queda registrado,
  para no esconder fallos de formulación).

### Muse como cuarto elemento (puente)
- El razonamiento pesado, la búsqueda web profunda, la escritura de
  escenarios y la revisión de preguntas viven del lado Muse (VM), como
  en el editor APK: el teléfono propone/registra/muestra; Muse piensa.
- Emmanuel es el quinto: formula preguntas que le importan, da procede
  a publicar/compartir, y puede vetar fuentes. Su propio pronóstico,
  si lo da, entra como un forecaster más y se puntúa igual.

## 4. Qué IAs usar, local vs nube

| Capa | Elección | Por qué |
|---|---|---|
| Local APK (Redmi) | Qwen3 1.7B Q4_K_M vía llama.cpp (0.6B ligero), como en el editor | Clasificar señales, resumir, extraer hechos, responder sobre el registro sin conexión; NO pronostica solo: razona poco y sin datos frescos |
| Embeddings local/nube | Modelo pequeño multilingüe (es/en/pt) | Deduplicar noticias, agrupar señales, buscar en el hilo de evidencia |
| Nube vía puente Muse | Muse (razonamiento, búsqueda, escenarios) | Es el «medidor» fuerte y el auditor; sin API directa: mensajería/tareas con aprobación, igual que el editor |
| Modelos externos opcionales | APIs de otros LLM frontera si Emmanuel las paga/aprueba | Diversidad de medidores = mejor agregación; cada uno puntuado por separado. Sin claves en el APK: van del lado servidor/VM |
| Estadística clásica | Regresión logística / gradient boosting sobre indicadores (protestas ACLED, tono GDELT, precios, apagones) | En series con historia, un modelo tonto bien validado (rolling-origin) gana a un LLM opinando; interpretable con SHAP |
| Series temporales | Modelos tipo Prophet/ARIMA/gradient boosting por indicador | Tasas base dinámicas: «protestas/mes», «horas de apagón», «precio informal USD» |

Regla: **ningún LLM da la probabilidad final a pelo**. La probabilidad
sale de agregación de medidores + tasa base + corrección de calibración
aprendida del historial propio. El LLM aporta lectura y descomposición;
la estadística aporta humildad.

## 5. Patrones de señales que sí predicen algo

- **Eventos codificados**: ACLED (protestas, disturbios, represión) y
  GDELT (tono/volumen noticioso) son la base de los sistemas de alerta
  temprana; GDELT = recall macro con ruido, ACLED = precisión semanal.
  Sistemas tipo ARES fusionan ACLED/UCDP + tono GDELT + estrés
  macroeconómico + sanciones/diplomacia en un índice interpretable.
  Fuente: https://assets-eu.researchsquare.com/files/rs-11470444/v1_covered_7d6cc9db-a72a-462c-bad2-adf0f677610c.pdf
- **Redes sociales públicas**: convocatorias con fecha futura +
  palabras de protesta predicen incidentes con días de antelación
  (estudio clásico en América Latina: ~46% de pronósticos acertaron
  fecha exacta y radio 100 km). Útil para protestas anunciadas, inútil
  para «caída del régimen».
  Fuente: https://pmc.ncbi.nlm.nih.gov/articles/PMC4643851/
- **Indicadores de fragilidad de régimen** (literatura): lealtad/
  defección del aparato de seguridad es la variable dispositiva (cuando
  se retira, el régimen cae en días; cuando reprime, sobrevive);
  fractura de élites, fuga de capitales (precede defecciones por
  ~18 meses en un estudio), incapacidad de pagar a la coalición,
  pérdida de patrocinador externo (combustible/divisas), protestas
  simultáneas en varias ciudades con coordinación. El malestar solo,
  sin defección ni fractura, históricamente no basta.
  Fuente: https://www.governancetopology.com/downloads/academic-papers/A08-autocrat-survival.pdf
  (working paper: tratar como hipótesis, no ley)
- **Economía de bolsillo**: precio informal del dólar, alimentos,
  horas de apagón, transporte, medicinas: series semanales que mueven
  la probabilidad de protesta mejor que los discursos.
- **Mercados y multitud**: precio Metaculus/Polymarket como prior
  fuerte; batirlos es raro, ignorarlos es soberbia.
- **Anti-señales**: rumores virales sin fuente, «fuentes anónimas» de
  intervención inminente, encuestas de diáspora (sesgo de deseo),
  predicciones de influencers sin historial puntuado. Cloto las marca
  como ruido, no como evidencia.

## 6. Arquitectura APK MoirIAS (reutilizando la base del editor)

```
┌──────────────── Redmi 15 (APK MoirIAS) ────────────────┐
│ Godot: las tres Moiras (Blender), hilo visual de       │
│   evidencia, preguntas vivas, probabilidades,          │
│   curva de calibración, registro histórico             │
│ Qwen local (llama.cpp JNI): clasifica/resume señales,  │
│   extrae hechos, consulta el registro offline          │
│ SQLite local: preguntas, versiones, evidencia,         │
│   resoluciones, scores (hash encadenado anti-edición)  │
│ Notificaciones: gatillo cruzado, fecha de revisión,    │
│   resolución pendiente                                 │
└──────────────────────┬─────────────────────────────────┘
                       │ puente mensajería/tareas (aprobación)
┌──────────────────────▼─────────────────────────────────┐
│ Muse (VM): Cloto pesada (búsqueda/OSINT), Láquesis     │
│   (descomposición, medidores, agregación), Átropos     │
│   (auditoría), escenarios escritos, entrenamiento      │
│   de calibración, modelos estadísticos sobre series    │
└────────────────────────────────────────────────────────┘
```

- Mismo esqueleto que el editor: Godot cara, plugin Kotlin v2 manos,
  JNI cerebro local, modelo descargado tras instalar, nada de claves
  dentro del APK.
- **Registro inmutable**: cada predicción/actualización con timestamp,
  hash del contenido y hash de la anterior (cadena tipo blockchain
  casera); exportable. Es la prueba de credibilidad: sin registro, no
  hay MoirIAS, hay horóscopo.
- **Pantalla principal honesta**: no «el futuro», sino: preguntas vivas
  con probabilidad y fecha, qué cambió hoy y por qué, historial con
  Brier y calibración por horizonte, y los gatillos que moverían cada
  probabilidad.
- Privacidad: señales públicas y preguntas de Emmanuel; nada de datos
  personales de terceros, nada de vigilancia a personas concretas.
  OSINT público y agregado, o no entra.

## 7. Skills/agentes necesarios (construir como módulos)

1. **Formulador de preguntas**: convierte «¿se cae la dictadura?» en
   árbol de preguntas resolubles con criterio y fuente de resolución.
2. **Buscador de tasas base**: clase de referencia + frecuencia
   histórica citable para cada pregunta.
3. **Ingestor OSINT**: RSS/GDELT/ACLED/mercados/series, con fiabilidad
   por fuente y deduplicación por embeddings.
4. **Extractor de hechos**: noticia → hechos atómicos fechados con
   enlace; separa hecho, opinión y rumor.
5. **Medidores diversos**: prompts/modelos con datos distintos +
   abogado del diablo; salida JSON probabilidad+razones+gatillos.
6. **Agregador calibrado**: pesos por Brier histórico, extremización
   condicionada, corrección de calibración aprendida.
7. **Modelo estadístico de indicadores**: logística/GBM rolling-origin
   sobre protestas/tono/precios/apagones; un medidor más, puntuado.
8. **Auditor Átropos**: resolución, scores, curva de calibración,
   informe de fallos (qué señal engañó, qué sesgo apareció).
9. **Escenarista**: de las probabilidades a narrativa útil para
   Emmanuel (contenido, decisiones), sin inflar certezas.
10. **Guardián anti-humo**: bloquea publicar probabilidad sin pregunta
    resoluble, sin tasa base o con evidencia de una sola fuente dudosa.

## 8. Cómo medir si se alcanza el «80%» (y qué prometer)

Protocolo de validación, en orden:

1. **Arranque con preguntas cortas y muchas**: 100+ preguntas de
   1-8 semanas (Cuba, Brasil, economía, deporte, tech) para tener
   resoluciones rápidas y curva de calibración inicial. Sin esto, el
   primer año es fe.
2. **Métricas públicas internas**: Brier y log score por agente/
   horizonte/tema; curva de calibración (bin 60-70%, 70-80%, 80-90%,
   90-100%: ¿ocurre lo que dice?); comparación contra tres líneas base:
   siempre-50%, tasa base sola, y multitud/mercado cuando exista.
3. **Meta realista año 1**: Brier global ≤0.18 en preguntas ≤3 meses y
   calibración de bins altos dentro de ±10 puntos; bins 80-90%
   ocurriendo 70-90% (con n≥30 en el bin antes de cantar victoria).
4. **Meta ambiciosa año 2**: Brier ≤0.15 sostenido y ventaja sobre la
   multitud en temas donde MoirIAS tenga señal propia (Cuba/Brasil).
5. **Lo que nunca se promete**: acierto 80% en eventos raros anuales,
   fechas exactas de caídas de régimen, ni «la computadora cuántica lo
   calculó». MoirIAS no es cuántica ni falta que hace: es método,
   datos, agregación y registro. El nombre es poesía; el motor es
   estadística.

Ejemplo de descomposición para «Cuba 2027» (sin responderla aquí: eso
es trabajo de análisis con evidencia fechada, no de esta investigación):
preguntas resolubles por trimestre sobre apagones, protestas,
defecciones, patrocinador externo, precios, migración y presión de
EE. UU., cada una con tasa base y gatillos; el escenario «caída» es una
rama del árbol con su probabilidad compuesta, actualizada cuando las
señales se muevan, no un titular.

## 9. Riesgos y límites honestos

- **Cisnes negros**: intervenciones, muertes, accidentes no se predicen;
  se les asigna masa de probabilidad y se vigilan gatillos.
- **Sesgo de deseo**: Emmanuel (y cualquiera) quiere oír que cae; el
  abogado del diablo y la tasa base existen para eso. Si MoirIAS solo
  dice lo que queremos oír, es propaganda con APK.
- **Datos sucios**: GDELT duplica y exagera; redes sesgan; Cuba publica
  poco y tarde. Fiabilidad por fuente y triangulación obligatorias.
- **Reflexividad**: publicar una predicción puede mover el evento
  (protestas, mercados). Compartir fuera = decisión de Emmanuel caso
  por caso.
- **Legal/ético**: solo fuentes públicas, sin datos personales, sin
  apostar dinero por defecto; si algún día se conecta a mercados con
  dinero, aprobación y límites aparte.
- **Coste**: medidores nube cuestan por pregunta; presupuesto por
  pregunta y caché de evidencia. Local clasifica, nube piensa poco y
  bien.

## 10. Primeras tareas ejecutables

1. Esquema de datos: pregunta, versión, evidencia, resolución, score
   (JSON/SQLite) + cadena de hashes.
2. Formulador: 30 preguntas semilla resolubles (Cuba/Brasil/mundo,
   1-12 semanas) con tasa base y fuente de resolución, para veredicto
   de Emmanuel.
3. Ingestores mínimos: RSS curado + GDELT + Metaculus/Polymarket
   (lectura) + serie manual de indicadores Cuba (apagones, USD
   informal) con fuente por dato.
4. Medidores v1 del lado Muse: 3 medidores + abogado del diablo,
   agregación simple ponderada, registro de cada salida.
5. Átropos v1: resolución manual asistida + Brier/calibración en tabla.
6. Maqueta APK Godot: tres Moiras, preguntas vivas, hilo de evidencia,
   calibración; capturas para veredicto antes de lógica completa.
7. Qwen local clasificador de señales dentro del APK (reusar plugin
   del editor).
8. Informe a los 90 días: Brier, calibración, fallos, y si el sistema
   merece seguir creciendo o se corta el hilo.

## Fuentes principales

- Halawi et al., LLM vs Metaculus/superforecasters (resumen):
  https://datafield.dev/learning-prediction-markets/part-07/chapter-41/case-study-01.html
- ForecastBench / FRI 2026:
  https://rillor.com/insights/llm-forecasting-accuracy-benchmarks/report
  y https://predictiontool.ai/blog/ai-forecasting-accuracy-2026
- Metaculus FutureEval 2026:
  https://horusanalytics.ai/articles/can-ai-forecast-real-world-events
- Brier y calibración explicados:
  https://www.replenum.com/learn/forecasters-and-forecasting-accuracy
- Agregación/extremización/dependencia:
  https://deliberus.com/docs/research/how-independent-reasons-add/literature-pooling-and-dependence.md
- GDELT vs POLECAT para forecasting:
  https://www.mdpi.com/2306-5729/11/7/158
- Alerta temprana ACLED/GDELT:
  https://iris.unito.it/bitstream/2318/2030830/1/SLIDES_JT_Peace_Science_Conference.pdf
- Redes sociales y unrest (América Latina):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4643851/
- Supervivencia autocrática / defección militar (working paper):
  https://www.governancetopology.com/downloads/academic-papers/A08-autocrat-survival.pdf
- Base técnica APK: `~/workspace/editor-apk-castle/INVESTIGACION.md`,
  `~/workspace/editor-apk-castle/PLAN.md`
