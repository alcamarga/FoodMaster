FoodMaster — Sistema de Gestión
Este proyecto es una plataforma de gestión culinaria desarrollada como una solución integral.

1. Documentación técnica (entorno de desarrollo)
Notas sobre ajustes aplicados al frontend en Ubuntu/WSL y compatibilidad con Angular 21.

Zone.js
La versión de Angular del proyecto requiere la inclusión explícita de zone.js. Se añadió la dependencia con:
npm install zone.js

En angular.json, dentro de projects.frontend.architect.build.options, se configuró el arreglo polyfills para cargar el paquete:

JSON
"polyfills": [
  "zone.js"
]
Sintaxis @for y plantillas HTML
En src/app/app.html se corrigió el uso del nuevo flujo de control @for de Angular, cerrando correctamente las etiquetas de tabla (<tbody>, <tr>, <td>).

Bootstrap de la aplicación (provideZoneChangeDetection)
En src/app/app.config.ts se actualizó la configuración de la aplicación para incluir provideZoneChangeDetection, por ejemplo con coalescing de eventos:

TypeScript
provideZoneChangeDetection({ eventCoalescing: true })
Gestión de puertos (4200 y 5000)
La política unificada —diagnóstico con sudo lsof -i :[PUERTO], liberación opcional con fuser -k …/tcp y advertencias— está en .cursor-rules/instrucciones-sistema.md.

2. Server de Desarrollo
Para iniciar el servidor local, ejecuta:
ng serve

3. Despliegue en Producción
El proyecto está configurado para un entorno distribuido:

Frontend: Desplegado en Vercel ([https://foodmaster-web.vercel.app](https://foodmaster-web.vercel.app)).

Backend: API desarrollada en Flask y desplegada en Render ([https://foodmaster-zpm9.onrender.com](https://foodmaster-zpm9.onrender.com)).

Conexión: La variable apiUrl en src/environments/environment.prod.ts es la encargada de la comunicación.

Notas de Producción:

Para futuras actualizaciones, asegúrate de actualizar apiUrl en src/environments/environment.prod.ts si el endpoint del backend cambia.

Realiza git push a la rama main para activar el despliegue automático.

4. Construcción y Testing
Build: ng build

Unit Tests: ng test

© 2026 CMG-SOLUTIONS. Todos los derechos reservados.