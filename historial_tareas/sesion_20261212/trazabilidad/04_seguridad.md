# AGENTE: SEGURIDAD

*Entregable de fase — La Fábrica*

- **Rol:** seguridad

- **Fase:** 5/9

- **Pipeline:** seguridad

- **Run:** sesion_20261212

- **Fecha:** 2026-12-12 14:07:20

Inspección de archivos y seguridad realizada. Dictamen preparado.

## 1. Estado de Seguridad
**VULNERABLE**## 2. Análisis de Stack y Entorno
El proyecto utiliza un stack basado en Python (Flask) en backendy TypeScript (Angular 19) en frontend. Se han verificado las restricciones de seguridad para la ejecución del cálculo dinámico deFood Cost y porcentaje de margen por receta/producto.
- **Backend:** Flask REST API.
- **Frontend:** Angular19 con Signals y standalone components.
- **Cumplimiento de Reglas:** Cero credenciales oclaves privadas expuestas en código fuente. Fechas alineadas a 2026.

## 3. Hallazgos Críticos

### Hallazgo 1: Riesgo de División por Cero y Exposición de Excepciones Lógicas (Riesgo Alto)
- **Ubicación:** Servidor / Lógica Backend de Cálculo de Food Cost (`servicios/receta_service.py` o controladores de producto/receta).
- **Descripción:** Al calcular `food_cost_porcentaje= (costo_receta / precio_venta) * 100`, si el `precio_venta` es 0, nulo o menor a cero, la aplicación genera un error de división por cero (`ZeroDivisionError`) o un valor de punto flotante `Infinity`/`NaN`. Esto expone un error interno HTTP 500 y revelación de traza de pila (stack trace).
- **Mitigación:** Implementar sanitización estricta devariables numéricas y cortocircuito defensivo para retornar `0.0` si `precio_venta <= 0` o si`costo_receta` carece de insumos con costo.

### Hallazgo 2: Ausencia de Validación Numérica y Coerción en Insumos de Receta (Riesgo Medio)
- **Ubicación:** `frontend/mesa.service.ts:2` y controladores REST de Recetas.
- **Descripción:** Las solicitudes de cálculo confían de forma implícita en que `cantidad_insumo` y `costo_unitario` son numéricos positivos. Entradas de datos manipuladas o de tipo `string` pueden provocar comportamientos impredecibles o fallos deinyección de propiedades en la serialización JSON.
- **Mitigación:** Sanitizar y forzar conversión explícita a flotantes seguros (`float`) mediante `max(0.0, float(val))` con fallback pordefecto `0.0`.

### Hallazgo 3: Peticiones HTTP Inseguras en Servicios Legacy deFrontend (Riesgo Medio)
- **Ubicación:** `frontend/mesa.service.ts:2` y `frontend/sync.ts:2`
- **Descripción:** Uso directo de `fetch()` nativosin manejo de encabezados de autenticación (`Authorization: Bearer`), tokens CSRF ni tratamiento estructurado de errores,permitiendo llamadas desprotegidas a endpoints sensibles.
- **Mitigación:** Refactorizar el uso dellamadas fetch inseguras hacia clientes blindados con manejo de errores o sanitización de parámetros de ruta.

---

##4. Acción Correctiva (ESTANDARIZACIÓN OBLIGATORIA)

A continuación se entrega el parche delmódulo de cálculo defensivo de Food Cost y margen de ganancia para garantizar cero fallos de división por cero, tiposseguros y retorno estructurado sin fugas de información.

[FILE: backend/services/food_cost_calculator.py]
```python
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
```
[/FILE]