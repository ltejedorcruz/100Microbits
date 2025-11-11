# **Libro PEGS — Project (v1.0, 11/11/2025)**

> Este documento organiza el trabajo del proyecto micro:bit para que lleguemos a demo con garantías. Está pensado para que cualquier compi del grupo lo entienda rápido y sepa qué tocar.

## **P.1 Roles y personal**

* **PO (Product Owner):** prioriza backlog y acepta entregables.
* **Líder Técnico (TL):** decisiones de arquitectura, revisa MR críticos.
* **Resp. Subsistemas:**

  * **Radio** (grupo/canal/power).
  * **UI/Entradas** (LEDs, botones, feedback).
  * **Sensores** (acelerómetro/temperatura si aplica).
  * **Log/USB** (REPL, trazas).
* **Resp. Caso de Uso (por CU):** se asegura del extremo a extremo de cada CU.
* **QA/Pruebas:** define criterios S.6 y prepara scripts/planillas.
* **Doc/PEGS:** mantiene libros, glosario y enlaces entre artefactos.

> Rotamos **“responsable de sprint”** semanalmente para no bloquear revisiones. Pautas oficiales de roles y de mantener PEGS siempre actualizados en GitLab.  

## **P.2 Elecciones técnicas impuestas**

* **Plataforma:** **BBC micro:bit v2** (ARM Cortex-M4 nRF52833, **128 KB RAM**, **512 KB flash**). 
* **Lenguaje/Runtime:** **MicroPython** + **REPL por USB** para debug/logs. 
* **Herramientas:** **mu-editor** o web IDE oficial; repositorio **GitLab** URJC con el profesor como Maintainer.  
* **Proceso dev:** issues → ramas → **MR con “Closes #n”**, boards **todo/doing/done**, milestones semanales.  

## **P.3 Calendario e hitos**

* **M1 (11–16 nov)**:

  * S-RADIO mínimo (send/receive_full, power/group) + log básico por USB.
  * **Demo corta**: emisión/recepción a 5 m con tasa ≥90% en 1 min.
  * **Cierre:** issues #P1–#P6 cerradas con MR y evidencias. 
* **M2 (17–23 nov):**

  * CU Telemetría USB (200 ± 50 ms), UI para cambiar **group/canal**.
  * Entrevista #1 (docente/lab) y actualización de riesgos. 
* **M3 (24–30 nov):**

  * Pruebas cruzadas con otro equipo (interoperabilidad) y PEGS v1.1.

> Cada hito se valida con **criterios medibles** y MR aceptados.

## **P.4 Tareas y entregables** *(todo ligado a issues)*

* **P4.1** Estructura `/doc` con plantillas PEGS → *Entregable:* libros iniciales (commit). 
* **P4.2** S-RADIO mínimo → *Entregable:* script + log con 10 tramas y dBm.
* **P4.3** S-LOG (USB/REPL) → *Entregable:* capturas mu-editor + CSV.
* **P4.4** S-UI (A cambia **group**, A+B cambia **canal**) → *Entregable:* vídeo corto y README de uso.
* **P4.5** CU Telemetría (200 ms) → *Entregable:* serie temporal y análisis.
* **P4.6** Entrevista #1 → *Entregable:* acta y actualización de P/E/S. 

> **DoD común:** MR que cierra la issue + prueba adjunta + doc actualizada. 

## **P.5 Elementos tecnológicos requeridos**

* **HW:** 2× micro:bit v2, 2× mi:power/baterías, cable USB, PC con Chrome. 
* **SW:** mu-editor / web IDE, Python 3 para scripts auxiliares, Git/GitLab. 
* **Feasibility checks rápidos:** disponibilidad de placas/baterías y alcance radio en aula antes de M1. (Recomendado por Standard Plan: chequear dependencias tecnológicas pronto). 

## **P.6 Riesgos y mitigación**

| ID | Riesgo                       | Prob. | Impacto | Mitigación                                             | Evidencia            |
| -- | ---------------------------- | ----: | ------: | ------------------------------------------------------ | -------------------- |
| R1 | Interferencias radio en aula |     M |       A | usar **group/canal** alternos; medir dBm antes de demo | plan de canalización |
| R2 | Latencia/colas en `radio`    |     M |       M | ajustar `queue` y periodo; logs de p95                 | CSV + vídeo          |
| R3 | Falta de HW/batería          |     B |       A | inventario + baterías extra                            | checklist M1         |
| R4 | MR sin revisar               |     M |       M | rotación del **reviewer** y SLA 24 h                   | histórico MR         |
| R5 | Curva MicroPython/IDE        |     M |       M | katas rápidas y pairing en M1–M2                       | notas de sesión      |

> Standard Plan anima a ligar P.6 con P.2/P.5 porque decisiones impuestas y tech externas suelen introducir riesgo. 

## **P.7 Proceso de requisitos y reporte**

* **Cómo capturamos requisitos:** entrevistas + exploración + casos de uso/HU, alimentando PEGS continuamente. Preguntas guía para obtener restricciones, métricas y prioridades.  
* **Repositorio único:** todo va como **issue** (requisito, CU/HU, doc, test). **MR** con revisión por pares, boards y milestones. 
* **Reporte semanal:** % issues cerradas, estado de demo, riesgos actualizados y próximos pasos (este P.7 actúa como diario de proyecto, tal como propone el Standard Plan). 

---

### E. Evidencias y trazabilidad

* **Issues mínimas sugeridas:**

  * **#P1** Subir plantillas PEGS (doc/).
  * **#P2** Configurar labels/board/milestones.
  * **#P3** S-RADIO mínimo + prueba de alcance.
  * **#P4** S-LOG por USB + capturas.
  * **#P5** S-UI (group/canal).
  * **#P6** Entrevista #1 y actualización PEGS.
* **Cómo cerramos:** MR con **“Closes #n”**, evidencias (logs, vídeos, capturas), y enlaces entre P↔S↔E↔G según el Standard Plan. 