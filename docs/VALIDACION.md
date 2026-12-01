# Validación de NOIR / ELENA v2

- Node.js 22.16.0: instalación sin dependencias externas, 8/8 pruebas aprobadas.
- Compilación estática: 11 referencias locales comprobadas.
- Servidor HTTP: 15 rutas y recursos respondieron HTTP 200 con contenido.
- Chromium: ejecución aislada con HTML/CSS/JS e imágenes incrustadas. Portada, carrusel, sesiones, filtros, visor, flechas, zoom, favoritos, panel de revista y selección de membresía comprobados. localStorage fue sustituido por un almacenamiento de prueba; las escrituras se comprobaron, pero no la persistencia real tras una recarga.
- Resoluciones: 360, 390, 768, 1024, 1440 y 1920 px. Sin desbordamiento horizontal en la prueba ni excepciones JS. Menú móvil comprobado a 390 px.
- La navegación normal desde Chromium quedó bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR, por lo que no se afirma una prueba end-to-end completa sobre localhost. Las capturas son de la interfaz real renderizada con recursos incrustados en Chromium.
- Recorte transparente: WebP RGBA, valores alfa entre 0 y 255.
- Seis fotos generadas a partir de una composición única, no seis generaciones de resolución completa; calidad limitada en ampliaciones. Cuatro fondos y un recorte son derivados. No se incluye la segunda composición generada. La semejanza facial es aproximada y no implica identidad verificada.
