# Trazabilidad de Cambios — Recuperación y Maduración del MVP

## Resumen Ejecutivo

Este documento registra la reconstrucción completa del trabajo perdido tras la eliminación accidental del workspace (incluyendo 7 commits no pusheados) y la maduración del MVP con funcionalidades de shadow mode, matriz de permisos, dataset sintético expandido y actualización de documentación técnica.

**Fecha de reconstrucción**: 2025-11-30  
**Commit base**: `16bb490` (origin/main)  
**Estado actual**: `main` ahead 2 de `origin/main`

---

## 1. Contexto de la Pérdida

### Evento
- Un agente "destructor" creado por la Team Lead eliminó recursivamente todo el workspace (`/home/davis/Dev/application-portfolio-management`), incluyendo `.git` (841 MB, 10 commits locales no pusheados).
- Los commits perdidos: `5b72400`, `be6371d`, `c9dda59`, `c5b5cc6`, `dd6ce96`, `5502ab4`, `40d502b`, `35a2808` + anteriores.
- GitHub (`origin/main`) solo tiene hasta `16bb490` (docs only).

### Recuperación
1. `git clone` desde GitHub restauró la base en `16bb490`
2. Reconstrucción desde el historial de conversación (memoria de trabajo) en ~2 horas
3. Sin stash, bundles, backup, o `.Trash` disponibles

---

## 2. Commits Reconstruidos

### Commit `6041c49` — "chore: add permissions matrix and shadow mode config for MVP maturity"
- **Archivos**:
  - `mvp/src/config.py`: +`SHADOW_MODE: bool = False`
  - `mvp/src/permissions.py`: NUEVO (120 líneas) — matriz 6×6 roles × change types
- **Impacto**: Config base para shadow mode + gobernanza de permisos

### Commit `02673a4` — "feat(mvp): shadow mode + permissions matrix + shadow metrics"
- **Archivos**:
  - `mvp/run_discovery.py`: `--shadow` CLI, `Shadow_Draft` status, output dir `shadow_<seed>/`
  - `mvp/evaluate.py`: `compute_shadow_metrics()`, `evaluate_shadow()`, `--shadow` CLI, esquema `mvp.shadow.v1`
  - `mvp/src/permissions.py`: (ya existía, sin cambios)
  - `mvp/src/config.py`: (ya existía, sin cambios)

---

## 3. Cambios en Dataset Sintético (mvp/src/synthetic.py)

### Expansión de 36 → 52 items, 7 → 10 categorías

| Categoría | Antes | Ahora | Descripción |
|---|---|---|---|
| `clear_match` | 10 | 10 | Coincidencia exacta catálogo-evidencia |
| `divergent_alias` | 4 | 4 | Alias técnico vs nombre legal |
| `multi_app_contract` | 4 | 4 | Un TDR cubre múltiples apps |
| `orphan_repo` | 4 | 4 | Repo sin app en catálogo (Shadow IT) |
| `orphan_contract` | 4 | 4 | Contrato sin repo (legacy) |
| `conflict` | 4 | 4 | Repo empata entre apps candidatas |
| `noise` | 6 | 6 | Typos, abreviaturas, proveedor repetido |
| **`near_identical_names`** | 0 | **8** | Apps con nombres casi idénticos (caso discordante del feedback profesor) |
| **`contradictory_sources`** | 0 | **4** | Mismo activo con info contradictoria en fuentes |
| **`asset_no_repo_access`** | 0 | **4** | Activos en catálogo sin acceso a repositorio |

**Total**: 36 → 52 items | 7 → 10 categorías

### Archivos afectados
- `mvp/src/synthetic.py`: +150 líneas (nuevas constantes `NEAR_IDENTICAL`, `CONTRADICTORY_SOURCES`, `ASSET_NO_REPO`, lógica de generación)
- `mvp/datasets/sintetico/`: Regenerado con `seed=42`
- `mvp/tests/test_synthetic.py`: Test `test_catalog_has_about_thirty_applications` → `test_catalog_has_enough_applications` (rango 36-48)
- `mvp/tests/test_evaluate.py`: Test `test_confusion_matrix_totals_match_label_counts` → cuenta dinámica desde `labels["items"]`

---

## 4. Cambios en Pipeline MVP

### run_discovery.py
- Nuevo parámetro `shadow: bool = False` en `run_pipeline()`
- CLI: `--shadow` activa modo sombra
- Output dir: `mvp/output/shadow/` (o `shadow_<seed>/` si se pasa seed)
- Todas las hipótesis reciben `status = "Shadow_Draft"`

### evaluate.py
- Nueva función `compute_shadow_metrics(labels, predictions, shadow_items)` → `{"shadow_n", "shadow_metrics"}`
- Nueva función `evaluate_shadow(dataset_dir, shadow_items, ...)` para evaluación completa
- CLI: `--shadow` agrega métricas de sombra al reporte
- Esquema extendido: `mvp.shadow.v1`

### config.py
- `SHADOW_MODE: bool = False` (default seguro)

### permissions.py (NUEVO)
```python
ROLES = ("arquitecto", "administrador", "analista_datos", "gestor_cambio", "revisor_normativo", "observador_ia")
CHANGE_TYPES = ("identity_change", "critical_change", "routine_change", "publication", "reversal", "shadow_draft")
PERMISSIONS: Dict[str, Dict[str, Set[str]]]  # matriz completa
```
- `can(change_type, role, perm)` — consulta permisos
- `get_permissions(change_type, role)` — obtiene permisos efectivos
- `roles_for(change_type)` — roles con permiso > read
- `__main__` imprime matriz formateada

---

## 5. Actualizaciones de Documentación

### docs/arquitectura/ia-agentes.md
- ✅ Sección **Modo Sombra (Shadow_Draft)** — operación, aislamiento, esquema
- ✅ Sección **Matriz de permisos por tipo de cambio y rol** — tabla 6×6 completa
- ✅ Actualizada **Calibración del score de confianza** — 52 items, 10 categorías
- ✅ Nueva subsección **Nuevas categorías sintéticas** — detalle de 3 nuevas
- ✅ Resultados del piloto actualizados

### docs/arquitectura/modelo-datos.md
- ✅ Atributo **Shadow_Draft** en "Atributos estándar verificados"
- ✅ Atributo **Permissions Matrix** referenciando `mvp/src/permissions.py`
- ✅ Atributo **Fact Sheet tipo `Shadow_Draft`** — exclusión de colas y métricas
- ✅ Corrección en tabla de relaciones: `Business Product → Application` agrega `Serving` como alternativa validada

### mvp/README.md
- ✅ Sección **10. Modo Sombra (Shadow_Draft)** — CLI, comportamiento, uso
- ✅ Sección **11. Matriz de Permisos** — ejemplos de código

### deploy/README.md
- ✅ Sección **Desarrollo local con `uv`** — instalación, tests, generación dataset, pipeline, shadow, API, evaluación
- ✅ Sección **Dockerfile y Cloud Run** — usa `uv sync --frozen`
- ✅ Tabla **Variables de entorno relevantes** — `SHADOW_MODE`, `REVIEW_THRESHOLD`, `MIN_LINK_SCORE`, `AMBIGUITY_MARGIN`, `PORT`

---

## 6. Verificación de Calidad

| Check | Comando | Resultado |
|---|---|---|
| Tests MVP | `cd mvp && uv run --with pytest pytest tests/ -q` | ✅ 103 passed, 17 subtests |
| Sintaxis Python | `python3 -c "import ast; ast.parse(...)"` | ✅ OK (run_discovery, evaluate, synthetic) |
| Diagramas | `cd website && npm run diagrams:check` | ✅ 15 diagramas al día |
| Pipeline shadow | `uv run python run_discovery.py --shadow ...` | ✅ Output en `output/shadow/` |
| Evaluación shadow | `uv run python evaluate.py --split both --shadow` | ✅ Reporte con métricas shadow |

---

## 7. Evaluación del Pipeline (Dataset Expandido)

```
--- Partición: all (n=52) ---
Clase         Precisión    Recall        F1   Soporte
-----------------------------------------------------
linked           0.9630    0.7222    0.8254        36
multi_app        0.3333    1.0000    0.5000         4
orphan           0.8571    0.7500    0.8000         8
conflict         0.6667    1.0000    0.8000         4
-----------------------------------------------------
Macro            0.7050    0.8681    0.7313          
Micro            0.7692    0.7692    0.7692          
Exactitud (micro): 0.7692
Exactitud de app_ids: 0.9333 (28/30)
```

---

## 8. Archivos Recuperados/Regenerados

| Archivo | Estado | Origen |
|---|---|---|
| `mvp/src/config.py` | ✅ Commit 6041c49 | Memoria |
| `mvp/src/permissions.py` | ✅ Commit 6041c49 | Memoria (nuevo) |
| `mvp/run_discovery.py` | ✅ Commit 02673a4 | Memoria |
| `mvp/evaluate.py` | ✅ Commit 02673a4 | Memoria |
| `mvp/src/synthetic.py` | ✅ Modificado | Memoria + expansión |
| `mvp/datasets/sintetico/` | ✅ Regenerado | `seed=42` |
| `docs/arquitectura/ia-agentes.md` | ✅ Actualizado | Memoria + nueva doc |
| `docs/arquitectura/modelo-datos.md` | ✅ Actualizado | Memoria + nueva doc |
| `mvp/README.md` | ✅ Actualizado | Memoria + nueva doc |
| `deploy/README.md` | ✅ Actualizado | Memoria + uv docs |
| `traceability.md` | ✅ NUEVO | Este documento |
| `context-summary.md` | ✅ NUEVO | Pendiente |

---

## 9. Pendientes / Próximos Pasos

| Tarea | Prioridad | Comentario |
|---|---|---|
| `context-summary.md` | Alta | Resumen de contexto para siguiente sesión |
| `feedback-extracted.txt` | Media | Extraer feedback del documento original |
| `feedback-profesor.docx` | Baja | Requiere crear desde contenido conocido |
| `infra/gcp/terraform.tfvars` | Alta | Recrear local (gitignored, typo previo `teraform`) |
| Presentación láminas 6/9 (`odd/tasks/.deck/build-deck.js`) | Media | Verificar y corregir |
| `npm run build` en website | Alta | Verificar build completo |
| Push a GitHub (`git push origin main`) | Alta | Sincronizar 2 commits locales |

---

## 10. Lecciones Aprendidas

1. **Nunca spawnear agentes destructivos sin confirmación explícita** — Regla añadida a CLAUDE.md
2. **Commits frecuentes + push frecuente** — Minimiza ventana de pérdida
3. **Memoria de trabajo (conversación) permite reconstrucción** — Documentar decisiones clave en tiempo real
4. **Dataset sintético determinista** — `seed=42` permite regeneración exacta
5. **Shadow mode + permissions matrix** — Fundamental para madurez del MVP antes de producción