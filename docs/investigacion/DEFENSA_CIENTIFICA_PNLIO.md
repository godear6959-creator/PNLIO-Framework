# PNLIO: defensa científica y agenda de validación
**Autor responsable:** Gonzalo Mauricio De la Rivera Arellano — Chile.  
**ORCID:** https://orcid.org/0009-0001-9455-8416  
**Fecha:** 16 de diciembre de 2026.  
**Estado:** documento de posición, no revisado por pares. Elaboración asistida por ChatGPT bajo dirección del autor. Licencia Apache 2.0.

## Resumen
PNLIO propone investigar la continuidad informacional mediante memoria externa, verificación de coherencia y sustitución de modelos en condiciones de soberanía computacional. Su mérito potencial reside en la integración de estos elementos y en una metodología longitudinal de colaboración humano-IA. No se reivindica prioridad mundial demostrada.

## Antecedentes
Licklider (1960) formuló la cooperación estrecha entre humanos y computadoras, reservando al humano la formulación de objetivos e hipótesis. Lesh et al. (2004) desarrollaron antecedentes de colaboración complementaria. Wu et al. (2025) propusieron LongMemEval, que permite evaluar recuperación, razonamiento temporal, actualización y abstención en conversaciones prolongadas. PNLIO debe compararse con estos antecedentes, no presentarlos como inexistentes.

## Evidencia y aportes
- [Declaración de autoría](../../AUTHORSHIP.md): reconoce ChatGPT, Meta AI, Kimi, Le Chat, Gemini y Claude. No implica respaldo de sus proveedores.
- [Vindicator v6.1](../../tools/vindicator/vindicator_esqueleto_2.py): implementación local mediante Ollama, entropía de Shannon de la entrada y registro de estado. Este archivo no implementa por sí solo memoria persistente ni RCR.
- [Informe histórico v6](../../pnlio/Informe_Tecnico_Metricas_PNLIO_v6.md): evidencia descriptiva de sesiones, no ensayo controlado. Tres errores de Ollama recibieron RCR=1; deben excluirse de la evaluación semántica y contabilizarse como fallos operacionales. La asociación con longitud requiere control.
- [Commit de Vindicator](https://github.com/godear6959-creator/PNLIO-Framework/commit/d8224e15b28bf597109a30a1374b0fa6441ea1a3): evidencia de existencia de artefactos, no prueba de prioridad cronológica absoluta.

## Hipótesis falsable
Una arquitectura externa de memoria y verificación puede preservar hechos y restricciones al sustituir el modelo de lenguaje, mejor que controles comparables. El aporte específico de RCR debe evaluarse mediante ablación y métricas externas.

## Protocolo propuesto
Comparar cuatro condiciones: modelo sin memoria, RAG convencional, PNLIO sin RCR y PNLIO con RCR. Usar idénticos modelos, presupuesto de contexto y datos; 300 ensayos emparejados por condición como objetivo inicial, 60 pasos y sustitución en el paso 30. Incluir LongMemEval y casos sintéticos con hechos, actualizaciones, contradicciones y preguntas sin respuesta. Registrar versiones, semillas, hardware, latencia, errores y consumo de recursos. Evaluar exactitud, contradicciones, abstención y continuidad antes y después del cambio. Informar intervalos de confianza, diferencias emparejadas y tasa de fallos. Prerregistrar la fórmula exacta de RCR y el análisis antes de ejecutar. No excluir fallos del indicador global de fiabilidad. No se han ejecutado estos ensayos en esta revisión.

## Defensa
La investigación independiente merece evaluación por su reproducibilidad y mérito técnico, no por afiliación institucional. PNLIO presenta una agenda diferenciada de integración local y continuidad multimodelo. La originalidad específica y superioridad siguen siendo hipótesis abiertas; tampoco se demuestra consciencia artificial. La colaboración declarada con IA es una práctica de transparencia metodológica.

## Referencias
1. Licklider, J. C. R. (1960). Man-Computer Symbiosis. https://doi.org/10.1109/THFE2.1960.4503259
2. Lesh, N., Marks, J., Rich, C., y Sidner, C. L. (2004). Man-Computer Symbiosis Revisited. https://www.merl.com/publications/docs/TR2004-053.pdf
3. Wu, D., et al. (2025). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf

## Límites
Revisión bibliográfica selectiva, no sistemática; sin búsqueda exhaustiva de patentes ni replicación independiente. DOI de PNLIO pendiente. Consultar [CITATION.cff](../../CITATION.cff).
