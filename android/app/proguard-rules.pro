# Reglas ProGuard / R8 para Capacitor 8 y WebView.

-keepattributes *Annotation*,Signature,InnerClasses,EnclosingMethod,SourceFile,LineNumberTable

# Preservar el bridge de Capacitor y los métodos anotados de los plugins (@CapacitorPlugin / @PluginMethod).
-keep class com.getcapacitor.** { *; }
-keep @com.getcapacitor.annotation.CapacitorPlugin class * { *; }
-keepclasseswithmembers class * {
    @com.getcapacitor.PluginMethod <methods>;
}
-keepclassmembers class * {
    @android.webkit.JavascriptInterface <methods>;
}

# Preservar plugins oficiales de Capacitor (App, Browser, Share, SplashScreen).
-keep class com.capacitorjs.plugins.** { *; }

# Evitar advertencias de Cordova embebido en capacitor-android.
-dontwarn org.apache.cordova.**
