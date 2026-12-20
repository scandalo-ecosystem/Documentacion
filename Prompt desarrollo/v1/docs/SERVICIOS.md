# Servicios en la nube — configuración desde Chrome

La IA configura los servicios con **Claude in Chrome** (Claude Code iniciado con `claude --chrome`), en el Chrome del usuario y con sus sesiones abiertas. Las consolas de estos servicios cambian seguido: los pasos de abajo son una guía y manda lo que muestra la página. Si algo no coincide, se anota en `ESTADO.md`.

## Reglas para todos los servicios

- **Plan gratuito siempre.** Si un paso pide tarjeta, un plan pago o cargar saldo, la IA se detiene y avisa al celular.
- **Inicios de sesión:** los hace el usuario, con su contraseña, su 2FA y los CAPTCHA. La IA espera y sigue cuando el usuario le avisa.
- **Aceptar términos o crear una cuenta:** la IA pregunta antes.
- **Valores públicos** (URL del proyecto de Supabase, clave pública `anon` o `publishable`, ID de cliente de Google, URL de los servicios): la IA los puede copiar en la configuración y en `.env.example` como ejemplo.
- **Secretos** (clave `service_role` o `secret`, contraseña de la base, cadena de conexión con contraseña, clave de DeepSeek, clave SMTP de Brevo, secreto OAuth de Google, secreto JWT): **los carga el usuario**. La IA le dice exactamente dónde encontrar cada uno y dónde pegarlo: el `.env` local, las variables de entorno de Render o las de Vercel. Nunca los lee, ni los escribe, ni los pide en el chat.
- **Organización de GitHub:** `scandalo-ecosystem`. Todo es privado.
- Cada servicio terminado se registra en la tabla del final, con su URL y la fecha.

## 1. GitHub (organización scandalo-ecosystem)

| Paso | Quién |
|---|---|
| Crear los repositorios privados `scandalo-workspace`, `scandalo-backend`, `scandalo-ocr` y `scandalo-web` (nombres propuestos; confirmar con el usuario la primera vez). | IA, con `gh` o desde Chrome |
| Proteger `main`: PR obligatorio y CI verde. | IA |
| Activar Dependabot y el escaneo de secretos (gratuitos). | IA |
| Iniciar sesión en `gh` (`gh auth login`). | Usuario |

## 2. Supabase (proyecto de desarrollo)

| Paso | Quién |
|---|---|
| Crear el proyecto `scandalo-dev` en el plan gratuito, región **South America (São Paulo)**. La contraseña de la base la genera y la guarda el usuario. | IA prepara, usuario confirma |
| Storage: bucket privado `comprobantes`, con límite de 10 MB por archivo y tipos JPG, PNG y PDF. | IA |
| Storage: bucket privado `platos` para las fotos de los platos, con límite de 10 MB y tipos JPG y PNG. | IA |
| Auth: correo con confirmación obligatoria; URL del sitio y de redirección a la URL de Vercel de desarrollo y a `http://localhost:4200`. | IA |
| Auth: proveedor Google con el ID de cliente (público) y el secreto (lo pega el usuario). | IA y usuario |
| Auth: SMTP propio con Brevo (servidor y usuario: IA; clave: usuario). | IA y usuario |
| Rol de PostgreSQL del backend con `bypassrls` y RLS activado sin políticas: se crean con las **migraciones**, no a mano. | IA (código) |

## 3. Render (backend y OCR)

| Paso | Quién |
|---|---|
| Conectar Render con la organización de GitHub (autorización OAuth). | Usuario aprueba |
| Servicio web `scandalo-backend` desde Docker, plan **Free**, región más cercana a São Paulo que ofrezca Render (hoy, Virginia, en el este de Estados Unidos), chequeo de salud en `/estado`. | IA |
| Servicio web `scandalo-ocr`, plan **Free**: en desarrollo es un servicio web que el backend despierta (Arquitectura 4.1). | IA |
| Variables de entorno: los nombres los carga la IA; los valores secretos, el usuario. | IA y usuario |

Límites del plan gratuito: 512 MB y 0,1 CPU por servicio, suspensión a los 15 minutos sin uso y 750 horas por mes entre todos los servicios. La prueba técnica de la iteración 0 mide si docTR y Spring Boot entran. Si no entran, **no se paga**: se avisa con opciones (correr el OCR en local durante el desarrollo, aceptar más demora o pagar una instancia).

## 4. Vercel (web)

| Paso | Quién |
|---|---|
| Importar `scandalo-web` desde GitHub en el plan **Hobby** (para desarrollo). | IA, con OK del usuario la primera vez |
| Variables públicas: URL de la API y de Supabase, clave pública. | IA |
| Sin dominio propio: se usa la URL `*.vercel.app` (scandalo.com.ar es solo parte del plan). | — |

## 5. Google Cloud (ingreso con Google)

| Paso | Quién |
|---|---|
| Crear el proyecto `scandalo-dev`. | IA, con OK del usuario |
| Pantalla de consentimiento OAuth: externa, **en modo de prueba**, con los correos del equipo como usuarios de prueba. | IA |
| Cliente OAuth de tipo aplicación web con la URL de callback que indica Supabase. | IA |
| Copiar el secreto del cliente en Supabase. | Usuario |

## 6. DeepSeek (IA)

| Paso | Quién |
|---|---|
| Crear la cuenta en la plataforma de DeepSeek. | Usuario |
| **Cargar saldo:** es un pago. Lo decide y lo hace el usuario; con pocos dólares alcanza para todo el desarrollo (Costos estima USD 0,69 por mes con 10 locales). | Usuario |
| Crear la clave de API y pegarla en el `.env` local y en Render. | Usuario |
| Mientras no haya clave, el adaptador de IA se prueba con un **doble de prueba** (respuestas JSON guardadas). | IA |

## 7. Brevo (correo)

| Paso | Quién |
|---|---|
| Crear la cuenta gratuita (300 correos por día) y verificar el correo remitente. | Usuario |
| Generar la clave SMTP y pegarla en Supabase y en Render. | Usuario |
| Plantillas de verificación, recuperación, invitación y resumen diario de alertas, con los textos del Manual. | IA |

## 8. Registro de servicios configurados

| Servicio | Recurso | URL o identificador (público) | Fecha | Notas |
|---|---|---|---|---|
| | | | | |
