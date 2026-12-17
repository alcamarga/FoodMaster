# AGENTE: DOCUMENTADOR

*Entregable de fase — La Fábrica*

- **Rol:** documentador

- **Fase:** 8/9

- **Pipeline:** documentador

- **Run:** sesion_20261212

- **Fecha:** 2026-12-12 19:57:47

Inspección de documentación y estado en disco realizada. Actualizacionestécnicas preparadas para sincronización.

## Resumen de Documentación

- **README.md (Actualización Raíz)**: Se redactó e integró la documentación maestra del sistema **FoodMaster**, reflejando la arquitectura realbackend/frontend, el módulo de cálculo de costo de producción (**Food Cost**) y la reactividad con Angular 19.- **Sincronización Backend**: Documentado el servicio de cálculo determinista `backend/services/receta_service.py` (`costo_receta` y `food_cost_porcentaje`), resaltando las reglas de fallback decosto unitario a `0.0` y la prevenciones contra división por cero.
- **Sincronización Frontend**: Documentada la capa visual en Angular 19 y los indicadores de margen comercial definidos en `frontend/src/styles.css` (`.food-cost-badge`, `.margin-indicator`, `.food-cost-card`) categorizados en niveles óptimo, advertencia y crítico.

---

## Actualización de Documentación (ESTANDARIZACIÓN OBLIGATORIA)

[FILE: README.md]
# FoodMaster — Sistema Integral de Gestión de Restaurantey Food Cost

FoodMaster es una plataforma web enterprise de gestión gastronómica diseñada para optimizar la rentabilidad de restaurantesy cadenas de alimentos. El sistema permite administrar inventarios, productos y recetas, ofreciendo un cálculo automatizado y en tiempo real del **Costo de Producción (Food Cost)** y del **Porcentaje de Margen de Ganancia** por cada platillo en menú.

---

## 🚀 Características Principales

1. **Cálculo Automático de Food Cost**:
   - Evaluaciónen tiempo real del costo de producción de cada receta basado en la suma del costo unitario actual de sus insumos:$$\text{costo\_receta} = \sum (\text{cantidad\_insumo} \times \text{costo\_unitario})$$
   - Porcentaje de costo sobre el precio de venta al público:
     $$\text{food\_cost\_porcentaje} = \left(\frac{\text{costo\_receta}}{\text{precio\_venta}}\right) \times 100$$
2. **Protección de Negocio y Fallback**:- Tratamiento de insumos sin costo registrado mediante asignación defensiva de `0.0`.
   -Prevención de errores por división sobre cero en platillos con precio no configurado o nulo.
3. **Panel Control Visual en Angular 19**:
   - Visualización dinámica impulsada por **Angular Signals**.
   - Badges e indicadores visuales de margen de ganancia parametrizados en tres estados:
     - **Óptimo**: FoodCost $\le 30\%$ (Verde Esmeralda).
     - **Advertencia**: Food Cost entre $30\%$ y$40\%$ (Ámbar).
     - **Crítico**: Food Cost $> 40\%$ (Rojo Carmesí).
4. **Arquitectura Desacoplada y Escalable**:
   - Backend modularen Python Flask con capas puras de servicio sin acoplamiento a base de datos.
   - Frontend moderno SPAcon soporte para entorno local y producción.

---

## 🛠️ Tecnologías Utilizadas

- **Backend**: Python3.12, Flask, Gunicorn.
- **Frontend**: Angular 19, TypeScript 5, CSS3 /CSS Variables (`styles.css`).
- **Arquitectura de Interfaz**: Componentes Standalone de Angular y Reactividad con Signals(`signal`, `computed`).
- **Estilo y Diseño**: Fuentes tipográficas profesionales (*Inter*, *Montserrat*),interfaz en modo oscuro de alto contraste y micro-interacciones.

---

## 📂 Estructura del Proyecto

```text
foodmaster/
├── backend/
│   ├── app.py                      # Punto de entrada de la aplicación Flask
│├── routes/                     # Enrutadores API REST (productos, recetas, inventario)
│   ├── services/
│   │└── receta_service.py       # Lógica pura de cálculo de Food Cost y enriquecimiento de DTOs│   └── requirements.txt            # Dependencias Python
├── frontend/
│   ├── src/
││   ├── app/                    # Componentes Angular 19, servicios y directivas
│   │├── environments/           # Configuración de entornos (dev y prod)
│   │   │   ├── environment.ts
│   │   │   └── environment.prod.ts
│   │   ├── index.html# Plantilla principal y carga de Google Fonts
│   │   ├── main.ts                 # Bootstrap de la aplicación Angular Standalone
│   │   └── styles.css              # Tokens de diseño, badge de food-cost e indicadores visuales
│└── angular.json                # Configuración del CLI de Angular
└── README.md                       # Documentación técnica maestra```

---

## 💻 Instalación y Configuración

### Requisitos Previos

- Python >= 3.11
- Node.js >= 20.x
- npm >= 10.x

###1. Configuración del Backend (Flask)

```bash
# Navegar al directorio del backend
cd backend

# Crear entorno virtualpython -m venv venv

# Activar entorno virtual (Linux/macOS)
source venv/bin/activate
# En Windows:
# venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el servidor de desarrollo
python app.py
```

El backend iniciará por defecto en `http://localhost:5000`.

### 2. Configuración del Frontend (Angular 19)

```bash# Navegar al directorio del frontend
cd frontend

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo conproxy API habilitado
npm start
```

La aplicación estará disponible en `http://localhost:4200`.---

## 📐 Especificación de la API (Food Cost)

### Endpoint de Consulta de Producto/Receta

-**GET** `/api/productos/:id`
- **GET** `/api/productos`

#### Respuesta deEjemplo:

```json
{
  "id": 101,
  "nombre": "Hamburguesa GourmetFoodMaster",
  "precio_venta": 15.00,
  "insumos": [{
      "nombre": "Carne Angus 200g",
      "cantidad": 1,
      "costo_unitario": 3.50
    },
    {
      "nombre": "Pan Brioche",
      "cantidad": 1,
      "costo_unitario": 0.80},
    {
      "nombre": "Queso Cheddar",
      "cantidad":2,
      "costo_unitario": 0.35
    }
  ],
  "costo_receta": 5.00,
  "food_cost_porcentaje": 33.33
}
```

---

## 🎨 Componentes Visuales de Margen (`styles.css`)

Elsistema incluye clases utilitarias globalmente accesibles para proyectar métricas financieras:

- `.food-cost-badge`:Envoltorio gráfico con bordes redondeados y tipografía display.
- `.food-cost-badge--optimal`,`.food-cost-badge--warning`, `.food-cost-badge--critical`: Estados de semaforización.
- `.margin-indicator`: Barra de progreso que ilustra la proporción del costo sobre el precio de venta.
- `.food-cost-card`: Tarjeta contenedora de resumen de costos de producción.

---

## 📜 Licencia y Derechos© 2026 FoodMaster. Todos los derechos reservados.
[/FILE]