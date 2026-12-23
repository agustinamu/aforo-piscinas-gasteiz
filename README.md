# Aforo de las piscinas municipales de Vitoria-Gasteiz

Histórico de ocupación de las 11 piscinas cubiertas municipales, medido cada 15 minutos.
Proyecto **no oficial**.

- `datos/AAAA-MM.csv`: `instante_utc,codigo,personas`. Un hueco significa que no se pudo medir.
- `datos/trafico/AAAA-MM-DD.csv`: `fin_intervalo_utc,sensor,volumen,ocupacion,carga`, tal como los da
  la [API municipal de tráfico](https://www.vitoria-gasteiz.org/j34-01w/catalogo/estado_del_trafico_en_vitoriagasteiz_en_tiempo_rea)
  (CC BY 4.0). Volumen 0 con ocupación 100 parece indicar un sensor averiado: conviene descartarlo.
- `sensores.json`: sensores elegidos, con su posición y las piscinas a menos de 500 m.
- `piscinas.json`: nombre, aforo total y aforo de cada vaso, según las fichas municipales (23-12-2026).

El dato cuenta las personas dentro de la instalación, no las que están en el agua.
En Mendizorrotza incluye también el gimnasio (Kirolklub).

Fuente de los datos: Ayuntamiento de Vitoria-Gasteiz.

Pruebas: `python3 -m unittest`

La recogida es un workflow de GitHub Actions que lanza cada 15 minutos un Worker de Cloudflare
(`disparador/`). Para desplegarlo: `npx wrangler deploy` y `npx wrangler secret put GITHUB_TOKEN`
(token limitado a este repositorio, permiso *Actions: read and write*).

Proyecto relacionado: [swim-time](https://github.com/asiermartinez/swim-time), con gráficas y
calendarios de horas tranquilas y datos desde septiembre de 2026.
