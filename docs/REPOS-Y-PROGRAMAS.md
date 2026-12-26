# MoirIAS — repos públicos y programas gubernamentales: qué aprender

Fecha: 2026-12-25. Solo lectura e investigación; no se descargó ni ejecutó
código de terceros. Base: `PROMPT-CREACION-MOIRIAS.md` e
`INVESTIGACION-MOIRIAS.md` (Cloto hila, Láquesis mide, Átropos corta;
calibración medida, no acierto prometido).

## Veredicto en una frase

MoirIAS no inventa nada esencial: los bots de Metaculus ya hacen el
comité multi-agente, ForecastBench ya hace el registro anti-trampa,
ViEWS/CAST ya hacen alerta temprana con ensembles, e IARPA ya demostró
hace 15 años que gana el método (tasa base + agregación + puntuación),
no el oráculo. La ventaja posible de MoirIAS es juntarlo todo en un APK
personal, en español, sobre temas que a Emmanuel le importan, con
credibilidad visible. El error a evitar es el de casi todos: prometer
predicción cuando lo que hay es correlación con el pasado reciente.

---

## 1. Repositorios públicos

| Repo | Qué hizo | Estado / licencia | Veredicto |
|---|---|---|---|
| [Metaculus/forecasting-tools](https://github.com/Metaculus/forecasting-tools) | Framework oficial para bots de Metaculus: wrapper API, LLM unificado con reintentos y coste, MainBot (el más preciso, más caro) y TemplateBot (barato) | Activo desde dic-2024, fase experimental sin garantías de API | **Reutilizar ideas**: separación bot/investigación/coste; no depender de su API inestable |
| [Metaculus/metac-bot-template](https://github.com/Metaculus/metac-bot-template) | Bot mínimo funcionando en minutos con GitHub Actions cada 20 min; enlaza bots comunitarios que lo superaron | Activo, mantenido | **Aprender**: arranque simple primero, complejidad después; cron de GitHub como infraestructura pobre |
| [No-Stream/nostreambot-metaculus-bot](https://github.com/No-Stream/nostreambot-metaculus-bot/blob/HEAD/README.md) | Ensemble multi-modelo + investigación agéntica con búsqueda; 15º de 277 en FutureEval verano 2026, ~256 preguntas puntuadas; herramienta de postmortem/residuales | Activo; ~US$2,60/pregunta en APIs; cron de GitHub solo disparó ~22% de lo programado | **Aprender mucho**: postmortem de fallos, coste por pregunta real, no fiar la vigilancia a cron gratuito |
| [Panshul42/Forecasting_Bot_Q2](https://github.com/Panshul42/Forecasting_Bot_Q2) | Comité de 5 agentes (Claude/GPT) con prompt chaining y agregación estadística | AGPL-3.0; proyecto de torneo 2025 | **Aprender** el patrón comité; **evitar** copiar código AGPL en un APK que se quiera cerrar |
| [LarryLin666666/Multi-Agents-Forecasting-Pipeline](https://github.com/larrylin666666/multi-agents-forecasting-pipeline/blob/HEAD/README.md) | 5 forecasters, búsqueda dual histórica+actual, ensembling ponderado | Declarado «vibe coding», sin garantía de calibración | **Aprender** búsqueda dual; **evitar** su nivel de ingeniería: sin puntuación propia no hay credibilidad |
| [adjacentresearchxyz/vox](https://github.com/adjacentresearchxyz/vox) | Comité de 5 personas + prior de mercados de predicción políticos | 2025, torneo | **Aprender**: prior de mercado como un medidor más, nunca como verdad |
| [forecastingresearch/forecastbench](https://arxiv.org/html/2409.19839v4) | Benchmark dinámico: 1.000 preguntas/2 semanas, mitad mercados (Kalshi/Metaculus/Polymarket) mitad series (ACLED/FRED/DBnomics), leaderboard nocturno, inmune a contaminación | MIT código, CC-BY-SA datos; financiado hasta mediados 2027 | **Reutilizar el diseño**: preguntas futuras, resolución automática, Brier; su riesgo es nuestro riesgo: sin financiación, muere |
| [prio-data/viewsforecasting](https://github.com/prio-data/viewsforecasting/blob/main/LICENSE.md) + [views_api](https://github.com/prio-data/views_api) | ViEWS: ensemble mensual, 36 meses, país y celda 55×55 km, evaluación pública continua | Código CC-BY-NC 4.0 (no comercial), datos CC-BY-SA 4.0, API MIT; modelos 2018/2020-21 deprecados y sin mantener | **Aprender** ensemble+evaluación pública; **evitar** reutilizar código NC si MoirIAS se monetiza; consumir datos/API con atribución |
| [openeventdata/petrarch2](https://github.com/openeventdata/petrarch2) | Codificador de eventos quién-hizo-qué-a-quién (CAMEO) desde noticias, sucesor de TABARI | MIT, pero Python 2, sin actualizar desde 2019 | **Aprender** la ontología CAMEO; **evitar** el código: diccionarios frágiles, muerto en la práctica |
| Social-Unrest-Prediction-NLP (curso 2022, revivido 2026) | Predecir unrest desde texto de noticias ACLED/GDELT | Su propio README confiesa: el 0,85 era **fuga de etiquetas** circular; al rehacerlo sin fuga, el texto de noticias **no añade skill** sobre el registro de eventos | **Aprender la lección más valiosa del lote**: leakage mata más proyectos que la falta de IA |
| mhadeli/drc-escalation-forecasting | ML ACLED + posts X filtrados por LLM vs ViEWS en RDC | Honesto: bate a ViEWS pero **empata/pierde contra repetir el último mes** | **Aprender**: baseline tonto obligatorio; si no bates «mañana igual que hoy», no tienes modelo |

Fuentes de esta sección: READMEs enlazados en la tabla;
ForecastBench ICLR 2025 https://arxiv.org/html/2409.19839v4 ;
ViEWS https://viewsforecasting.org/source-code/ y
https://cordis.europa.eu/article/id/443344-using-machine-learning-to-identify-political-violence-and-anticipate-conflict

### Patrones que se repiten en los repos que funcionan
1. Comité diverso > modelo único; investigación con búsqueda > memoria
   del LLM. Los modelos «de caja» quedan bajo la mediana humana.
2. Coste real por pregunta: dólares, no céntimos, si hay ensemble +
   búsqueda. Presupuesto por pregunta o MoirIAS se come el bolsillo.
3. Infraestructura pobre falla en silencio: cron gratuito que dispara
   22%, APIs retiradas (Bing News 2025), GDELT que se apagó sin aviso en
   junio 2025. Toda fuente necesita plan B y alarma de silencio.
4. Licencias trampa: AGPL y CC-BY-NC parecen «abierto» hasta que quieres
   vender o cerrar el APK. Revisar antes de copiar una línea.
5. Abandono silencioso: la mayoría de repos de torneo mueren al acabar
   el torneo. Sin registro/puntuación propios, no queda ni el aprendizaje.

---

## 2. Programas gubernamentales e institucionales

### IARPA (inteligencia EE. UU.) — la madre de todo esto
- **ACE (2011-2015)**: torneo de forecasting geopolítico; Good Judgment
  Project ganó con voluntarios, tasa base, descomposición, equipos y
  agregación extremizada, superando en 25-30% a analistas con información
  clasificada según Tetlock. IARPA lo llama el mayor experimento de
  forecasting: millones de pronósticos, 4 años. Lección: método >
  secretos. Matiz honesto: reanálisis posteriores disputan cuánto del
  efecto era entrenamiento/equipo y cuánto selección de preguntas/talento.
  Fuentes: https://www.iarpa.gov/who-we-are/history/our-programs y
  https://secsig.org/research-library/knowledge-management/forecasting-scorekeeping/
- **OSI / EMBERS (2012-2015)**: anticipar eventos sociales (protestas,
  crisis, migración, brotes) con datos públicos: tweets, noticias,
  búsquedas, indicadores económicos. EMBERS predijo en vivo, evaluado
  por MITRE, con alertas estructuradas (cuándo, dónde, quién, por qué,
  probabilidad) y motor de fusión/supresión para no ahogar en falsos
  positivos. Precisión 0,69 / recall 0,82 en unrest latinoamericano,
  ~8,8 días de adelanto. Lección: alerta estructurada + supresión de
  ruido + auditoría de por qué se predijo. Fuente:
  https://arxiv.org/pdf/1402.7035
- **HFC (2016-2020)**: híbrido humano-máquina para forecasting
  geopolítico. Lección que hoy confirman Metaculus/ForecastBench:
  híbrido > humano solo > máquina sola.
- **FOCUS (2017-2021)**: forecasting contrafactual («¿qué pasaría si…?»)
  evaluado empíricamente. Lección para MoirIAS: los escenarios de
  Emmanuel («si EE. UU. aprieta el petróleo, ¿qué pasa?») también se
  pueden formular y puntuar, no solo narrar.
- **CREATE (2015-) y REASON (2023-, 42 meses)**: ya no predecir más,
  sino argumentar mejor: evidencia a favor/en contra, fortalezas y
  debilidades del razonamiento, como un corrector ortográfico de la
  lógica. Lección: el abogado del diablo de Láquesis no es adorno, es
  la dirección en que va la inteligencia profesional.
  Fuentes: https://www.iarpa.gov/images/PropsersDayPDFs/CREATE/CREATE_Proposers_Day_Briefing.pdf
  y https://cset.georgetown.edu/newsletter/january-12-2023/
- **GJ Open**: la herencia civil de ACE (Good Judgment Open), multitud
  puntuada en abierto. Lección: la multitud calibrada es un sensor que
  MoirIAS debe ingerir, no competir contra él a ciegas.

### DARPA — World Modelers
Integrar modelos causales cualitativos extraídos de literatura con
modelos cuantitativos y datos, para preguntas subnacionales a 1-5 años
(primer caso: inseguridad alimentaria). Piezas: Causemos (interfaz de
grafos causales), lectores de máquina que extraen afirmaciones causales
de miles de documentos, motores de inferencia. Lección: el grafo causal
con evidencia enlazada es la forma honesta de «analizar cualquier tema»;
sin él, el LLM improvisa causalidad. Riesgo: complejidad enorme, años y
millones para un dominio; MoirIAS debe copiar el grafo ligero, no la
maquinaria. Fuentes: https://www.darpa.mil/research/programs/world-modelers
y https://worldmodelers.com/

### UE — Conflict Early Warning System (EWS) + GCRI + Horizon Scanning
Desde 2012/2014: índice cuantitativo de riesgo (GCRI, horizonte 4 años)
+ análisis cualitativo diplomático/inteligencia + priorización política.
Es de los pocos sistemas que integran forecasting con decisión real.
Su punto débil documentado no es predecir: es la **brecha
aviso-respuesta**, nadie actúa a tiempo aunque el aviso exista; además
actualización anual lenta y nivel país sin detalle local. Lección para
MoirIAS: cada probabilidad debe venir con «qué harías tú con esto» y
fecha de revisión, o es decoración. Fuentes:
https://euiss.drupal-y.eworx.gr/sites/default/files/EUISSFiles/Brief_2024-1_Early%20warning_0.pdf
y https://reliefweb.int/node/3670157

### ONU / DPPA y ecosistema humanitario
Horizon scanning y análisis preventivo dentro de «sustaining peace»;
en la práctica, fragmentación entre agencias y la misma brecha
aviso-respuesta. El peer review humanitario de ACLED CAST (2024) es la
plantilla de auditoría a copiar: revisión técnica + ética antes de
operar. Fuente: https://reliefweb.int/node/3670157

### ACLED CAST (no gubernamental, pero es el estándar operativo)
Forecast mensual de conteos de violencia política, 6 meses, todo el
mundo, gradient boosting sobre historia ACLED + indicadores. Su propio
peer review admite el fallo central de todo el campo: **no predice bien
inicio ni escalada**, porque lo mueve la historia reciente; y los
usuarios sobreconfían en el número puntual si no se muestra el error
histórico junto a cada predicción. Lección directa: MoirIAS muestra
siempre intervalo + error pasado, o miente por omisión. Fuentes:
https://acleddata.com/acleddatanew/wp-content/uploads/2023/07/ACLED-CAST-Methodology-%E2%80%93-July-2023.pdf

### ViEWS (Uppsala/PRIO, financiación ERC/UE)
Ensemble transparente, mensual, 36 meses, evaluación fuera de muestra
continua y pública. Fuerte prediciendo continuación de conflicto
(AUROC país ~0,96 en África), débil en precisión subnacional y en
violencia baja/nueva. Lección: la persistencia es el 90% del «acierto»;
el valor está en el 10% de cambio, y ahí todos son débiles. Hay que
decirlo en la pantalla, no esconderlo.

---

## 3. Errores posibles de MoirIAS y mejoras concretas

| Error (visto en otros) | Cómo se vería en MoirIAS | Mejora concreta |
|---|---|---|
| Fuga de etiquetas / mirar el futuro | «Predecir» Cuba usando noticias que ya cuentan el desenlace; backtest inflado | Corte temporal estricto en todo entrenamiento/evaluación; registro inmutable con timestamp antes del evento |
| Baseline tonto ignorado | Celebrar batir a ViEWS perdiendo contra «igual que el mes pasado» | Toda predicción se compara contra persistencia y tasa base; si no los bate, se dice |
| Persistencia disfrazada de oráculo | 90% de «acierto» en que mañana Cuba sigue igual | Puntuar también resolución/discriminación (Brier descompuesto), no solo accuracy |
| LLM categoriza, no pronostica | El modelo decide «Cuba = país que cae» y todo lo demás es relleno; evidencia nueva no lo mueve | Medidores con datos distintos, tasa base primero, actualizaciones pequeñas forzadas por señal, abogado del diablo con veto parcial |
| Doble conteo de evidencia | 5 agentes leyendo la misma noticia = falsa confianza extremizada | Extremizar solo con independencia real; deduplicar fuentes por origen, no por URL |
| Fuente que muere en silencio | GDELT apagado, API retirada, cron al 22%: MoirIAS «tranquila» porque no ve nada | Alarma de silencio por fuente, plan B por señal, fecha de último dato visible en cada hilo |
| Número puntual sin error | «37%» sin intervalo ni historial = sobreconfianza del usuario | Intervalo + Brier histórico del tema junto a cada probabilidad (lección CAST) |
| Brecha aviso-respuesta | Probabilidades bonitas que no cambian ninguna decisión de Emmanuel | Cada pregunta lleva acción asociada y fecha de revisión; sin acción, es entretenimiento y se etiqueta así |
| Licencias trampa | Copiar AGPL/CC-NC y no poder monetizar/cerrar el APK | Lista blanca MIT/Apache/CC-BY para código; NC/AGPL solo lectura de ideas |
| Coste por pregunta descontrolado | Ensemble+búsqueda a US$2,60/pregunta × vigilancia diaria = ruina | Presupuesto por pregunta, caché de evidencia, Qwen local clasifica, nube piensa poco y bien |
| Sesgo de deseo | MoirIAS dice lo que Emmanuel quiere oír sobre Cuba | Tasa base obligatoria, abogado del diablo, puntuación pública interna aunque duela |
| Datos sucios / sesgo de cobertura | Donde no hay prensa, «no pasa nada»; el modelo aprende el hueco | Fiabilidad por fuente, marca de cobertura baja, triangulación; ausencia de señal ≠ señal de ausencia |
| Reflexividad | Publicar la predicción mueve el evento (protesta, mercado) | Compartir fuera solo con procede caso por caso |
| Abandono tras el torneo | Como los bots de Metaculus: muere el entusiasmo, muere el sistema | Registro y puntuación desde el día 1: aunque pare, queda el historial que vale |

## 4. Qué copiar, en orden de valor

1. **De IARPA/ACE**: tasa base, descomposición, agregación, Brier,
   entrenamiento breve del usuario. Es gratis y es lo que más acierta.
2. **De ForecastBench**: preguntas futuras resolubles, resolución
   automática, leaderboard propio anti-contaminación.
3. **De EMBERS**: alerta estructurada (cuándo/dónde/quién/por qué/
   probabilidad) + supresión de falsos positivos + auditoría.
4. **De los bots Metaculus**: comité diverso con búsqueda, postmortem
   de fallos, coste por pregunta medido.
5. **De ViEWS/CAST**: ensemble estadístico sobre series, evaluación
   pública continua, error histórico junto a la predicción.
6. **De REASON/CREATE**: corrector de argumentación: evidencia en
   contra y debilidades del razonamiento en cada informe.
7. **De DARPA World Modelers**: grafo causal ligero con evidencia
   enlazada por afirmación.
8. **De la UE**: probabilidad atada a decisión y revisión; sin eso,
   no hay sistema, hay horóscopo con presupuesto.

## Fuentes principales

- IARPA historia/ACE: https://www.iarpa.gov/who-we-are/history/our-programs
- EMBERS/OSI: https://arxiv.org/pdf/1402.7035
- Roadmap forecasting (Perry World House, tabla de programas IARPA):
  https://perryworldhouse.upenn.edu/app/uploads/2025/02/PWH-2022-Forecasting-Report-June-2022.pdf
- REASON: https://cset.georgetown.edu/newsletter/january-12-2023/
- DARPA World Modelers: https://www.darpa.mil/research/programs/world-modelers
- EU EWS: https://euiss.drupal-y.eworx.gr/sites/default/files/EUISSFiles/Brief_2024-1_Early%20warning_0.pdf
- ViEWS: https://viewsforecasting.org/source-code/ ,
  https://cordis.europa.eu/article/id/443344-using-machine-learning-to-identify-political-violence-and-anticipate-conflict
- ACLED CAST metodología y peer review:
  https://acleddata.com/acleddatanew/wp-content/uploads/2023/07/ACLED-CAST-Methodology-%E2%80%93-July-2023.pdf
- ForecastBench: https://arxiv.org/html/2409.19839v4
- Repos: tabla de la sección 1 (READMEs de cada repo)
