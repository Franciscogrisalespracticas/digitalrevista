# NOIR / ELENA · v2

Rediseño independiente de revista editorial dedicada a una modelo ficticia. Todo el material visual del sitio está integrado de forma local. Las seis fotografías de moda fueron generadas con IA como una sola composición y separadas en seis archivos WebP individuales. Los cuatro fondos atmosféricos y el recorte transparente se derivan de esa serie; no cuentan como fotografías adicionales.

## Ejecutar en VS Code

1. Detén cualquier servidor de la versión anterior (`Ctrl+C`).
2. Extrae este ZIP y abre la carpeta `noir-elena` (la que contiene `package.json`).
3. Ejecuta `npm install` y `npm run dev`.
4. Abre http://127.0.0.1:5173/. Si el puerto está ocupado: `npm run dev -- --port=5174`.

Requisito: Node.js 18 o superior. Sin dependencias externas, sin backend. No uses Live Server sobre un directorio de otra versión del proyecto.

## Comandos

- `npm test`: ocho pruebas con Node Test Runner.
- `npm run build`: genera `dist/` y comprueba recursos locales.
- `npm run preview`: sirve `dist/` en el puerto 5173.

## Estructura

- `src/data.js`: datos del catálogo, sesiones y portada.
- `src/main.js`: interacciones, carrusel, visor, paneles, favoritos.
- `src/styles.css`: diseño adaptable, fondos y animaciones.
- `public/images`: seis fotos, cuatro fondos derivados y un recorte WebP alfa.
- `tools`: servidor HTTP y compilación estática.
- `docs`: capturas y validación.

## Cambiar fotografías

Sustituye archivos WebP de `public/images/` manteniendo sus nombres o actualiza sus rutas en `src/data.js`, `src/styles.css` e `index.html`. Los seis retratos tienen aproximadamente 380 × 672 píxeles por provenir de una composición conjunta; para un sitio comercial se recomiendan imágenes individuales de mayor resolución (ej. 1200 × 1800) y portadas panorámicas específicas. Los fondos atmosféricos no son escenas independientes. `elena-cutout.webp` tiene canal alfa real y se usa en la sección de membresía.

## Alcance

Carrusel de tres portadas, tres sesiones, seis fotografías, visor con zoom y flechas, favoritos, filtros, navegación responsive, edición editorial y selección demostrativa de membresía. No hay pago, autenticación, backend ni protección real de archivos. Los botones de membresía solo guardan una preferencia local. No se incorporaron videos nuevos ni fotografías de una persona real identificada.

La identidad NOIR / Elena, el vestuario editorial, la distribución de sesiones y el uso de JavaScript modular sin dependencias son decisiones de diseño del prototipo. No es una copia exacta de DOHO.

## Validación

Consulta `docs/VALIDACION.md` para conocer pruebas ejecutadas y limitaciones.
