# FoodMaster

Sistema de gestión operativa para la industriagastronómica, especializado en el control de costos, inventarios y rentabilidad de recetas en tiempo real.

##🚀 Tecnologías Principales

- **Backend:** Python 3.x (Servicios de cálculo de costos y lógicade negocio).
- **Frontend:** Angular 19 (Arquitectura basada en Signals para reactividad de alta eficiencia).
- **Estilos:** CSS3 (Diseño modular y responsivo).
- **Comunicación:** RESTAPI (Integración mediante HttpClient).

## 📂 Estructura del Proyecto

```text
FoodMaster/├── servicios/
│   └── costos_service.py          # Lógica de cálculo de rentabilidad y food cost├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │├── components/       # Componentes de la interfaz (Dashboard, Inventario, etc.)
│   ││   ├── services/         # Servicios de comunicación con el backend
│   │   │   └── environments/# Configuraciones de entorno (API URLs)
│   │   └── styles.css            # Estilos globales│   └── mesa.service.ts           # Gestión de estados de mesas
├── mapa_proyecto.json            #Mapa relacional de archivos del sistema
├── contrato_tarea.md             # Registro de cambios y contratos de tareas└── README.md                     # Documentación raíz
```

## 🛠️ Funcionalidades Clave

### Gestiónde Inventario
Control total sobre los insumos mediante una interfaz reactiva que permite:
- Registro de nuevos insumos con control de stock mínimo.
- Edición dinámica de cantidades y precios.
- Eliminación de registros conconfirmación de seguridad.
- Alertas visuales de stock bajo.

### Análisis de Rentabilidad
Motor decálculo avanzado que procesa:
- **Costo de Receta:** Sumatoria precisa de insumos con redondeodecimal profesional.
- **Food Cost %:** Cálculo del porcentaje de costo sobre el precio de venta.
- **Margen de Utilidad:** Determinación de la rentabilidad neta y estado de salud financiera del producto.

##⚙️ Instalación y Ejecución

### Requisitos Previos
- Python 3.10+- Node.js 20+ & Angular CLI 19

### Backend
1. Navegar a laraíz del proyecto.
2. Ejecutar el servicio de costos (según configuración de entorno).

### Frontend1. `cd frontend`
2. `npm install`
3. `ng serve`

---
©2026 FoodMaster. Todos los derechos reservados.