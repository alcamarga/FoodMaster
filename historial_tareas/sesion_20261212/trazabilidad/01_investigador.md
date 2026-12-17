# AGENTE: INVESTIGADOR

*Entregable de fase — La Fábrica*

- **Rol:** investigador

- **Fase:** 2/9

- **Pipeline:** investigador

- **Run:** sesion_20261212

- **Fecha:** 2026-12-12 12:29:05

- Inspección de archivos en disco realizada.
- Entorno analizado correctamente.## Resumen Se analizó la arquitectura del proyecto FoodMaster (Backend Flask y Frontend Angular 19).La tarea solicita implementar el cálculo del costo de producción (Food Cost) y el porcentaje de margen por plato/receta,basándose en el costo de los insumos y el precio de venta.
- Se determinó que la solución óptima ylimpia consiste en calcular dinámicamente los valores en el backend Flask (`costo_receta` y `food_cost_porcentaje`) al consultar los productos/recetas, garantizando un valor por defecto `0.0` para insumos sin costo registrado yprotegiendo contra divisiones por cero.
- En el frontend Angular 19, estos datos se integran reactivamente en los modelos de TypeScripty se exponen en la interfaz administrativa mediante Angular Signals (`computed()`).

## Inspección de Archivos
- `backend/app.py`: Punto de entrada del backend Flask donde se gestionan los endpoints de productos, recetas e inventario. Se deben incluir los campos dinámicos `costo_receta` y `food_cost_porcentaje` en la serialización JSON.
- `frontend/src/app/models/pizza.model.ts` (y modelos de recetas/productos): Interfaces TypeScript que definen el contrato de datos del producto. Se requiere extender los campos numéricos de Food Cost.
- `frontend/src/app/services/pizza.service.ts`: Servicio Angularde integración HTTP que transmite la información de productos e insumos desde la API REST.
- `frontend/src/app/components/menu/menu.component.ts`: Componente visual donde se consumen los datos para visualización de precios y categorías.

## Ventajas y Viabilidad
- **Compatibilidad y Cero Regresión:** No requiere migraciones destructivas enla base de datos ni altera la estructura relacional existente.
- **Robustez en Cálculo:** La lógica en el servidor asume `0.0` para insumos no valorizados y previene excepciones numéricas en caso de precios de venta nulos o iguales a cero.
- **Reactividad Nativa en Angular 19:** El uso de Signals (`signal()` y `computed()`) en el cliente Angular asegura actualizaciones fluidas en la interfaz de usuario sin añadir dependencias pesadas.

## Guía Técnica para el Arquitecto
1. **Cálculo Backend (Flask):**
   - Computar `costo_receta` sumando `(cantidad_insumo * costo_unitario)` para cadainsumo asociado al producto/receta. Si `costo_unitario` es `None`, tratarlo como `0.0`.- Calcular `food_cost_porcentaje` como `(costo_receta / precio_venta) * 100`. Si `precio_venta` es 0 o nulo, devolver `0.0`.
2. **Contrato de API REST:**
   - Incorporar `costo_receta` y `food_cost_porcentaje` como campos numéricos estándar en la respuesta JSON de los endpoints de consulta de recetas/productos.
3. **Tipado en Frontend:**
   - Actualizar las interfaces del modelo en TypeScript (`frontend/src/app/models/`) para reflejar los campos opcionales/obligatorios del cálculo de costos.
4. **Visualización Reactiva:**
   - Utilizar Angular 19 Signals en los componentes de administración para derivar indicadores de margen de ganancia e iluminar con alertasde estado visual según el rango de Food Cost.
   - Respetar de forma estricta los estilos y maquetación aprobados previamente sin generar alteraciones visuales no solicitadas.