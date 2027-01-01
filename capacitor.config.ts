import type { CapacitorConfig } from "@capacitor/cli";

// App de Android de Prismal Mesh.
// Empaqueta el export estático de Prismal-Mesh-Web en dist-web/ (catálogo, precios y stock se
// siguen cargando en vivo desde Supabase). Mercado Pago se abre en Chrome Custom Tabs
// (@capacitor/browser) y regresa a la app mediante Android App Links.
const config: CapacitorConfig = {
  appId: "com.prismalmesh.tienda",
  appName: "Prismal Mesh",
  webDir: "dist-web",
  backgroundColor: "#0E0E10",
  server: {
    androidScheme: "https",
    errorPath: "error.html",
  },
  android: {
    allowMixedContent: false,
  },
  plugins: {
    SplashScreen: {
      launchShowDuration: 600,
      launchAutoHide: true,
      backgroundColor: "#0E0E10",
      showSpinner: false,
    },
    SystemBars: {
      insetsHandling: "css",
      style: "DARK",
    },
  },
};

export default config;
