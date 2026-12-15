---
paths:
  - "scandalo-web/**"
---
# Reglas de la aplicación web (Angular)

- Componentes standalone; servicios inyectables para la API; un **interceptor** agrega el JWT y redirige al ingreso si la sesión venció; **guardas de ruta** por rol y plan (solo experiencia: el backend vuelve a controlar).
- Las pantallas siguen `docs/pantallas/` (Figma) y los pasos del Manual de usuario. Menú lateral: Dashboard, Facturas, Insumos, Menú, Proveedores, Reportes y alertas. Textos y mensajes **tal cual** la especificación.
- Diseño adaptable: el celular usa la cámara desde el navegador para fotografiar comprobantes.
- Sin cálculos de costos ni márgenes en la web: los hace el backend. La web solo formatea (pesos argentinos, separador de miles con punto y decimales con coma).
- Ingreso con Google por Supabase Auth directo; ingreso con correo por `POST /auth/ingresar` del backend.
- Pruebas: Vitest para componentes y servicios; Playwright para los CP punta a punta (corren en los PR, no en cada commit).
