# Activar la facturación y crear una alerta de presupuesto

Guía paso a paso para dejar listo tu proyecto de Google Cloud antes del **nivel 5** del curso. Corresponde al *Paso 7* de [How-To-Cloud-Run-Job.md](../How-To-Cloud-Run-Job.md).

Al terminar tendrás:

1. Una **cuenta de facturación abierta** vinculada a tu proyecto.
2. Un **presupuesto con alerta** que te avisa por correo si aparece cualquier cargo.

Si quieres entender primero cómo se relacionan el perfil de pagos, la cuenta de facturación y los proyectos, lee [guia_de_cuentas_de_facturacion_en_gcp.md](guia_de_cuentas_de_facturacion_en_gcp.md).

---

## ¿Me va a costar dinero?

Con lo que hace el curso, **no debería**: todo cabe con mucho margen en la capa gratuita de Google Cloud. Aun así, Google exige una cuenta de facturación con un medio de pago para activar Cloud Run y Artifact Registry.

Cálculo para el curso completo, con lo que se usó de verdad al ejecutarlo (región `us-central1`, jobs con 1 vCPU y 512 MiB):

| Servicio | Lo que usa el curso | Capa gratuita mensual | Uso de la capa |
| --- | --- | --- | --- |
| Cloud Run Jobs | 9 ejecuciones con 16 tareas, contando los reintentos. Cada tarea se cobra desde que arranca la instancia, con un **mínimo de 1 minuto**: unos **1.000 a 2.000 vCPU·s** | 240.000 vCPU·s y 450.000 GiB·s | < 1 % |
| Artifact Registry | 4 imágenes que comparten la base `python:3.13-slim`: unos 43 MB | 0,5 GB | ~10 % |
| Secret Manager | 1 secreto, pocas lecturas | 6 versiones activas y 10.000 accesos | Gratis |
| Cloud Scheduler | 1 programación | 3 programaciones por cuenta de facturación (cada una adicional: USD 0,10 cada 31 días; una en pausa también cuenta) | Gratis |
| Cloud Logging | Unos KB de logs | 50 GiB | Gratis |
| Red | Subir imágenes y descargarlas en la misma región | — | Gratis |

Cifras de las páginas de precios de [Cloud Run](https://cloud.google.com/run/pricing), [Artifact Registry](https://cloud.google.com/artifact-registry/pricing), [Secret Manager](https://cloud.google.com/secret-manager/pricing) y [Cloud Scheduler](https://cloud.google.com/scheduler/pricing), consultadas el 13 de diciembre de 2026.

**Si olvidas el nivel 12** (la limpieza), lo que sigue funcionando es la programación del nivel 11: ejecuta el job cada hora, unas 720 veces al mes. Con 1 a 2 minutos cobrados por ejecución, son unos 43.000 a 86.000 vCPU·s: entre el 18 % y el 36 % de la capa gratuita de Cloud Run. Sigue siendo gratis, pero **ejecuta el nivel 12 igual**.

Cuándo **sí** podría haber un cargo:

- **La capa gratuita es por cuenta de facturación, no por proyecto.** Si la misma cuenta paga otros proyectos que usan Cloud Run, Artifact Registry o Cloud Scheduler, ese consumo se suma.
- Si cambias la región a una más cara, como `southamerica-west1` (Santiago): con este volumen serían centavos.
- Si Google cambia sus precios. Las cifras exactas están en [cloud.google.com/pricing](https://cloud.google.com/pricing) y en la página de precios de cada servicio.

Por eso, la alerta de presupuesto del Paso 4 es tu red de seguridad.

---

## Paso 1 – Ver el estado actual

En una terminal con `gcloud` configurado (*Paso 6* de la guía):

```bash
gcloud config get-value project
gcloud billing projects describe <ID_DEL_PROYECTO> --format="value(billingEnabled)"
gcloud billing accounts list
```

| Lo que ves                                         | Qué significa                                                 | Qué hacer                      |
| -------------------------------------------------- | -------------------------------------------------------------- | ------------------------------- |
| `True` en la segunda línea                      | El proyecto ya tiene facturación                              | Ir al **Paso 4** (alerta) |
| `False` y una cuenta con `OPEN = True`         | Tienes una cuenta abierta, pero no está vinculada al proyecto | Ir al **Paso 3**          |
| `False` y todas las cuentas con `OPEN = False` | Tus cuentas están cerradas                                    | **Paso 2A**: reabrir una  |
| `False` y ninguna cuenta en la lista             | No tienes cuentas de facturación                              | **Paso 2B**: crear una    |

Resultado real de un proyecto sin facturación, cuya única cuenta estaba cerrada (el ID de la cuenta está cambiado):

```text
how-to-mi-primer-cloud-run-job
False
ACCOUNT_ID            NAME                      OPEN   MASTER_ACCOUNT_ID
012345-6789AB-CDEF01  Mi cuenta de facturación  False
```

---

## Paso 2 – Tener una cuenta de facturación abierta

Esto se hace **en la consola web**: `gcloud` no puede abrir cuentas ni registrar medios de pago.

### 2A. Reabrir una cuenta cerrada

Entra a [console.cloud.google.com/billing](https://console.cloud.google.com/billing) y elige la cuenta. Lo que ves depende de **por qué** se cerró.

**Caso 1 – Terminó la prueba gratuita (lo más común).** Arriba aparece un aviso como este, y la cuenta figura como *Free trial account*:

```text
Your free trial is over, but you can still access 20+ always-free products with a full account.   [Learn more] [Upgrade]
```

(En español: *Tu prueba gratuita terminó…* con el botón **Actualizar**.) En este caso no existe la opción "volver a abrir": hay que pulsar **Upgrade / Actualizar** para convertirla en una **cuenta completa** y confirmar el medio de pago.

- La capa gratuita (*always free*) sigue aplicando igual: el curso no debería generar cargos.
- Lo que cambia es que, desde ahora, Google **puede cobrar** lo que pase de la capa gratuita. Por eso el Paso 4 (la alerta) no es opcional.

**Caso 2 – La cerraste tú (o era una cuenta de pago).**

1. La lista de cuentas muestra solo las activas: quita el filtro **Estado: Activo** para ver las cerradas.
2. Haz clic en el nombre de la cuenta cerrada.
3. Pulsa **Volver a abrir la cuenta de facturación** y confirma.
4. Si te lo pide, revisa o actualiza el medio de pago (tarjeta).

### 2B. Crear una cuenta nueva

1. Entra a [console.cloud.google.com/billing](https://console.cloud.google.com/billing) y pulsa **Crear cuenta** (o **Administrar cuentas de facturación → Crear cuenta**).
2. Ponle un nombre que reconozcas, por ejemplo `Cursos`.
3. Elige el país y la **moneda**. La moneda no se puede cambiar después, y el presupuesto del Paso 4 se escribe en esa moneda.
4. Completa el perfil de pagos y la tarjeta.

> Si es tu primera vez en Google Cloud, puede que te ofrezca la **prueba gratuita** con créditos de bienvenida. Puedes aceptarla: el curso no los gasta.

### Comprobar que la cuenta está abierta

```bash
gcloud billing accounts list
```

La cuenta debe aparecer con `OPEN = True`. Anota su `ACCOUNT_ID`.

---

## Paso 3 – Vincular la cuenta al proyecto

Desde la terminal:

```bash
gcloud billing projects link <ID_DEL_PROYECTO> --billing-account=<ID_DE_LA_CUENTA>
```

O en la consola: **Facturación → Mis proyectos**, los tres puntos (**⋮**) junto al proyecto → **Cambiar facturación** → elegir la cuenta → **Establecer la cuenta**.

### Comprobarlo en la terminal

```bash
gcloud billing projects describe <ID_DEL_PROYECTO> --format="value(billingEnabled)"
```

Debe mostrar `True`. Resultado real del `link` y de la comprobación (el ID de la cuenta está cambiado):

```text
billingAccountName: billingAccounts/012345-6789AB-CDEF01
billingEnabled: true
name: projects/how-to-mi-primer-cloud-run-job/billingInfo
projectId: how-to-mi-primer-cloud-run-job
True
```

### Comprobarlo en la consola web

Hay dos maneras:

- **Desde la facturación:** abre [console.cloud.google.com/billing/projects](https://console.cloud.google.com/billing/projects) (**Facturación → Mis proyectos**; en inglés, *My projects*). En la fila de tu proyecto, la columna **Cuenta de facturación** (*Billing account*) debe mostrar el nombre y el ID de tu cuenta. Si dice **Facturación inhabilitada** (*Billing is disabled*), el vínculo no quedó hecho.
- **Desde el proyecto:** elige tu proyecto en el selector de la barra superior de la consola y abre el menú **☰ → Facturación**. Si el proyecto tiene una cuenta vinculada, se abre directamente el resumen de esa cuenta, con su nombre en el selector **Cuenta de facturación**. Si no la tiene, aparece el mensaje *Este proyecto no tiene una cuenta de facturación* con el botón **Vincular una cuenta de facturación**.

---

## Paso 4 – Crear un presupuesto con alerta

Un **presupuesto** compara lo que gastas en el mes con un monto que tú eliges y te envía un correo al llegar a ciertos porcentajes. Elige un monto bajo: si el curso cabe en la capa gratuita, cualquier cargo es una señal de que algo quedó encendido.

> **Importante:** un presupuesto **avisa, no corta**. No detiene ningún servicio. Lo que borra los recursos es el nivel 12. Además, los costos llegan a la facturación con algunas horas de retraso, así que el correo no es instantáneo.

### Opción A – En la consola (recomendada la primera vez)

1. Entra a [console.cloud.google.com/billing](https://console.cloud.google.com/billing), elige tu cuenta y abre **Presupuestos y alertas** (en la consola en inglés: **Budgets & caps**, bajo *Cost control*).
2. Pulsa **Crear presupuesto**.
3. **Alcance**:
   - Nombre: `Curso Cloud Run`.
   - Proyectos: solo el proyecto del curso.
   - Servicios: todos.
   - Deja marcados los créditos y descuentos, para que la alerta mire el gasto real.
4. **Importe**: tipo *Importe especificado*, con un monto bajo en la moneda de tu cuenta, por ejemplo **1 USD** o **1.000 CLP**.
5. **Acciones** (umbrales): `50 %`, `90 %` y `100 %` del *gasto real*.
6. Deja marcado **Enviar alertas por correo electrónico a los administradores y usuarios de facturación**: el correo te llega a ti.
7. Pulsa **Terminar**.

### Opción B – Desde la terminal

Primero, consulta la **moneda** de tu cuenta, porque el monto se escribe en ella:

```bash
gcloud billing accounts describe <ID_DE_LA_CUENTA> --format="value(currencyCode)"
```

```text
CLP
```

La API de presupuestos se activa en el proyecto activo de `gcloud` (no tiene costo):

```bash
gcloud services enable billingbudgets.googleapis.com
```

Crear el presupuesto (cambia `1USD` por el monto y la moneda de tu cuenta, por ejemplo `1000CLP`):

```bash
gcloud billing budgets create \
    --billing-account=<ID_DE_LA_CUENTA> \
    --display-name="Curso Cloud Run" \
    --budget-amount=1USD \
    --filter-projects=projects/<ID_DEL_PROYECTO> \
    --threshold-rule=percent=0.5 \
    --threshold-rule=percent=0.9 \
    --threshold-rule=percent=1.0
```

En PowerShell, escribe el comando en una sola línea o reemplaza cada `\` del final de línea por un acento grave `` ` ``.

### Comprobar la configuración del presupuesto con alerta

```bash
gcloud billing budgets list --billing-account=<ID_DE_LA_CUENTA> --format="table(displayName,amount.specifiedAmount.units:label=MONTO,amount.specifiedAmount.currencyCode:label=MONEDA,thresholdRules.thresholdPercent.list():label=UMBRALES)"
```

Resultado real:

```text
DISPLAY_NAME                       MONTO  MONEDA  UMBRALES
Curso Cloud Run                    1000   CLP     0.5,0.9,1.0
$10 Alerta de presupuesto mensual  10     CLP     0.5,0.9,1.0,1.5
```

**Fíjate en la segunda línea:** es un presupuesto antiguo que se creó pensando en 10 dólares, pero la cuenta está en pesos chilenos, así que quedó en **10 CLP** (unos centavos de dólar). Avisaría ante cualquier cargo mínimo, pero no es lo que se quería. Por eso hay que consultar la moneda antes de escribir el monto.

No hace falta configurar a quién llegan los correos: por defecto se envían a los administradores y usuarios de la cuenta de facturación, es decir, a ti.

---

## Paso 5 – Verificar que todo quedó bien

Antes de seguir, comprueba las tres piezas: la **cuenta** está abierta, el **proyecto** usa esa cuenta y el **presupuesto** está bien configurado. Hay dos formas de hacerlo; **basta con una**:

- **Opción A – En la terminal:** más precisa, muestra los valores exactos.
- **Opción B – En la consola web:** más visual, en el navegador.

### Opción A – En la terminal

En PowerShell, guarda primero tus datos en dos variables para no repetirlos:

```powershell
$P = "<ID_DEL_PROYECTO>"
$C = "<ID_DE_LA_CUENTA>"
```

(En bash: `P="<ID_DEL_PROYECTO>"` y `C="<ID_DE_LA_CUENTA>"`.)

> **nota:** Las variables duran mientras la terminal esté abierta: si abres otra, vuelve a definirlas. No se guardan en ningún archivo ni cambian nada en Google Cloud. Para ver si siguen definidas, escribe `$P` y `$C`: si no muestran nada, se perdieron.

**1. La cuenta de facturación está abierta y en qué moneda**

```bash
gcloud billing accounts describe $C --format="table(displayName,open,currencyCode)"
```

```text
DISPLAY_NAME              OPEN  CURRENCY_CODE
Mi cuenta de facturación  True  CLP
```

**2. El proyecto usa esa cuenta**

```bash
gcloud billing projects describe $P --format="table(projectId,billingEnabled,billingAccountName)"
```

```text
PROJECT_ID                      BILLING_ENABLED  BILLING_ACCOUNT_NAME
how-to-mi-primer-cloud-run-job  True             billingAccounts/012345-6789AB-CDEF01
```

**3. El presupuesto existe, con el monto, los umbrales y el proyecto correctos**

```bash
gcloud billing budgets list --billing-account=$C --filter="displayName='Curso Cloud Run'" --format="table(displayName,amount.specifiedAmount.units:label=MONTO,amount.specifiedAmount.currencyCode:label=MONEDA,thresholdRules.thresholdPercent.list():label=UMBRALES,budgetFilter.projects.list():label=PROYECTOS)"
```

```text
DISPLAY_NAME     MONTO  MONEDA  UMBRALES     PROYECTOS
Curso Cloud Run  1000   CLP     0.5,0.9,1.0  projects/123456789012
```

La columna `PROYECTOS` muestra el **número** del proyecto, no su ID: Google los guarda así. Para comprobar que es el tuyo:

```bash
gcloud projects describe $P --format="value(projectNumber)"
```

Resultados reales; el ID de la cuenta y el número del proyecto están cambiados.

#### Qué revisar en cada salida

| Comprobación                    | Valor esperado                              | Si no coincide                                                  |
| -------------------------------- | ------------------------------------------- | --------------------------------------------------------------- |
| `OPEN` de la cuenta            | `True`                                    | Volver al **Paso 2**                                      |
| `BILLING_ENABLED` del proyecto | `True`                                    | Volver al **Paso 3**                                      |
| `BILLING_ACCOUNT_NAME`         | `billingAccounts/` + el ID de tu cuenta   | Volver al **Paso 3** y vincular la cuenta correcta        |
| `MONEDA` del presupuesto       | La misma que `CURRENCY_CODE` de la cuenta | Borrar el presupuesto y crearlo de nuevo con la moneda correcta |
| `MONTO`                        | Un monto bajo (1 USD, 1.000 CLP…)          | Editarlo en la consola                                          |
| `UMBRALES`                     | `0.5,0.9,1.0` (50 %, 90 % y 100 %)        | Editarlo en la consola                                          |
| `PROYECTOS`                    | `projects/` + el número de tu proyecto   | Editar el alcance en la consola                                 |

### Opción B – En la consola web

En [console.cloud.google.com/billing](https://console.cloud.google.com/billing):

| Dónde                                                                      | Qué debes ver                                                                                                                                                                                     | Equivale a                                                       |
| --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **Administrar cuentas de facturación** (*Manage billing accounts*) | Tu cuenta en la lista con el filtro **Estado: Activo**                                                                                                                                       | Comprobación 1 (`OPEN = True`)                                |
| **Resumen** (*Overview*) de la cuenta                               | Ya **no** aparece el aviso de la prueba gratuita terminada, y el costo del mes es `$0`                                                                                                     | Comprobación 1                                                  |
| **Mis proyectos** (*My projects*)                                   | Tu proyecto, con el nombre y el ID de tu cuenta en la columna **Cuenta de facturación**                                                                                                     | Comprobación 2 (`BILLING_ENABLED` y `BILLING_ACCOUNT_NAME`) |
| **Presupuestos y alertas** (*Budgets & caps*)                       | `Curso Cloud Run`, con el monto en tu moneda y el gasto actual en 0 %                                                                                                                            | Comprobación 3                                                  |
| Dentro de `Curso Cloud Run`                                               | **Alcance** (*Scope*): solo tu proyecto. **Umbrales** (*Thresholds*): 50 %, 90 % y 100 %. **Notificaciones**: marcado el correo a administradores y usuarios de facturación | Comprobación 3 (`UMBRALES` y `PROYECTOS`)                   |

En la consola, el proyecto aparece con su **nombre** y su **ID**, no con el número que muestra `gcloud`.

> **Los correos solo llegan si hay gasto.** No hay forma de enviar una alerta de prueba, así que no esperes recibir nada ahora. Si un día llega un correo de *Curso Cloud Run*, revisa qué quedó encendido y ejecuta el nivel 12.

## Paso 6 – Ya puedes empezar el nivel 5

El script del nivel 5 comprueba la facturación antes de hacer nada:

```powershell
.\ejercicios\nivel_05\preparar_gcp.ps1
```

---

## Al terminar el curso

| Quieres…                           | Haz esto                                                                                                                          |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Borrar todo lo que creó el curso   | Ejecutar el **nivel 12** y revisar que sus listados salgan vacíos                                                          |
| Además, dejar de pagar el proyecto | **Facturación → Mis proyectos → ⋮ → Inhabilitar facturación**, o `gcloud billing projects unlink <ID_DEL_PROYECTO>` |
| Borrar el proyecto entero           | `gcloud projects delete <ID_DEL_PROYECTO>` (queda 30 días en papelera y luego se elimina)                                      |
| Mantener el presupuesto             | No hace falta borrarlo: no tiene costo y te seguirá avisando                                                                     |

Si quitas la facturación del proyecto, la próxima vez que quieras practicar vuelve al **Paso 3** y verifica con el **Paso 5**.
