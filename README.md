# Prismal Mesh — App Android

App Android de la tienda **Prismal Mesh** (<https://prismalmesh.com>), hecha con [Capacitor 8](https://capacitorjs.com/).
Empaqueta el export estático de `Prismal-Mesh-Web` en `www/` para arranque instantáneo y navegación offline con caché, mientras catálogo, precios, stock y pedidos se sincronizan en vivo con Supabase.

| Dato | Valor |
|---|---|
| Nombre | Prismal Mesh |
| ID de paquete (appId) | `com.prismalmesh.tienda` (debug usa `.debug`) |
| Versión | 1.1.0 (`versionCode 2`) |
| Android mínimo | 7.0 (API 24) · Target SDK 36 |
| Correo oficial | prismalmesh@gmail.com |
| Sitio / backend | repo `Prismal-Mesh-Web` (Next.js + Supabase + Openpay) |

> ⚠️ **El `appId` (`com.prismalmesh.tienda`) y la llave de subida (`prismal-mesh-upload.jks`) no se pueden cambiar después de publicar en Google Play.**

## Cómo funciona (v1.1+)

- **Bundle local (`www/`):** `scripts/sync-web.sh` compila `Prismal-Mesh-Web` (`output: "export"`) y lo empaqueta en `dist-web/` para carga instantánea sin depender de `server.url` en producción.
- **Pago con Openpay (Chrome Custom Tabs + App Links):** el Botón de pago de Openpay se abre con `@capacitor/browser` (soporta 3-D Secure de bancos mexicanos, efectivo Paynet y SPEI) y regresa a la app mediante Android App Links (`/gracias/`, `/pendiente/`, `/cancelado/`).
- **Botón Atrás y compartir nativo:** `@capacitor/app` maneja el botón/gesto Atrás (cierra carrito/galería → `history.back()` → sale en portada) y `@capacitor/share` permite compartir productos directo a WhatsApp/redes.
- **Seguridad móvil y API 36:** `allowBackup="false"`, `usesCleartextTraffic="false"`, `network_security_config.xml`, R8 (`minifyEnabled true` + `shrinkResources true`) y `SystemBars` (`insetsHandling: "css"`) para Android 15/16 edge-to-edge.

## Compilar en tu computadora

Requisitos: Node 22+, JDK 21 y Android SDK (API 36).

```bash
npm install
WEB_DIR=../Prismal-Mesh-Web npm run sync:web
cd android && ./gradlew testDebugUnitTest lintDebug bundleRelease
# AAB sin firmar en: android/app/build/outputs/bundle/release/app-release.aab
```

## Publicar una nueva versión en Google Play

1. Sube `versionCode` (+1) y `versionName` en `android/app/build.gradle` (y `version` en `package.json`).
2. En **Actions → Android → Run workflow**, descarga el artefacto **prismal-mesh-aab** (`prismal-mesh-sin-firmar.aab`).
3. Fírmalo localmente con tu llave de subida `prismal-mesh-upload.jks` (la misma usada desde v1.0):
   ```bash
   jarsigner -keystore prismal-mesh-upload.jks \
     -sigalg SHA256withRSA -digestalg SHA-256 \
     prismal-mesh-sin-firmar.aab prismalmesh
   jarsigner -verify -strict prismal-mesh-sin-firmar.aab
   ```
   *(Si prefieres firma automática en GitHub Actions, guarda los 4 secretos `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` y `ANDROID_KEY_PASSWORD` en Settings → Secrets).*
4. **Android App Links:** en Google Play Console → *Configuración → Firma de apps*, copia la huella **SHA-256 del certificado de firma de la app** y agrégala a `Prismal-Mesh-Web/public/.well-known/assetlinks.json`.
5. **Prueba obligatoria antes de enviar a Producción:** completa una compra de prueba con Openpay (Sandbox) desde un teléfono Android verificando Chrome Custom Tabs, 3-D Secure, retorno por App Link a `/gracias/`, limpieza del carrito y descuento de stock.

## Actualizar íconos o logo

Reemplaza `brand/logo-mark-original.png` y `brand/logo-full-dark.png`, luego:

```bash
pip install pillow
npm run icons
WEB_DIR=../Prismal-Mesh-Web npm run sync:web
```
