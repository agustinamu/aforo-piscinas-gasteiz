# Aforo de las piscinas municipales de Vitoria-Gasteiz

Histórico de ocupación de las 11 piscinas cubiertas municipales, medido cada 15 minutos.
Proyecto **no oficial**.

- `datos/AAAA-MM.csv`: `instante_utc,codigo,personas`. Un hueco significa que no se pudo medir.
- `piscinas.json`: nombre, aforo total y aforo de cada vaso, según las fichas municipales (23-12-2026).

El dato cuenta las personas dentro de la instalación, no las que están en el agua.
En Mendizorrotza incluye también el gimnasio (Kirolklub).

Fuente de los datos: Ayuntamiento de Vitoria-Gasteiz.

Pruebas: `python3 -m unittest`

Proyecto relacionado: [swim-time](https://github.com/asiermartinez/swim-time), con gráficas y
calendarios de horas tranquilas y datos desde septiembre de 2026.
