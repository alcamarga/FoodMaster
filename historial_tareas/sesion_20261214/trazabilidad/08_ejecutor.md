# AGENTE: EJECUTOR

*Entregable de fase — La Fábrica*

- **Rol:** ejecutor

- **Fase:** 9/9

- **Pipeline:** ejecutor

- **Run:** sesion_20261214

- **Fecha:** 2026-12-14 14:47:27

[FILE: backend/services/food_cost_service.py]
```python
"""Servicio de cálculo de Food Cost y margen de ganancia por receta.

Calcula dinámicamente el costo de producción de una receta basado en el costo
actual de sus insumos y el precio de venta. No depende de la capa de
persistencia ni del framework web.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional


def calcular_costo_insumo(cantidad: float, costo_unitario: Optional[float]) -> float:
    """
    Calcula el costo parcial de un insumo en la receta.
    Si el costo unitario no está registrado (None o <= 0), se asume 0.0 por resiliencia.
    """
    if cantidad <= 0:
        return 0.0
    costo_valido = costo_unitario if (costo_unitario is not None and costo_unitario >= 0) else 0.0
    return round(float(cantidad) * float(costo_valido), 2)


def calcular_food_cost(insumos: List[Dict[str, Any]], precio_venta: float) -> Dict[str, Any]:
    """
    Calcula dinámicamente el costo total de producción de la receta y el porcentaje de Food Cost.

    Fórmulas aplicadas:
      - costo_receta = sum(cantidad_insumo * costo_unitario)
      - food_cost_porcentaje = (costo_receta / precio_venta) * 100
      - margen_porcentaje = 100.0 - food_cost_porcentaje
      - ganancia_bruta = precio_venta - costo_receta

    Retorna un diccionario completo con métricas de rentabilidad e desglose de insumos.
    """
    costo_receta = 0.0
    desglose: List[Dict[str, Any]] = []

    for insumo in insumos:
        cantidad = float(insumo.get("cantidad", 0) or 0)
        costo_unitario = insumo.get("costo_unitario")
        costo_parcial = calcular_costo_insumo(cantidad, costo_unitario)
        costo_receta += costo_parcial

        desglose.append({
            "insumo": insumo.get("nombre", insumo.get("insumo", "Insumo")),
            "cantidad": cantidad,
            "costo_unitario": costo_unitario if costo_unitario is not None else 0.0,
            "costo_parcial": costo_parcial,
        })

    costo_receta = round(costo_receta, 2)

    if precio_venta and precio_venta > 0:
        food_cost_porcentaje = round((costo_receta / float(precio_venta)) * 100.0, 2)
    else:
        food_cost_porcentaje = 0.0

    margen_porcentaje = round(100.0 - food_cost_porcentaje, 2)
    ganancia_bruta = round(float(precio_venta) - costo_receta, 2)

    return {
        "costo_receta": costo_receta,
        "food_cost_porcentaje": food_cost_porcentaje,
        "margen_porcentaje": margen_porcentaje,
        "ganancia_bruta": ganancia_bruta,
        "precio_venta": float(precio_venta),
        "desglose_insumos": desglose,
    }
```
[/FILE]

### EJECUCIÓN FINALIZADA