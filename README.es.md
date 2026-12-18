# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

Una habilidad que audita los fallos de la salida de una IA antes de entregarla: alucinaciones y citas inventadas, informes falsos de finalización, cifras sin verificar, adulación (sycophancy), desviación de las instrucciones, conocimiento desactualizado, terminología inventada, omisión de la revisión de datos personales y metadatos, y slop de baja calidad.

## Estructura

| Archivo | Función |
|---|---|
| `SKILL.md` | Reglas centrales y el bucle DECODE → GROUND → BUILD → AUDIT → REPORT |
| `references/failure-taxonomy.md` | Mapa de tipos de fallo con enlaces a la evidencia |
| `references/audit-checklist.md` | Lista de comprobación A–Z antes de entregar |
| `references/evidence-ledger.md` | Plantillas para registrar afirmaciones, cifras, citas y datos personales |
| `evals/` | Casos de prueba A/B |
| `scripts/guard.py` | Comprobaciones deterministas antes de entregar (solo biblioteca estándar) |

## Uso

Copia `SKILL.md` y `references/` en tu directorio de habilidades y configura el agente para leer `SKILL.md` antes de trabajar.

Antes de entregar un archivo, ejecuta `python scripts/guard.py --lang es <ruta>`. Con `--lang` indicas el idioma en que debe estar el texto, y el script también señala las líneas que no están en ese idioma (por ejemplo, un párrafo en inglés dentro de un informe en español). Copia también `scripts/` en tu directorio de habilidades.

## Estado

- Licencia: MIT para la habilidad y el código (`LICENSE`), CC BY 4.0 para la documentación (`LICENSE-DOCS`)
- Traducciones: cada README localizado es un borrador asistido por máquina y no ha sido revisado
