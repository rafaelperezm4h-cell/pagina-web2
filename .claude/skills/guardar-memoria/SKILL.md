---
name: guardar-memoria
description: Guarda lo aprendido en la sesión en la memoria del repo (memoria/aprendizajes.md, memoria/decisiones.md y un resumen en memoria/sesiones/), lo sube a GitHub y deja un PR hacia main listo para aprobar. Úsala al terminar una sesión, antes de que se acabe el contexto, o cuando el dueño diga "guarda", "guárdalo en la memoria" o "no lo olvides".
---

# Guardar memoria

Objetivo: que la próxima sesión parta sabiendo todo lo de esta, sin releer la conversación.

## Pasos
1. **Revisa la sesión** y separa tres cosas:
   - **Aprendizajes:** preferencias, gustos, rechazos y su forma de hablar o trabajar. Van a `memoria/aprendizajes.md`.
   - **Decisiones:** qué se eligió o se descartó, con enlaces a lo hecho. Van a `memoria/decisiones.md`, arriba y con la fecha de hoy.
   - **Estado:** qué se hizo, dónde quedó y cuál es el siguiente paso. Va a un archivo nuevo en `memoria/sesiones/AAAA-MM-DD_tema-corto.md`.
2. **Actualiza los aprendizajes con criterio:**
   - Si uno ya existe y se confirmó, sube su confianza en vez de duplicarlo.
   - Si se contradice, corrígelo y anota la fecha.
   - Escribe la evidencia con sus palabras, cuando sea posible.
3. **Si en la sesión entró un libro, un estudio o datos nuevos,** no basta con resumirlos. Escribe o actualiza un análisis en `memoria/analisis/` con qué significa para Rájate, qué hacer y cómo medirlo.
4. **No guardes** datos sensibles (contraseñas, claves, correos, teléfonos privados) ni detalles que no sirvan para la próxima vez.
5. **Mantén `CLAUDE.md` corto:** solo cambia ahí reglas generales que deban aplicarse siempre.
6. **Sube los cambios:** commit en la rama de la sesión y push.
7. **Deja el PR listo:**
   - Si no existe un PR abierto de esta rama hacia `main`, créalo con el título "Memoria: <tema>". Si ya existe, el push lo actualiza.
8. **Avísale en 2 o 3 líneas:** qué guardaste y que apruebe el PR en GitHub (botón "Merge pull request") para que la próxima sesión lo vea.
