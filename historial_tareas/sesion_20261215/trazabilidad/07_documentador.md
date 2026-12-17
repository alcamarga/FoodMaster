# AGENTE: DOCUMENTADOR

*Entregable de fase — La Fábrica*

- **Rol:** documentador

- **Fase:** 8/9

- **Pipeline:** documentador

- **Run:** sesion_20261215

- **Fecha:** 2026-12-15 20:55:32

Inspección de documentación y estado en disco realizada. Actualizacionestécnicas preparadas para sincronización.

- **Resumen de Documentación:** Se ha procedido a la creación yactualización de la infraestructura documental del proyecto. Se ha materializado el archivo `mapa_proyecto.json` para establecerla jerarquía de archivos, se ha inicializado `contrato_tarea.md` con los metadatos dela reparación de estabilidad, y se ha actualizado el `README.md` para reflejar la arquitectura real del sistema FoodMaster, incluyendo el stack tecnológico y la estructura de directorios tras la corrección de errores.

- **Actualizaciónde Documentación (ESTANDARIZACIÓN OBLIGATORIA):**

[FILE: mapa_proyecto.json]
```json
{
  "proyecto": "FoodMaster",
  "version": "1.0.0",
  "fecha_ultima_actualizacion": "2026-12-14",
  "estructura": {
    "backend": {
      "servicios": [
        "servicios/costos_service.py"
      ]
    },
    "frontend": {"src": {
        "app": {
          "components": {
            "admin-dashboard": {"inventario": [
                "frontend/src/app/components/admin-dashboard/inventario/inventario.ts",
                "frontend/src/app/components/admin-dashboard/inventario/inventario.html",
                "frontend/src/app/components/admin-dashboard/inventario/inventario.css"
              ]
            }
          },
          "services": [
            "frontend/mesa.service.ts"
          ],
          "environments": [
            "frontend/src/environments/environment.ts"
          ]
        }
      },
      "styles": [
        "frontend/styles.css"
      ]
    },
    "documentacion": [
      "README.md","mapa_proyecto.json",
      "contrato_tarea.md"
    ]}
}
```
[/FILE]

[FILE: contrato_tarea.md]
```markdown# Contrato de Tarea: Reparación Integral de Estabilidad

## 1. Identificación del Contrato- **ID de Tarea:** TASK-2026-12-14-STABILITY
-**Proyecto:** FoodMaster
- **Fecha de Emisión:** 2026-12-1417:04:25
- **Estado:** Ejecutado / Sincronizado

##2. Objetivo de la Tarea
Reparación integral de estabilidad mediante la corrección de errores sintácticosen el backend (`costos_service.py`), recuperación de la lógica de gestión de inventario en el frontend (`inventario.ts`) y poblamiento de la metadata estructural del proyecto.

## 3. Alcance Técnico- **Backend:** Ajuste de decoradores y sintaxis en `servicios/costos_service.py`.- **Frontend:** Implementación de métodos CRUD (`cancelarEdicion`, `actualizarInsumo`,`eliminarInsumo`) utilizando Angular Signals y `HttpClient`.
- **Metadata:** Creación de `mapa_proyecto.json` y formalización de este contrato.

## 4. Criterios de Aceptación- [x] `servicios/costos_service.py` sin errores de sintaxis.
-[x] `inventario.ts` con lógica de edición y eliminación funcional.
- [x] `mapa_proyecto.json` con estructura de árbol válida.
- [x] Documentación sincronizada con el estadoreal del disco.

## 5. Metadatos de Ejecución
```json
{
  "esquema": "task_contract/v1",
  "generado_por": "bridge_server.py::contract_gate",
  "timestamp": "2026-12-14 17:04:25",
  "proyecto": "FoodMaster"
}
```
[/FILE]

[FILE: README.md]
```markdown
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
[/FILE]

```