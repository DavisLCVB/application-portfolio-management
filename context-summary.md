# Contexto de Sesión — APM MVP

## Estado del Repositorio

- **Ruta**: `/home/davis/Dev/application-portfolio-management`
- **Base**: GitHub `origin/main` @ `16bb490` (62 commits, clean tree)
- **Locales ahead**: 2 commits (`6041c49`, `02673a4`)
- **Estado**: main ahead 2 de origin/main, sin cambios sin commitear

## Funcionalidades Implementadas (MVP)

### Pipeline Multi-Agente (mvp/)
- **Agente 1**: Code-to-Catalog — parsing de pom.xml/package.json/Dockerfile
- **Agente 2**: Dark Data Miner — extracción de TDRs/contratos con OCR + NLP
- **Agente 3**: Reconciliador Semántico — Entity Resolution N:M con scoring heurístico
- **Agente 4**: Micro-Nudge — preguntas de 1 clic al equipo técnico

### Modo Sombra (Shadow_Draft)
- `--shadow` flag en `run_discovery.py` y `evaluate.py`
- Estado `Shadow_Draft` para hipótesis (no publicadas)
- Output en `mvp/output/shadow_<seed>/`
- Esquema `mvp.shadow.v1` para evaluación

### Matriz de Permisos (mvp/src/permissions.py)
- 6 roles × 6 tipos de cambio
- `read` base para todos; `write`/`approve` selectivo por rol y cambio
- `can()`, `get_permissions()`, `roles_for()` API

### Dataset Sintético (mvp/datasets/sintetico/)
- 52 items, 10 categorías, `seed=42`, `CALIBRATION_RATIO=0.7`
- Categorías nuevas: `near_identical_names`, `contradictory_sources`, `asset_no_repo_access`

## Configuración Clave

| Variable | Default | Archivo |
|---|---|---|
| `SHADOW_MODE` | `false` | `mvp/src/config.py` |
| `REVIEW_THRESHOLD` | `0.85` | `mvp/src/config.py` |
| `MIN_LINK_SCORE` | `0.50` | `mvp/src/config.py` |
| `AMBIGUITY_MARGIN` | `0.05` | `mvp/src/config.py` |

## Comando de Verificación

```bash
cd mvp
uv run --with pytest pytest tests/ -q
cd ../website && npm run diagrams:check
```

## Lecciones de Seguridad

- **NUNCA spawnear agentes que eliminen archivos sin confirmación explícita del usuario**
- Todo commit importante debe incluirse en `traceability.md`
- Los 7 commits no pusheados se perdieron al eliminar el workspace entero
