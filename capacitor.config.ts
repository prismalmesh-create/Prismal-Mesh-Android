import type { CapacitorConfig } from "@capacitor/cli";

// App de Android de Prismal Mesh.
// La app abre la tienda publicada en https://prismalmesh.com dentro de un WebView.
// Así, cada cambio de la tienda (productos, precios, diseño) se ve en la app sin publicar
// una versión nueva en Google Play. Si no hay internet, se muestra www/error.html.
const config: CapacitorConfig = {
  appId: "com.prismalmesh.tienda",
  appName: "Prismal Mesh",
  webDir: "www",
  backgroundColor: "#0E0E10",
  server: {
    url: "https://prismalmesh.com",
    errorPath: "error.html",
    // Sitios que se abren DENTRO de la app. Cualquier otro enlace se abre en el navegador.
    // Mercado Pago hace falta para pagar sin salir de la app.
    allowNavigation: [
      "prismalmesh.com",
      "*.prismalmesh.com",
      "*.mercadopago.com",
      "*.mercadopago.com.mx",
      "*.mercadolibre.com",
      "*.mercadolibre.com.mx",
      "*.mlstatic.com",
    ],
  },
  android: {
    allowMixedContent: false,
  },
  plugins: {
    SplashScreen: {
      launchShowDuration: 1500,
      launchAutoHide: true,
      backgroundColor: "#0E0E10",
      showSpinner: false,
    },
    StatusBar: {
      style: "DARK",
      backgroundColor: "#0E0E10",
    },
  },
};

export default config;
