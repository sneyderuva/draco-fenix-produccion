#!/bin/bash
# Draco Fénix · revisa que cada video cumpla la estructura de carpetas (regla del creador, 27 de diciembre de 2026).
# Uso (en el PC, desde la carpeta YOUTUBE): bash 00_Plantilla_canal/revisar_carpetas.sh
# No cambia nada: solo informa qué falta o qué está vacío.
cd "$(dirname "$0")/.." || exit 1
ESTRUCTURA="01_Investigacion 02_Guion 03_Voz 04_Material_de_apoyo 05_Evidencias 06_Edicion_Filmora 07_Exportados 08_Miniatura 09_Publicacion 10_Shorts_y_Reels 99_Archivo_de_trabajo"
total=0
for d in [0-9][0-9]_*/; do
  d="${d%/}"; [ "$d" = "00_Plantilla_canal" ] && continue
  faltan=""; vacias=""; extra=""
  [ -f "$d/00_LEEME.txt" ] || faltan="$faltan 00_LEEME.txt"
  for s in $ESTRUCTURA; do
    if [ ! -d "$d/$s" ]; then faltan="$faltan $s"
    elif [ -z "$(find "$d/$s" -type f -print -quit 2>/dev/null)" ]; then vacias="$vacias $s"; fi
  done
  for x in "$d"/*/; do b="$(basename "$x")"; case " $ESTRUCTURA _to_delete " in *" $b "*) ;; *) extra="$extra $b";; esac; done
  if [ -d "$d/05_Evidencias" ] && [ -n "$(find "$d/05_Evidencias" -type f -print -quit)" ] && [ -z "$(find "$d/05_Evidencias" -maxdepth 1 -type f \( -iname '*credit*' -o -iname '*fuentes*' -o -iname '*inventario*' \) -print -quit)" ]; then vacias="$vacias (05_Evidencias_sin_archivo_de_créditos)"; fi
  echo "== $d"
  [ -n "$faltan" ] && { echo "   FALTA:$faltan"; total=$((total+1)); }
  [ -n "$extra" ] && { echo "   CARPETA FUERA DE LA ESTRUCTURA:$extra"; total=$((total+1)); }
  [ -n "$vacias" ] && echo "   vacía todavía:$vacias"
  [ -z "$faltan$extra$vacias" ] && echo "   completa"
done
echo; echo "Videos con faltas de estructura: $total"
