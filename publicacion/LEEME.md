# Vistas previas de Binvank en matmarketing.co (8-dic-2026)

- https://matmarketing.co/binvank-broker/ y https://matmarketing.co/binvank-wallet/, usuario Binvank y una clave por marca (no se guarda aquí, solo el hash en .htpasswd).
- `armar.py <salida_conf>` regenera las carpetas `_Para subir a la web\SUBIR-binvank-*` desde `Setup entrega` y escribe el archivo con los tokens. Ese archivo se sube a `domains/matmarketing.co/binvank-conf.php` (fuera de public_html) y se borra del PC.
- `lead.php` crea o actualiza el contacto en GHL y suma la etiqueta `entrada - broker|wallet`. El negocio en el embudo lo crea el flujo 01, aún sin armar.
- `e2e.py` prueba los 6 formularios y borra sus contactos. Necesita `.claves` con PB= y PW=.

## Al pasar a producción
- `vista_previa` en false: deja de poner `prueba-mat`.
- Mover `lead.php` y su conf al hosting final, o autorizar el dominio nuevo: hoy solo acepta el mismo dominio y está detrás de la clave.
- Agregar control antispam y límite de envíos cuando quede sin clave.
- Antes de borrar los `prueba-mat`: revisar que ninguno sea un contacto importado (etiqueta `datacrm`) que alguien usó para probar.

## Medición (8-dic-2026)
- GTM publicado en las dos marcas (v2 del contenedor) y encendido en las vistas previas: `armar.py` pone GTM_ENABLED en true al armar; los originales siguen en false.
- GA4: `generate_lead` es evento clave. "Interacciones con formularios" de la medición mejorada va APAGADA: si se enciende, form_start se triplica en GA4 y se duplica en Meta.
- `prueba-medicion.py vivo` revisa las 6 páginas sin crear contactos en GHL, pero sí deja eventos en GA4 y Meta.
- Los datos del 8-dic son de prueba.

## UTM (8-dic-2026)
- `lead.php` respeta la guía de UTM: el origen inicial no se sobrescribe en un segundo envío, y quien llega sin utm_source recibe la etiqueta `sin utm` (la usa el tablero, que no filtra por campos propios).
