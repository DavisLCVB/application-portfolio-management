#!/usr/bin/env python3
"""
Matriz de permisos por rol y tipo de cambio (APM).

Este módulo define qué roles pueden leer, proponer borradores, publicar, reversar
cambios y participar en modo sombra (shadow mode) para cada tipo de cambio:
- identity_change: fusión/split de identidades
- critical_change: cambios que afectan arquitectura o contratos críticos
- routine_change: cambios de bajo riesgo (metadata, etiquetas)
- publication: paso a catálogo maestro / publicación
- reversal: reversión de un cambio ya publicado
- shadow_draft: participación en shadow mode (sin efecto en catálogo maestro)

La política es parte del gobierno de datos y se documenta también en `docs/arquitectura/ia-agentes.md`.
"""

from __future__ import annotations

from typing import Dict, List

ROLES: List[str] = [
    "arquitecto",
    "administrador",
    "analista_datos",
    "gestor_cambio",
    "revisor_normativo",
    "observador_ia",
]

CHANGE_TYPES: List[str] = [
    "identity_change",
    "critical_change",
    "routine_change",
    "publication",
    "reversal",
    "shadow_draft",
]

# Matriz[change_type][role] = lista de permisos concedidos
PERMISSIONS: Dict[str, Dict[str, List[str]]] = {
    change_type: {role: [] for role in ROLES}
    for change_type in CHANGE_TYPES
}

def _grant(change_type: str, role: str, perm: str) -> None:
    PERMISSIONS[change_type][role].append(perm)

# Base: lectura para todos los roles en todos los cambios
for change_type in CHANGE_TYPES:
    for role in ROLES:
        _grant(change_type, role, "read")

# identity_change
for role in ("arquitecto", "administrador"):
    _grant("identity_change", role, "propose")
    _grant("identity_change", role, "publish")
    _grant("identity_change", role, "revert")
for role in ("analista_datos", "gestor_cambio"):
    _grant("identity_change", role, "propose")
_grant("identity_change", "revisor_normativo", "review")

# critical_change
for role in ("arquitecto", "administrador"):
    _grant("critical_change", role, "propose")
    _grant("critical_change", role, "publish")
    _grant("critical_change", role, "revert")
for role in ("analista_datos", "gestor_cambio", "revisor_normativo"):
    _grant("critical_change", role, "propose")
    _grant("critical_change", role, "review")

# routine_change
for role in ("arquitecto", "administrador", "analista_datos", "gestor_cambio"):
    _grant("routine_change", role, "propose")
    _grant("routine_change", role, "publish")
    _grant("routine_change", role, "revert")

# publication
for role in ("arquitecto", "administrador"):
    _grant("publication", role, "propose")
    _grant("publication", role, "publish")
    _grant("publication", role, "revert")
for role in ("analista_datos", "gestor_cambio", "revisor_normativo"):
    _grant("publication", role, "propose")
    _grant("publication", role, "review")

# reversal
for role in ("arquitecto", "administrador"):
    _grant("reversal", role, "propose")
    _grant("reversal", role, "publish")
    _grant("reversal", role, "revert")
for role in ("analista_datos", "gestor_cambio", "revisor_normativo"):
    _grant("reversal", role, "propose")
    _grant("reversal", role, "review")

# shadow_draft
for role in ROLES:
    _grant("shadow_draft", role, "propose")
    _grant("shadow_draft", role, "review")
for role in ("arquitecto", "administrador"):
    _grant("shadow_draft", role, "publish")
    _grant("shadow_draft", role, "revert")

def can(change_type: str, role: str, perm: str) -> bool:
    """Retorna True si el rol tiene el permiso requerido para el cambio."""
    return perm in PERMISSIONS.get(change_type, {}).get(role, [])

def get_permissions(change_type: str, role: str) -> List[str]:
    """Lista de permisos concedidos para (change_type, role)."""
    return list(PERMISSIONS.get(change_type, {}).get(role, []))

def roles_for(change_type: str) -> List[str]:
    """Roles que tienen algún permiso en el cambio dado."""
    return [role for role in ROLES if PERMISSIONS.get(change_type, {}).get(role)]

if __name__ == "__main__":
    for ct in CHANGE_TYPES:
        print(f"\n=== {ct} ===")
        for role in ROLES:
            perms = get_permissions(ct, role)
            if perms:
                print(f"  {role}: {', '.join(perms)}")