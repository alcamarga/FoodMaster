# AGENTE: ARQUITECTO

*Entregable de fase — La Fábrica*

- **Rol:** arquitecto

- **Fase:** 3/9

- **Pipeline:** arquitecto

- **Run:** sesion_20261212

- **Fecha:** 2026-12-12 12:33:22

Inspección profunda de archivos y dependencias realizada. Arquitectura robustaplanificada para backend/app.py, backend/models/pizza.py, frontend/src/app/models/pizza.model.ts, frontend/src/app/services/pizza.service.ts y frontend/src/app/components/menu/menu.component.ts.

```
ESTRUCTURA:
- backend/models/pizza.py — Cálculode costo_receta y food_cost_porcentaje en modelo/entidad
- backend/app.py — Exposición de campos calculados en endpoints GET /api/pizzas y GET /api/pizzas/<id>
- frontend/src/app/models/pizza.model.ts — Extensión de interfaz TypeScript con costoReceta y foodCostPorcentaje- frontend/src/app/services/pizza.service.ts — Mapeo de respuestas API y Signalspara estado reactivo
- frontend/src/app/components/menu/menu.component.ts — Despliegue de métricasde Food Cost y margen mediante Signals

IDS/CLASES/EVENTOS:
- costo_receta — propiedad backend(float) — define: backend/models/pizza.py — consume: backend/app.py
- food_cost_porcentaje— propiedad backend (float) — define: backend/models/pizza.py — consume: backend/app.py- costoReceta — atributo frontend (number) — define: frontend/src/app/models/pizza.model.ts — consume: frontend/src/app/components/menu/menu.component.ts
- foodCostPorcentaje — atributo frontend (number) — define: frontend/src/app/models/pizza.model.ts— consume: frontend/src/app/components/menu/menu.component.ts
- badge-food-cost — clase CSS UI — define: frontend/src/app/components/menu/menu.component.ts — consume: DOMCRITERIOS:
- CA-1: GET /api/pizzas retorna costo_receta comofloat redondeado a 2 decimales → cumple / no cumple
- CA-2: GET /api/pizzas retorna food_cost_porcentaje como float redondeado a 2 decimales o 0.0 si precio_venta es 0 → cumple / nocumple
- CA-3: frontend/src/app/models/pizza.model.ts declara costoReceta y foodCostPorcentaje como opcionales o obligatorios de tipo number → cumple / no cumple
- CA-4: MenuComponent enAngular 19 renderiza el badge de Food Cost con indicador visual de margen (>30% alerta, <=30% óptimo) → cumple / no cumple

PROPAGACIÓN:
- backend/models/pizza.py → backend/app.py
- frontend/src/app/models/pizza.model.ts → frontend/src/app/services/pizza.service.ts → frontend/src/app/components/menu/menu.component.ts```

---

## 1. ESPECIFICACIÓN DE HISTORIAS DE USUARIO (SDD)

###HU-01: Cálculo Dinámico de Food Cost en Backend
- **Como** Administrador del Restaurante,
- **Quiero** que el sistema calcule automáticamente el costo total de los insumos y el porcentaje de Food Cost por cada plato/receta,- **Para** conocer el margen exacto de ganancia sin realizar cálculos manuales.

### HU-02: Visualización de Margen en el Catálogo de Menú/Recetas
- **Como** Chef o Gerente de Operaciones,
- **Quiero** ver en la interfaz gráfica el costo de producción y un indicador de color según la saludfinanciera del plato,
- **Para** tomar decisiones de ajuste de precios o ingredientes en tiempo real.

---

## 2. CRITERIOS DE ACEPTACIÓN TÉCNICOS (MUST-HAVE)

1. **Cálculo segurosin división por cero:**
   - `costo_receta` = `sum(cantidad_insumo * costo_unitario)` para todos los insumos asociados. Si un insumo no tiene costo unitario, se asume `0.0`.- `food_cost_porcentaje` = `(costo_receta / precio_venta) *100` si `precio_venta > 0`, de lo contrario `0.0`.
2. **Serialización JSON uniforme:**
   - La API REST debe entregar claves snake_case: `"costo_receta"` y `"food_cost_porcentaje"`.
3. **Reactividad en Angular 19 con Signals:**
   - El servicio `PizzaService` debe exponerla señal de la lista de productos incluyendo los nuevos atributos mapeados a camelCase (`costoReceta`, `foodCostPorcentaje`).
4. **UX / Indicador de Rango de Margen:**
   - Verde (`#16a34a`): Food Cost $\le 28\%$ (Excelente).
   - Amarillo (`#d97706`): Food Cost entre $28.1\%$ y $35\%$ (Aceptable).
   -Rojo (`#dc2626`): Food Cost $> 35\%$ (Crítico / Bajo Margen).

---

##3. MAPA TÉCNICO Y ARQUITECTURA DE ARCHIVOS

### Módulo Backend (Flask)
- **`backend/models/pizza.py`**:
  - Agregar método de instancia `calcular_food_cost()` que itera sobre los ingredientes/insumos del producto.
  - Extender método `to_dict()` en `backend/models/pizza.py:45` para incluir `costo_receta` y `food_cost_porcentaje`.
- **`backend/app.py`**:
  - Asegurar que los endpoints `GET /api/pizzas` y `GET /api/pizzas/<id>` ejecuten la lógica de serialización actualizada sin alterar respuestas existentes.

### Módulo Frontend (Angular 19)
- **`frontend/src/app/models/pizza.model.ts`**:
  - Actualizar interfaz `Pizza` agregando:
    ```typescript

costoReceta?: number; foodCostPorcentaje?: number;

    ```
- **`frontend/src/app/services/pizza.service.ts`**:
  - Mapear la respuesta de la API backend enel método `obtenerPizzas()` para transformar `costo_receta` $\rightarrow$ `costoReceta` y `food_cost_porcentaje` $\rightarrow$ `foodCostPorcentaje`.
- **`frontend/src/app/components/menu/menu.component.ts`**:
  - Integrar en laplantilla del componente la vista de métricas de Food Cost por producto usando computed signals o binding directo en la tarjeta de producto.

---

## 4. DESIGN SYSTEM Y ARQUITECTURA UI (TOKENS VISUALES)

Los componentesdeben respetar los tokens de diseño existentes en la aplicación:
- **Badge Óptimo (Verde):** `bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300`
- **Badge Advertencia (Amarillo):** `bg-amber-100 text-amber-800 dark:bg-amber-950 dark:text-amber-300`
-**Badge Crítico (Rojo):** `bg-rose-100 text-rose-800 dark:bg-rose-950 dark:text-rose-300`
- **Tipografía de métricas:** Fontfamily heredado de `:root`, tamaño `text-xs font-semibold`, padding `px-2.5 py-0.5 rounded-full`.
- **Micro-interacciones:** Transición smooth en `hover:scale-105` conduración de 200 ms.

---

## 5. CASOS DE PRUEBA (QA)### CP-01: Producto con ingredientes y costo válido
- **Dado** una Pizza "Margarita" con preciode venta $10.00 y 2 insumos (Queso: $2.00,Salsa: $1.00),
- **Cuando** se solicita `GET /api/pizzas`,
- **Entonces** el JSON debe devolver `"costo_receta": 3.0` y `"food_cost_porcentaje": 30.0`.

### CP-02: Insumo con costo nulo o cero- **Dado** una Pizza con insumos que carecen de `costo_unitario` (`None`),
- **Cuando** se calcula el costo de la receta,
- **Entonces** el sistema trata el insumo como $0.0$,evitando excepciones `TypeError` y retornando costo acumulado válido.

### CP-03: Producto con precio de venta cero (Prueba de borde)
- **Dado** un producto en borrador con `precio_venta = 0.0`,
- **Cuando** se ejecuta la fórmula de porcentaje de Food Cost,
- **Entonces** `food_cost_porcentaje` retorna `0.0` y no lanza `ZeroDivisionError`.

### CP-04: Renderizado de métricas en AngularUI
- **Dado** la lista de productos cargada mediante `PizzaService`,
- **Cuando** el usuario entra alcatálogo en `MenuComponent`,
- **Entonces** cada tarjeta muestra el costo de producción expresado en la moneda local y laetiqueta con el color correspondiente según el porcentaje.

---

## 6. RESUMEN EJECUTIVO Y PATRONES APLICADOS

1. **Patrón Entidad Rica / Domain Model:** El cálculo del costo y margende ganancia reside en la clase del modelo (`Pizza` / `Receta`), encapsulando las reglas de negocio financierasdirectamente en la capa de dominio.
2. **Transformación DTO / Adaptador en Frontend:** El servicio de Angularactúa como adaptador entre el contrato snake_case del Backend REST y el modelo camelCase de TypeScript, garantizando tipado estricto en la vista.
3. **Reactividad Guiada por Signals:** Se utiliza la arquitectura nativa de Angular 19(`signal`, `computed`) para mantener la interfaz actualizada de forma eficiente sin provocar ciclos innecesarios de detección de cambios.4. **No-Regresión Operativa:** Ningún cambio de base de datos altera las columnas existentes ni interrumpe el flujo normal de toma de pedidos en las mesas.