# Guía Rápida: Cuentas de Facturación en Google Cloud (GCP)

En Google Cloud Platform (GCP), la facturación no está ligada directamente a tu correo electrónico ni a un servidor individual, sino a una estructura jerárquica diseñada para separar **quién paga** de **quién usa los recursos**.

---

## 1. ¿En qué consisten y cómo se relacionan?

Para entender cómo cobra Google Cloud, imagina una cadena de cuatro niveles donde cada pieza cumple un rol específico:

```text
[ Perfil de Pagos de Google ]  -->  (Tarjeta de crédito / Datos fiscales)
             │
             ▼
[ Cuenta de Facturación ]      -->  (Billetera o centro de costos en GCP)
             │
             ├──► [ Proyecto A ] ──► (Máquinas Virtuales, Bases de Datos, APIs)
             └──► [ Proyecto B ] ──► (Buckets de Storage, Cloud Functions)
```

1. **Perfil de Pagos de Google:** Es tu entidad legal/financiera en el ecosistema de Google (`payments.google.com`). Contiene tu tarjeta de crédito, cuenta bancaria y dirección de facturación.
2. **Cuenta de Facturación (Billing Account):** Es la "billetera" dentro de GCP que define **quién paga** por un conjunto de recursos. Una sola cuenta de facturación puede pagar por uno o cientos de proyectos.
3. **Proyectos (Projects):** Son los contenedores lógicos donde viven tus aplicaciones y configuraciones. **Un proyecto solo puede estar vinculado a una cuenta de facturación a la vez.**
4. **Recursos (Resources):** Son los servicios concretos que consumes (una VM, un clúster, almacenamiento). **Los recursos nunca se asocian directamente a una cuenta de facturación**; heredan automáticamente la cuenta asignada al proyecto al que pertenecen.

> **Regla de oro:** Si un proyecto no tiene una cuenta de facturación activa vinculada, sus recursos de pago se detienen y no podrás encender ni crear servicios nuevos en él.

---

## 2. Cómo asociar y cambiar la facturación en un proyecto

Puedes mover un proyecto de una cuenta de facturación a otra en cualquier momento sin perder tus datos ni apagar tus servicios (siempre que la nueva cuenta esté activa).

### Vincular o cambiar la cuenta de un proyecto
1. Entra a la consola de GCP y abre el menú lateral (**☰**) > **Facturación**.
2. Selecciona **Mis proyectos**.
3. Busca el proyecto en la lista y haz clic en los tres puntos (**⋮**) en la columna *Acciones*.
4. Selecciona **Cambiar facturación**.
5. Elige la cuenta de facturación deseada en el menú desplegable y haz clic en **Establecer la cuenta**.

### Pausar gastos de un proyecto (Inhabilitar facturación)
Si quieres detener los costos de un proyecto temporalmente sin borrarlo:
1. En **Facturación > Mis proyectos**, haz clic en los tres puntos (**⋮**) junto al proyecto.
2. Selecciona **Inhabilitar facturación** y confirma.
3. *Efecto inmediato:* Todos los recursos de pago se apagan al instante. Para reanudarlo en el futuro, sigue los pasos anteriores para volver a vincularle una cuenta.

---

## 3. Cómo administrar tus Cuentas de Facturación

Desde **Facturación > Administra cuentas de facturación** puedes controlar el ciclo de vida de tus cuentas:

| Acción | ¿Se puede hacer? | Detalles y consideraciones |
| :--- | :---: | :--- |
| **Crear una cuenta nueva** | Sí | Permite separar gastos (ej. *Personal*, *Empresa*, *Cliente X*). Google aplica un límite de seguridad de cuentas activas por usuario (usualmente de 3 a 5). |
| **Cerrar una cuenta** | Sí | Detiene todos los proyectos asociados a ella de golpe. Se cobra el saldo pendiente hasta ese momento y deja de generar cargos nuevos. |
| **Reabrir una cuenta** | Sí | En la lista de cuentas, quita el filtro `Estado: Activo` para ver las cerradas, entra en ella y pulsa **Volver a abrir la cuenta de facturación**. |
| **Eliminar / Borrar** | **No** | Por normativa fiscal y de auditoría, las cuentas creadas nunca se borran del historial, aunque estén cerradas y sin tarjetas vinculadas. |

---

## 4. Buenas prácticas esenciales

* **Crea alertas de presupuesto:** En **Facturación > Presupuestos y alertas**, configura notificaciones por correo al alcanzar el 50%, 90% y 100% de tu gasto mensual esperado. *(Nota: las alertas avisan, no cortan el servicio automáticamente).*
* **Usa etiquetas (Labels) en tus recursos:** Si varios equipos o aplicaciones comparten un mismo proyecto, asigna etiquetas (ej. `entorno:produccion`, `equipo:datos`) a tus recursos para desglosar los costos en los reportes de facturación.
* **Controla los permisos (IAM):** No des acceso de *Administrador de cuentas de facturación* a todos los desarrolladores; otórgales únicamente el rol de *Usuario de cuenta de facturación* para que puedan vincular proyectos sin modificar métodos de pago.