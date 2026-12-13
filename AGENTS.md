# AGENTS.md

Instrucciones para asistentes de IA (Claude Code, GitHub Copilot y otros) que trabajen en este repositorio.

## Qué es este proyecto

Material educativo en español: la guía **"HOWTO: Mi primer Cloud Run Job con Python y Docker"** (`How-To-Cloud-Run-Job.md`), convertida en un curso de ejercicios. En trece niveles (0 a 12) se empaqueta un programa Python en una imagen Docker, se prueba en el equipo y se ejecuta en Google Cloud como un Cloud Run Job: Dockerfile, variables de entorno, administración de contenedores, Artifact Registry, Cloud Run Jobs, reintentos, tareas en paralelo, Secret Manager y Cloud Scheduler.

El repositorio es una **plantilla de GitHub**: cada alumno crea su propia copia y resuelve los ejercicios en una rama `mi-solucion`.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `How-To-Cloud-Run-Job.md` | La guía, con la sección *Ejercicio del nivel N* al final de cada nivel |
| `README.md` | Portada del repositorio, para el alumno |
| `ejercicios/nivel_XX/` | Una carpeta por nivel con huecos `TODO [1]`, `TODO [2]`… en `.py`, `Dockerfile` o `.ps1` |
| `solucion/nivel_XX/` | Las mismas carpetas, resueltas y probadas; los `.ps1` tienen además su versión `.sh` |
| `tests/` | `test_nivel_XX.py`: verifican los ejercicios; `conftest.py` carga los archivos, lee Dockerfiles y scripts, y salta los tests `docker` y `gcp` si no se pueden ejecutar |
| `docs/guia-de-facturacion-y-alertas.md` | Activar la facturación, crear el presupuesto con alerta y verificarlo (Paso 7 de la guía) |
| `docs/guia_de_cuentas_de_facturacion_en_gcp.md` | Conceptos: perfil de pagos, cuenta de facturación y proyectos |
| `docs/social-preview.png` | Imagen de vista previa para GitHub (*Settings → Social preview*) |
| `docs/logos/` | Logos de SNSI (no incluidos en la licencia MIT) |

## Comandos

Desde la raíz del repositorio, con el entorno virtual activado:

```bash
pytest tests/test_nivel_02.py -v                 # verificar un nivel del alumno
pytest tests/test_nivel_02.py -v -k todo_1       # solo un TODO
pytest -m "not docker and not gcp"               # solo los tests rápidos
pytest --solucion                                # los mismos tests contra solucion/
```

- Con los ejercicios sin resolver, casi todos los tests fallan: es lo esperado. Solo pasan los que revisan lo que el ejercicio ya trae resuelto.
- Los tests `docker` construyen imágenes con etiquetas `curso-test-*` y las borran al terminar; se saltan si Docker no está en marcha.
- Los tests `gcp` consultan el proyecto activo de `gcloud`; se saltan si no hay sesión o proyecto.
- Los tests `gcp` del nivel 12 comprueban que la limpieza borró todo: pasan justo cuando fallan los `gcp` de los niveles 5 a 11. No esperes ver todos los `gcp` en verde a la vez.
- La configuración común de los niveles 5 a 12 está en `config.ps1` (y `solucion/config.sh`): desactiva las preguntas de `gcloud` (`CLOUDSDK_CORE_DISABLE_PROMPTS=1`), así que los borrados no piden confirmación.
- En Windows, si la consola muestra mal las tildes: `$env:PYTHONUTF8=1`.

## Si estás ayudando a un alumno a resolver un ejercicio

- El objetivo es que **el alumno aprenda** a construir la imagen y el job. Guíalo con preguntas y pistas (qué pide el comentario del `TODO`, qué concepto de la guía aplica, qué sección leer, qué significa el mensaje del test que falla) en lugar de escribir la solución, salvo que la pida explícitamente.
- **No copies código de `solucion/`** ni lo muestres completo: es la referencia que el alumno usa para comparar al final. Si pide comparar, ayúdalo a interpretar `git diff --no-index ejercicios/nivel_XX solucion/nivel_XX`.
- Cada `TODO [n]` trae un comentario con lo que hay que hacer y una pista. En Python se sustituye `raise NotImplementedError(...)`; en los `.ps1`, `throw "Completa el TODO [n]"`; en los Dockerfile se escribe la instrucción debajo del comentario. **Sin cambiar los nombres** de funciones, variables y archivos, porque los tests los buscan por su nombre.
- No modifiques `tests/` ni `solucion/` para que un ejercicio pase: los tests son el enunciado.
- Los mensajes de los tests empiezan por el número del `TODO` que hay que revisar: úsalos para orientar la pista.
- Recuérdale ejecutar su trabajo de verdad (`docker build`/`docker run`, o el script `.ps1`) además de pasar los tests, y guardar cada TODO resuelto con un commit en su rama `mi-solucion`.
- **Google Cloud cuesta dinero fuera de la capa gratuita.** Antes de sugerir comandos que creen recursos, recuérdale que el nivel 12 los borra. Nunca le pidas que pegue claves, tokens ni el contenido de secretos en el chat.

## Si estás manteniendo el curso

- **Los ejercicios son el enunciado:** no completes los `TODO` de `ejercicios/`.
- **El código debe coincidir en tres lugares:** los bloques de código de la guía, `solucion/` y la parte ya resuelta de `ejercicios/`. Si cambias uno, actualiza los otros y verifica que `pytest --solucion` pase completo y que los ejercicios vacíos sigan fallando.
- **Las salidas que muestra la guía deben ser reales:** ejecuta el código (Docker, gcloud) y copia la salida verdadera, también cuando algo falla.
- Los `.ps1` se guardan en **UTF-8 con BOM** (PowerShell 5.1 lee los archivos sin BOM como ANSI y estropea las tildes). Cada `.ps1` de `solucion/` tiene su `.sh` equivalente.
- Imagen base de todos los niveles: `python:3.13-slim`.

## Estilo

- Todo en **español**: textos, nombres de funciones, variables y tests, comentarios y mensajes de commit.
- Escribe para alguien que programa en Python pero es nuevo en Docker y Google Cloud: frases claras, tablas y ejemplos concretos.
