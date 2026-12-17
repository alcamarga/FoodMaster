# © 2026 FoodMaster - Módulo de Cálculo Seguro de Food Cost# Implementación blindada contra división por cero e inyección de datos no numéricos.

from typing import Dict,List, Any, Union


def calcular_food_cost_receta(
    insumos: List[Dict[str, Any]], 
    precio_venta: Union[int, float]
) -> Dict[str, float]:"""
    Calcula el costo total de producción (Food Cost) y el porcentaje correspondiente.
    
    Reglas de Seguridad e Integridad:
    - Retorna 0.0 si el insumo no posee costo_unitario o cantidad válida.
    - Evita ZeroDivisionError y NaN si precio_venta <= 0.- Garantiza salida redondeada a 2 decimales para precisión monetaria.
    """
    costo_total_receta: float = 0.0

    if isinstance(insumos, list):
        for insumo in insumos:
            if not isinstance(insumo, dict):
                continue
            
            try:
                cantidad = float(insumo.get('cantidad_insumo', 0.0) or 0.0)costo_unitario = float(insumo.get('costo_unitario', 0.0) or 0.0)
            except (ValueError, TypeError):
                cantidad = 0.0costo_unitario = 0.0

            # Garantizar únicamente valores no negativos
            cantidad_segura = max(0.0, cantidad)
            costo_seguro = max(0.0,costo_unitario)

            costo_total_receta += cantidad_segura * costo_seguro# Validación defensiva contra división por cero y precios no válidos
    try:
        precio_venta_seguro = float(precio_venta or 0.0)
    except (ValueError, TypeError):precio_venta_seguro = 0.0

    if precio_venta_seguro > 0.0:food_cost_porcentaje = (costo_total_receta / precio_venta_seguro) * 100.0
    else:
        food_cost_porcentaje = 0.0

    #Margen de ganancia calculado defensivamente
    porcentaje_margen = max(0.0, 100.0- food_cost_porcentaje) if precio_venta_seguro > 0.0 else 0.0return {
        "costo_receta": round(costo_total_receta, 2),
        "precio_venta": round(precio_venta_seguro, 2),
        "food_cost_porcentaje": round(food_cost_porcentaje, 2),
        "porcentaje_margen": round(porcentaje_margen, 2)
    }