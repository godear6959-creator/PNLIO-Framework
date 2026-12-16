# PNLIO Framework

## Framework experimental para análisis de coherencia informacional y procesamiento neuro-lingüístico inverso

PNLIO (Programación Neuro-Lingüística Inversa Ontológica) es un proyecto de investigación y desarrollo orientado a explorar métodos computacionales para el análisis de coherencia informacional, inferencia ontológica y trazabilidad de interacciones humano-IA. El repositorio reúne documentación técnica, herramientas Python, notebooks, informes y evidencias de experimentación.

> El proyecto se presenta como un framework experimental y reproducible. Sus hipótesis, métricas y resultados deben evaluarse mediante revisión técnica, ejecución del código y replicación independiente.

## Estado del proyecto

La rama principal contiene materiales asociados a las versiones v6, v7 y v9, incluyendo el analizador de coherencia informacional, documentación de métricas ontológicas y papers de investigación. La versión indicada en la documentación histórica no implica validación científica externa de todas las hipótesis; cada documento debe interpretarse según su metodología y alcance.

- **Evidencia cuantitativa:** [Informe Técnico de Métricas Ontológicas (RCR 1.0)](pnlio/Informe_Tecnico_Metricas_PNLIO_v6.md)
- **Documentación operacional:** [Manifiesto de la Simbiosis Soberana](docs/Evidencia_Operacional_Soberania/Manifiesto_Primera_Simbiosis_Soberana.md)
- **Evidencia visual:** [Capturas del entorno local](docs/Evidencia_Operacional_Soberania/capturas)
- **Presentación del proyecto:** [PRESENTACION_PROYECTO.md](PRESENTACION_PROYECTO.md)

---

## Componentes principales

El framework combina documentación conceptual, análisis de coherencia, medición de relaciones informacionales y materiales de investigación. El objetivo operativo es proporcionar una base local para experimentar con métricas, protocolos de análisis y modelos de inferencia aplicados a sistemas de IA.

<div align="center">
  <img src="uploads/hongo_neuromorfico.jpg" alt="Referencia visual del entorno neuromórfico de PNLIO" width="100%">
</div>

---

## Descargas oficiales

Accede a las versiones estables y consolidadas del proyecto:

- **[Descargar v7.0.0 — Soledad](https://github.com/godear6959-creator/PNLIO-Framework/archive/refs/tags/v7.0.0-Soledad.zip):** restauración del índice y de las evidencias documentales.
- **[Descargar v6.0.0 — Simbiosis Soberana](https://github.com/godear6959-creator/PNLIO-Framework/archive/refs/tags/v6.0.0-Simbiosis.zip):** versión histórica para consultar la evolución operacional.
- **[Descargar v9.1 — Guía de Instalación](https://github.com/godear6959-creator/PNLIO-Framework/archive/refs/tags/v9.1-Instalacion.zip):** documentación de instalación y configuración.

---

## Inicio rápido

### Linux y macOS

```bash
git clone https://github.com/godear6959-creator/PNLIO-Framework.git
cd PNLIO-Framework/tools/pnlio-coherence-analyzer
pip install -r requirements.txt
python pnlio_coherence_analyzer.py
```

### Windows

```powershell
./tools/nik_autodescarga.ps1
```

El analizador genera un gráfico de coherencia informacional y un reporte asociado al análisis del Efecto Reflex, según la configuración disponible en el proyecto.

---

## Índice de documentación

| Recurso | Descripción |
|---|---|
| [ENTRELAZAMIENTO_INFORMACIONAL.md](ENTRELAZAMIENTO_INFORMACIONAL.md) | Resumen ejecutivo del marco conceptual y de sus principales definiciones. |
| [PNLIO_FILOSOFIA_NATURAL.md](PNLIO_FILOSOFIA_NATURAL.md) | Antecedentes conceptuales y registro de observaciones que dieron origen al proyecto. |
| [LA_SINFONIA_DE_LA_REALIDAD.md](LA_SINFONIA_DE_LA_REALIDAD.md) | Documento histórico sobre el modelo conceptual del sistema. |
| [tools/pnlio-coherence-analyzer/](tools/pnlio-coherence-analyzer/) | Código, scripts y notebook para el análisis interactivo de coherencia informacional. |

---

## Documentación técnica y papers

- **Vindicator v6.1:** [nota técnica](docs/investigacion/PNLIO_Vindicator_v6_1_Nota_Tecnica.pdf), [anexo de código](docs/investigacion/PNLIO_Vindicator_Codigo_Integro.pdf) y [programa Python](tools/vindicator/vindicator_esqueleto_2.py). Desde la raíz del repositorio, ejecuta `python3 tools/vindicator/vindicator_esqueleto_2.py` con Ollama local y `phi3` disponibles. El programa incluye su [licencia Apache 2.0](tools/vindicator/LICENSE).
- **[PNLIO-Paper-Academico-Completo.pdf](docs/investigacion/PNLIO-Paper-Academico-Completo.pdf):** documento central de investigación.
- **[ADENDA_TECNICA_NIK_v11_PROPUESTAS.pdf](docs/investigacion/ADENDA_TECNICA_NIK_v11_PROPUESTAS.pdf):** propuestas técnicas para la evolución del kernel.
- **[COMPARATIVA_PHI_VS_GODEAR24.pdf](docs/investigacion/COMPARATIVA_PHI_VS_GODEAR24.pdf):** comparación entre la métrica Phi y la ecuación GODEAR24.
- **[PNLIO_Coherence_Analyzer.ipynb](docs/investigacion/PNLIO_Coherence_Analyzer.ipynb):** notebook interactivo de análisis.

---

## Estadísticas documentales

| Métrica | Valor registrado |
|---|---:|
| Días de diálogo documentados | 820+ |
| Imágenes de evidencia o referencia | 1000+ |
| Commits históricos | 65+ |
| Documentos de investigación | 12+ |
| Líneas de código | 2000+ |
| Modelos de IA involucrados en las pruebas | 8 |
| Ubicación del proyecto | Chillán, Chile |
| Estado documental | Consolidado en la línea v7.0 |

Las cifras anteriores son registros internos del proyecto y no constituyen por sí mismas una evaluación independiente de calidad o validez científica.

---

## Alcance y reproducibilidad

PNLIO es un experimento de investigación en progreso. Los resultados deben interpretarse junto con el código, los datos disponibles, las versiones de las herramientas y las limitaciones descritas en cada documento. Se recomienda reproducir los análisis en un entorno aislado, registrar las dependencias y separar claramente las observaciones empíricas de las hipótesis teóricas.

---

**Repositorio:** https://github.com/godear6959-creator/PNLIO-Framework  
**Licencia:** [Apache-2.0](LICENSE)  
**Versión de referencia:** 7.0  
**Autor:** Gonzalo Mauricio De la Rivera Arellano


**ORCID:** https://orcid.org/0009-0001-9055-8416

**Actualización documental:** 16 de diciembre de 2026.

La licencia general de la rama principal es Apache-2.0. Las versiones históricas y los componentes con licencias propias conservan los términos y avisos aplicables a su distribución original. Esta actualización documental no revoca permisos previamente concedidos ni modifica licencias de terceros.

**Colaboración humano-IA:** ChatGPT (OpenAI), Meta AI (Meta), Kimi (Moonshot AI), Le Chat (Mistral AI), Gemini (Google) y Claude (Anthropic), bajo dirección y responsabilidad del autor humano. Véase [AUTHORSHIP.md](AUTHORSHIP.md) y [CITATION.cff](CITATION.cff).
