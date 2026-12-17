# FoodMaster - servicios/costos_service.py
# © 2026 FoodMaster. Todos los derechos reservados.
# Servicio de cálculo de costos y rentabilidad para recetas de cocina.

from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List


class CostosService:
    """Servicio de cálculo de costos y rentabilidad para recetas de cocina."""

    @staticmethod
    def calcular_costo_receta(insumos_receta: List[Dict[str, Any]]) -> float:
        """Suma el costo total de producción de un plato.

        Fórmula: costo_receta = sum(cantidad_insumo * costo_unitario)

        :param insumos_receta: Lista de diccionarios con 'cantidad' y 'costo_unitario'.
        :return: Costo total redondeado a 2 decimales.
        """
        if not isinstance(insumos_receta, list):
            raise TypeError("insumos_receta debe ser una lista de diccionarios")

        total = Decimal('0.00')

        for insumo in insumos_receta:
            if not isinstance(insumo, dict):
                continue
            cantidad = Decimal(str(insumo.get('cantidad', 0)))
            costo_unitario = Decimal(str(insumo.get('costo_unitario', 0.0)))
            total += cantidad * costo_unitario

        return float(total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    @staticmethod
    def calcular_porcentaje_food_cost(costo_total: float, precio_venta: float) -> float:
        """Calcula el porcentaje de food cost sobre el precio de venta.

        Fórmula: food_cost % = (costo_total / precio_venta) * 100

        :param costo_total: Costo total de producción del plato.
        :param precio_venta: Precio de venta al público.
        :return: Porcentaje redondeado a 2 decimales. Retorna 0.0 si precio_venta <= 0.
        """
        if precio_venta <= 0:
            return 0.0

        porcentaje = (Decimal(str(costo_total)) / Decimal(str(precio_venta))) * Decimal('100')
        return float(porcentaje.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    @staticmethod
    def procesar_rentabilidad_producto(
        insumos_receta: List[Dict[str, Any]],
        precio_venta: float
    ) -> Dict[str, Any]:
        """Procesa la rentabilidad completa de un producto.

        Combina el cálculo de costo de receta, porcentaje de food cost y
        margen de utilidad en un único resultado estructurado.

        :param insumos_receta: Lista de insumos con cantidad y costo unitario.
        :param precio_venta: Precio de venta del producto.
        :return: Diccionario con costo_total, food_cost_porcentaje, margen_utilidad y estado_rentabilidad.
        """
        if not isinstance(insumos_receta, list):
            raise TypeError("insumos_receta debe ser una lista de diccionarios")

        costo_total = CostosService.calcular_costo_receta(insumos_receta)
        food_cost_porcentaje = CostosService.calcular_porcentaje_food_cost(costo_total, precio_venta)
        margen_utilidad = precio_venta - costo_total

        if precio_venta > 0:
            margen_porcentaje = (Decimal(str(margen_utilidad)) / Decimal(str(precio_venta))) * Decimal('100')
            margen_porcentaje = float(margen_porcentaje.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        else:
            margen_porcentaje = 0.0

        if food_cost_porcentaje <= 30:
            estado_rentabilidad = 'rentable'
        elif food_cost_porcentaje <= 35:
            estado_rentabilidad = 'atención'
        else:
            estado_rentabilidad = 'no rentable'

        return {
            'costo_total': costo_total,
            'food_cost_porcentaje': food_cost_porcentaje,
            'margen_utilidad': round(margen_utilidad, 2),
            'margen_porcentaje': margen_porcentaje,
            'estado_rentabilidad': estado_rentabilidad
        }