"""Servicio de cálculo de costo de receta y porcentaje Food Cost.

Encapsula la lógica de negocio para determinar el costo de producción de una
receta a partir del costo actual de sus insumos y el porcentaje de Food Cost
sobre el precio de venta. No depende de la capa de persistencia ni del
framework web, por lo puede reutilizarse desde rutas Flask, scripts o tests.
"""

from __future__ import annotations

from typing import Iterable, Mapping


def _coerce_float(valor, default: float = 0.0) -> float:
    """Convierte un valor a float; devuelve default si no es convertible."""
    if valor is None:
        return default
    try:
        return float(valor)
    except (TypeError, ValueError):
        return default


def obtener_costo_unitario(insumo: Mapping) -> float:
    """Devuelve el costo unitario de un insumo o 0.0 si no está registrado.

    Cumple la restricción del contrato: usar 0.0 cuando un insumo no posee
    costo unitario registrado.
    """
    return _coerce_float(insumo.get("costo_unitario"), 0.0)


def calcular_costo_receta(insumos: Iterable[Mapping]) -> float:
    """Calcula costo_receta = sum(cantidad_insumo * costo_unitario).

    Args:
        insumos: iterable de mapeos que contienen al menos las claves
            ``cantidad`` y ``costo_unitario``.

    Returns:
        Costo total de producción redondeado a dos decimales.
    """
    total = 0.0
    for insumo in insumos:
        cantidad = _coerce_float(insumo.get("cantidad"), 0.0)
        costo_unitario = obtener_costo_unitario(insumo)
        total += cantidad * costo_unitario
    return round(total, 2)


def calcular_food_cost_porcentaje(costo_receta: float, precio_venta: float) -> float:
    """Calcula food_cost_porcentaje = (costo_receta / precio_venta) * 100.

    Si el precio de venta es cero, negativo o no es numérico, devuelve 0.0
    para evitar divisiones inválidas y mantener compatibilidad con recetas
    existentes sin precio definido.
    """
    costo = _coerce_float(costo_receta, 0.0)
    precio = _coerce_float(precio_venta, 0.0)
    if precio <= 0:
        return 0.0
    return round((costo / precio) * 100, 2)


def enriquecer_producto_con_costo(producto: Mapping) -> dict:
    """Copia un producto y le agrega costo_receta y food_cost_porcentaje.

    Los campos calculados se exponen en el endpoint REST del producto/receta
    para que el frontend Angular los consuma con Signals.
    """
    resultado = dict(producto)
    insumos = producto.get("insumos") or []
    precio_venta = producto.get("precio_venta", 0)
    costo_receta = calcular_costo_receta(insumos)
    resultado["costo_receta"] = costo_receta
    resultado["food_cost_porcentaje"] = calcular_food_cost_porcentaje(
        costo_receta, precio_venta
    )
    return resultado


def enriquecer_lista_productos(productos: Iterable[Mapping]) -> list[dict]:
    """Aplica el enriquecimiento de costo a una lista de productos/recetas."""
    return [enriquecer_producto_con_costo(p) for p in productos]