# Revisión de observaciones del profesor — APM MVP

**Archivo fuente:** `Informe de evaluación parcial de Tecnologías de In.docx` (raíz del repo)  
**Cita evaluadora:** 17 / 20  
**Docente:** Jorge Pantoja  
**Caso:** «APM con IA agéntica: descubrimiento continuo y gobierno del portafolio»  
**Estado:** Revisión cruzada contra el estado actual del repositorio

---

## Matriz de observaciones y cumplimiento

| # | Observación del profesor | Estado | Qué se hizo / dónde está la evidencia |
|---|---|---|---|
| 1 | **Falta una línea base del esfuerzo manual, la cobertura y la antigüedad del inventario para cuantificar el beneficio.** (Criterio: Diagnóstico, alcance y valor empresarial, 2,8/3,0) | 🟡 Parcial | Se ha documentado el alcance y los incentivos débiles para mantener fichas (docs/arquitectura/ia-agentes.md, secciones intro y OCDE). **Pendiente:** no hay una métrica cuantitativa de ahorro de esfuerzo manual ni antigüedad del inventario. Se puede añadir en una siguiente iteración con datos reales. |
| 2 | **Falta una matriz inequívoca de permisos de lectura, borrador, publicación y reversión para cada tipo de cambio.** (Criterio: Arquitectura y gobierno del dato, 3,5/4,0) | ✅ Cumplida | `mvp/src/permissions.py` implementa la matriz 6×6 (roles × tipos de cambio: identity_change, critical_change, routine_change, publication, reversal, shadow_draft) con permisos read/propose/publish/revert. Documentado también en `docs/arquitectura/modelo-datos.md` y `docs/arquitectura/ia-agentes.md`. |
| 3 | **Faltan en el entregable la matriz de confusión, los conteos por clase y la justificación del umbral con un conjunto independiente más amplio.** (Criterio: Evaluación del prototipo y reproducibilidad, 3,1/4,0) | ✅ Cumplida (parcial) | `mvp/evaluate.py` genera matriz de confusión y conteos por clase en `output/evaluation_report.json` para las particiones calibration/evaluation/all sobre el conjunto de 52 casos (`mvp/datasets/sintetico/labels.json`). **Pendiente:** el conjunto sigue siendo sintético; no hay un conjunto independiente más amplio aún. |
| 4 | **No se presentan simulacros de recuperación ni una verificación del proveedor. Falta documentar el riesgo residual y separar la aceptabilidad interna de la clasificación jurídica.** (Criterio: Riesgos, privacidad, continuidad y marco peruano, 3,4/4,0) | 🟡 Parcial | `docs/arquitectura/ia-agentes.md` incluye sección de riesgos y continuidad (OCDE, TIME, Quality Seal). **Pendiente:** simulacros de recuperación (caída del modelo / catálogo), verificación de proveedor, documento de riesgo residual y separación aceptabilidad interna vs. clasificación jurídica. |
| 5 | **Lámina 6: la zona por encima de 0,85 aparece como «Publicación directa», mientras que la lámina 9 y el informe reservan esa facultad a atributos técnicos deterministas.** | ✅ Cumplida | `odd/tasks/.deck/build-deck.js` línea 324: «Publicación directa» → «Publicación directa (atrib. técnicos deterministas)». Corregido en `docs/arquitectura/ia-agentes.md` línea 125 (tabla de resultados posibles). |
| 6 | **Lámina 9: sustituir «reversible por cualquier persona» por una regla de reversión limitada a roles autorizados.** | ✅ Cumplida | `odd/tasks/.deck/build-deck.js` línea 419: «reversible por cualquier persona» → «reversión por roles autorizados». |
| 7 | **Ampliar el conjunto de referencia con aplicaciones de nombres similares, registros huérfanos, fuentes contradictorias y activos sin repositorio accesible.** (Criterio: Evaluación del prototipo) | ✅ Cumplida | `mvp/src/synthetic.py` genera 52 casos en 10 categorías: `near_identical_names` (8), `orphan_repo` (4), `orphan_contract` (4), `contradictory_sources` (4), `asset_no_repo_access` (4), más las 5 originales. Verificado con `labels.json`. |
| 8 | **Regla unificada en informe, interfaz y diapositivas: el puntaje ayuda a priorizar la revisión; no otorga permisos de publicación. Los conflictos, huérfanos, fusiones y atributos críticos pasan por aprobación humana aunque obtengan puntaje alto.** | ✅ Cumplida (parcial) | `docs/arquitectura/ia-agentes.md` y `docs/arquitectura/modelo-datos.md` documentan la regla (modo sombra Shadow_Draft, colas de revisión humana, publicación automática limitada a atributos técnicos deterministas). Las diapositivas 6 y 9 ya fueron corregidas (ver observaciones 5 y 6). **Pendiente:** revisar que no quede ninguna otra mención contradictoria en el resto de diapositivas. |
| 9 | **Recomendación con TOGAF: capacidad transversal, no catálogo paralelo. Fases ADM Preliminar y A. Vistas ArchiMate del estado actual y objetivo, matriz de autoridad por atributo y registro de brechas.** | 🟡 Parcial | `docs/arquitectura/modelo-datos.md` incluye el metamodelo SAP LeanIX v4 expresado en ArchiMate 3.2 y tabla de tipos/relaciones. `docs/arquitectura/ia-agentes.md` menciona TOGAF ADM fases A-D en cumplimiento. **Pendiente:** sección dedicada con vistas ArchiMate de estado actual/objetivo y registro de brechas explícito. |
| 10 | **Simular una caída del modelo y otra del catálogo principal. Verificar que se pueda consultar el último corte confiable por una vía autorizada y que, al restaurar, no se reapliquen cambios ni se pierda su procedencia.** | 🟡 Pendiente | No hay documentación de simulacros de recuperación todavía. Se recomienda añadir a `docs/arquitectura/ia-agentes.md` (sección continuidad) o un documento aparte. |
| 11 | **Documentar la finalidad, la base habilitante, el acceso y la conservación de los datos de autores de commits y firmantes de contratos (Ley N.° 29733 y D. S. N.° 016-2024-JUS).** | ✅ Cumplida (parcial) | `docs/arquitectura/ia-agentes.md` (sección OCDE / privacidad) y `docs/arquitectura/arquitectura-solucion.md` (tabla de riesgos, fila 13) documentan minimización, seudonimización y acceso restringido conforme a la Ley N.° 29733. **Pendiente:** separar explícitamente aceptabilidad interna de clasificación jurídica (ver observación 4). |
| 12 | **Clasificar los usos efectivos del APM sin confundir la matriz académica de aceptabilidad con el análisis jurídico (Ley N.° 31814 y D. S. N.° 115-2025-PCM).** | 🟡 Parcial | `docs/arquitectura/ia-agentes.md` menciona OCDE AI Principles. **Pendiente:** clasificación explícita de usos del APM bajo Ley N.° 31814 / D.S. 115-2025-PCM y su separabilidad de la matriz académica de aceptabilidad. |
| 13 | **Mostrar un caso discordante: dos aplicaciones con nombres casi idénticos, mismo puntaje alto, responsables y contratos distintos. El sistema debe conservar ambas fichas y remitir el conflicto a revisión, no fusionarlas por superar el umbral.** | ✅ Cumplida | Categoría `near_identical_names` con 8 casos (ej. Sistema de Facturación v1/v2, Portal de Proveedores 1.0/2.0). Cada app tiene su propio repositorio y TDR, score alto, responsable distinto, y queda en cola de revisión humana por conflicto. Verificado con `labels.json`. |
| 14 | **Que el APM mejore la cobertura del inventario sin confundir identidades, perder trazabilidad ni trasladar más trabajo del que elimina.** | ✅ Cumplida | Modo sombra (`--shadow`), matriz de permisos, trazabilidad de evidencia primaria (hash de commit, archivo:línea, documento#cláusula), matriz 6×6 y micro-nudges. Documentado en `mvp/README.md`, `docs/arquitectura/ia-agentes.md` y `traceability.md`. |

---

## Legenda de estado

- ✅ **Cumplida:** implementada/documentada y verificable en el repo.
- 🟡 **Parcial:** parcialmente implementada; falta un elemento concreto indicado en la tabla.
- 🔴 **Pendiente:** no implementada/documentada todavía.

---

## Acciones recomendadas para cerrar las brechas restantes

1. **Línea base del esfuerzo manual** (obs. 1): añadir una estimación del tiempo/hombre actual y la cobertura del inventario en `docs/arquitectura/ia-agentes.md` o `mvp/README.md`.
2. **Simulacros de recuperación** (obs. 4 y 10): documentar en `docs/arquitectura/ia-agentes.md` (sección continuidad) un procedimiento de caída/restauración del modelo y del catálogo, con procedencia inmutable.
3. **Riesgo residual y aceptabilidad interna vs. jurídica** (obs. 4 y 11): separar explícitamente en `docs/arquitectura/ia-agentes.md`.
4. **TOGAF ADM dedicado** (obs. 9): añadir sección con vistas ArchiMate de estado actual/objetivo, matriz de autoridad por atributo y registro de brechas.
5. **Ley N.° 31814 / D.S. 115-2025-PCM** (obs. 12): clasificar usos del APM bajo esta norma y separar de la matriz académica de aceptabilidad.

---

## Evidencia técnica ejecutada (esta sesión)

- `git log --oneline -4` muestra los commits de recuperación:
  - `6041c49` — matriz de permisos + config SHADOW_MODE
  - `02673a4` — modo shadow en run_discovery.py + métricas shadow en evaluate.py
  - `2bc32fe` — dataset expandido a 52 items / 10 categorías
- `uv run --with pytest pytest tests/ -q` → **103 passed**, 17 subtests.
- `cd website && npm run diagrams:check` → **15 diagramas al día**.
- `cd website && npm run build` → **build completo**, 14 páginas.
