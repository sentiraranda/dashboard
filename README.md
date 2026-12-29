# Seguimiento de gestión municipal

Panel público de [Sentir Aranda](https://www.sentiraranda.es/) con el avance del programa electoral y de las inversiones de los presupuestos de 2024, 2025 y 2026 del Ayuntamiento de Aranda de Duero.

**Ver el panel: <https://sentiraranda.github.io/dashboard/>**

Es una página estática: `index.html` lee los CSV de `datos/` en el navegador y dibuja tablas y gráficos. No hay servidor ni base de datos. [Chart.js](https://www.chartjs.org/) y [PapaParse](https://www.papaparse.com/) se cargan desde jsDelivr.

## Pestañas

Cada pestaña tiene su propio enlace.

| Pestaña | Enlace | Qué muestra |
|---|---|---|
| Programa electoral | `#programa` | Compromisos por concejal y por estado |
| Presupuesto 2024, 2025 y 2026 | `#presupuesto24`, `#presupuesto25`, `#presupuesto26` | Expedientes de inversión, con filtros por concejal, área y avance. 2024 no tiene importes |
| Comparativa por años | `#comparativa` | Avance de cada año y expedientes por concejal y área |
| Ficha de concejal | `#concejal` | Compromisos e inversiones de una persona |
| Detalle por área | `#area` | Avance por año de un programa presupuestario |

## Verlo en local

Desde la raíz del repositorio:

```sh
python3 -m http.server
```

Abre <http://localhost:8000/>. Si abres `index.html` con doble clic no funciona, porque el navegador bloquea la lectura de los CSV.

## Archivos

| Ruta | Contenido |
|---|---|
| `index.html` | El panel completo: HTML y JavaScript |
| `datos/*.csv` | Los datos que lee el panel |
| `tailwind.input.css`, `tailwind.config.js` | Estilos de origen y colores de la marca |
| `tailwind.css` | Estilos compilados. No se edita a mano |
| `titulos.py` | Genera los títulos `img/titulo-*.svg` |
| `img/`, `fonts/` | Logo, títulos y fuente Montserrat |
| `dashboard/index.html` | Redirección desde la dirección antigua, `/dashboard/dashboard/` |

## Actualizar los datos

Los datos salen de [Jira](https://aytoarandadeduero.atlassian.net):

| Proyecto de Jira | Archivo |
|---|---|
| `PE` | `datos/programa-electoral.csv` |
| `P2024` | `datos/presupuesto-2024.csv` |
| `P2025` | `datos/presupuesto-2025.csv` |
| `P2026` | `datos/presupuesto-2026.csv` |

1. Actualiza los CSV sin cambiar los nombres de archivo ni las cabeceras.
2. Si aparece un estado nuevo en Jira, añádelo a `STATUS` en `index.html`. Si falta, cuenta como «Sin empezar».
3. Comprueba el panel en local.
4. Haz commit y push a `main`.

La fecha «Datos actualizados» de la cabecera es la del último commit que tocó `datos/`.

### Pruebas de los compromisos

`datos/programa-pruebas.csv` contiene los enlaces de la columna «Prueba»: una fila por enlace, con `Clave`, `Medio`, `Titular` y `URL`. Se edita a mano. Los enlaces web de los tiques de Jira no se copian automáticamente, porque algunos no demuestran que el compromiso esté hecho. Lee la noticia antes de añadirla.

### Columnas que usa el panel

- **Todos:** `Clave de incidencia`, `Resumen`, `Persona asignada`, `Estado`.
- **Presupuestos:** `Parent summary` (el área). Los programas se unen entre años por su código de 4 dígitos.
- **2025:** `Campo personalizado (Crédito RC / expediente)`.
- **2026:** `Campo personalizado (Crédito RC)` y `Campo personalizado (Crédito presupuesto original)`.

Los importes llevan punto decimal y no llevan separador de miles: `15389.38`.

### Grupos de avance

`STATUS` agrupa los estados de Jira en cinco, para poder comparar los años:

| Grupo | Estados de Jira |
|---|---|
| Hecho | REALIZADO, FINALIZADO, Terminado |
| En marcha | EN PROGRESO, CUMPLIDO PARCIALMENTE, EN EJECUCIÓN / COMPRA, ADJUDICACIÓN, LICITACIÓN, EVALUACIÓN, EN CONTRATACIÓN, CONTRATO MENOR, EN CONCEJALÍA PROPIA |
| Sin empezar | PENDIENTE, PENDIENTE DE EJECUTAR, BLOQUEO DE TERCEROS, BLOQUEO INTERNO |
| Aplazado a otro año | PRES2025, PRES2026, P2027, Pospuesto / redefinido |
| Descartado | RECHAZADO, RECHAZADO o CAMBIO INV., NO CUMPLIDO |

## Cambiar el diseño

Después de añadir clases de Tailwind a `index.html`, recompila los estilos y sube el número de `tailwind.css?v=` en `index.html`:

```sh
npx tailwindcss@3.4.17 -c tailwind.config.js -i tailwind.input.css -o tailwind.css --minify
```

Para añadir o cambiar un título, edita `TITULOS` en `titulos.py` y ejecuta:

```sh
pip install fonttools
python3 titulos.py ruta/a/intro-black-alt.otf
```

La fuente Intro Black Alt es comercial y no está en el repositorio. Montserrat sí está, con licencia OFL (`fonts/OFL.txt`).

## Publicación

GitHub Pages publica la raíz de la rama `main` con cada push. No hay paso de compilación: `tailwind.css` y los títulos SVG se suben ya generados.
