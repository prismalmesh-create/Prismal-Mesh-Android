# Prismal Mesh — App Android

App Android de la tienda **Prismal Mesh** (<https://prismalmesh.com>), hecha con [Capacitor 8](https://capacitorjs.com/).
La app es un contenedor nativo que abre la tienda web, así que **cualquier cambio que se publique en el sitio aparece en la app sin volver a publicar la app**.

| Dato | Valor |
|---|---|
| Nombre | Prismal Mesh |
| ID de paquete (appId) | `com.prismalmesh.tienda` |
| Versión | 1.0 (versionCode 1) |
| Android mínimo | 7.0 (API 24) |
| Correo oficial | prismalmesh@gmail.com |
| Sitio / backend | repo `Prismal-Mesh-Web` (Next.js + Supabase + Mercado Pago) |

> ⚠️ **El `appId` (`com.prismalmesh.tienda`) no se puede cambiar después de publicar en Google Play.**

## Cómo funciona

- `capacitor.config.ts` apunta la app a `https://prismalmesh.com` (`server.url`).
- `www/index.html` es una pantalla de carga con la marca que redirige al sitio; `www/error.html` se muestra si no hay internet (botón *Reintentar*).
- `allowNavigation` permite que la app navegue dentro de prismalmesh.com y de Mercado Pago (`*.mercadopago.com(.mx)`, `*.mercadolibre.com(.mx)`, `*.mlstatic.com`) para que el pago de Checkout Pro funcione dentro de la app. Cualquier otro enlace externo se abre en el navegador del teléfono.
- Íconos, ícono adaptable, pantalla de carga y gráficos de Google Play se generan del logo oficial con `scripts/make-icons.py`.

## Obtener el APK (sin instalar nada)

1. En GitHub abre la pestaña **Actions** → workflow **Android**.
2. Se ejecuta solo en cada push a `main`. También puedes darle **Run workflow**.
3. Al terminar, descarga el artefacto **prismal-mesh-debug-apk** (zip con `app-debug.apk`).
4. Pásalo al teléfono e instálalo (hay que permitir "instalar apps de orígenes desconocidos").

Ese APK es de **prueba** (firmado con la llave debug). Para Google Play se necesita el AAB firmado (abajo).

## Compilar en tu computadora

Requisitos: Node 22+, JDK 21 y Android Studio (o el SDK de Android).

```bash
npm install
npm run sync          # npx cap sync android
npm run open          # abre el proyecto en Android Studio
# o por línea de comandos:
cd android && ./gradlew assembleDebug
# APK en android/app/build/outputs/apk/debug/app-debug.apk
```

## Publicar en Google Play

1. **Cuenta de desarrollador de Google Play** (pago único de 25 USD) a nombre de Prismal Mesh.
2. **Crear la llave de firma una sola vez** y guardarla en un lugar seguro (respaldo en dos sitios). Si se pierde, no se podrá actualizar la app:
   ```bash
   keytool -genkeypair -v -keystore prismal-release.jks -alias prismal \
     -keyalg RSA -keysize 2048 -validity 10000
   ```
   **Nunca subas el `.jks` al repositorio** (ya está en `.gitignore`).
3. En GitHub → *Settings → Secrets and variables → Actions* crea estos 4 secretos:

   | Secreto | Contenido |
   |---|---|
   | `ANDROID_KEYSTORE_BASE64` | `base64 -w0 prismal-release.jks` |
   | `ANDROID_KEYSTORE_PASSWORD` | contraseña del keystore |
   | `ANDROID_KEY_ALIAS` | `prismal` (el alias que usaste) |
   | `ANDROID_KEY_PASSWORD` | contraseña de la llave |

4. En **Actions → Android → Run workflow** marca `release` (o sube una etiqueta `v1.0`). Descarga **prismal-mesh-release-aab** y súbelo en Play Console (se recomienda activar *Play App Signing*).
5. Material de la ficha en `brand/`: `play-store-icon-512.png` (ícono 512×512) y `play-feature-graphic-1024x500.png` (gráfico de funciones). Las capturas de pantalla las tomas desde el teléfono.
6. Play Console pedirá: política de privacidad (URL pública), formulario de seguridad de datos, clasificación de contenido y país de distribución.

### Para cada nueva versión
Sube `versionCode` (+1) y ajusta `versionName` en `android/app/build.gradle` antes de generar el AAB.

### Aviso sobre las políticas de Google Play
Google puede rechazar apps que son solo un envoltorio de un sitio web ("funcionalidad mínima"). Esta app tiene identidad propia, tienda con pagos y una experiencia móvil dedicada, pero si Play la observa, el siguiente paso sería añadir funciones nativas (notificaciones push, seguimiento de pedidos, etc.). Conviene tener la política de privacidad lista desde el primer envío.

## Probar el pago con Mercado Pago (pendiente de verificar)

El pago se abre dentro de la app (WebView). Antes de publicar, prueba una compra completa con las **tarjetas de prueba** de Mercado Pago (modo sandbox) y confirma que:
- se abre Checkout Pro, se puede pagar y la app regresa a la tienda;
- el pedido queda como pagado y el stock baja (webhook `mp-webhook`).

Si algún método de pago (por ejemplo apps bancarias o 3DS) no regresara bien a la app, se resuelve con un esquema de retorno (deep link) — avísame y lo agrego.

## Actualizar íconos o logo

Reemplaza `brand/logo-mark-original.png` y `brand/logo-full-dark.png`, luego:

```bash
pip install pillow
npm run icons
npm run sync
```

## Estructura

```
capacitor.config.ts     configuración de la app (URL, permisos de navegación, splash)
www/                    pantalla de carga y pantalla sin conexión
android/                proyecto nativo Android (Gradle)
brand/                  logos originales y gráficos para Google Play
scripts/make-icons.py   generador de íconos y splash
.github/workflows/      compilación automática (APK debug / AAB firmado)
```
