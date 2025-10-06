import yt_dlp
import os

def seleccionar_y_descargar():
    """
    Función principal que pide una URL, muestra las resoluciones disponibles,
    permite al usuario elegir una y la descarga en formato WebM.
    """
    # --- 1. OBTENER INFORMACIÓN DEL USUARIO ---
    url = input("🔗 Pega la URL del video de YouTube: ")
    if not url:
        print("❌ No ingresaste una URL. Saliendo del programa.")
        return

    ruta_descarga = r'C:\Users\alejandroparra.JEINC\Documents\BotParDescargarV'
    print(f"📁 Las descargas se guardarán en: {ruta_descarga}")

    try:
        # --- 2. OBTENER LA LISTA DE FORMATOS DISPONIBLES ---
        ydl_opts_info = {'noplaylist': True}
        with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
            info_dict = ydl.extract_info(url, download=False)

        opciones_filtradas = []
        for f in info_dict['formats']:
            if f.get('vcodec') != 'none' and f.get('height') is not None and f.get('filesize') is not None:
                filesize_mb = f['filesize'] / (1024 * 1024)
                opciones_filtradas.append({
                    'format_id': f['format_id'],
                    'height': f['height'],
                    'ext': f['ext'],
                    'filesize_mb': filesize_mb
                })
        
        if not opciones_filtradas:
            print("❌ No se encontraron formatos de video válidos para descargar.")
            return

        # --- 3. MOSTRAR LAS OPCIONES AL USUARIO ---
        print("\n--- RESOLUCIONES DISPONIBLES ---")
        for i, opt in enumerate(opciones_filtradas):
            print(f"  [{i+1}] {opt['height']}p - ({opt['ext']}) - {opt['filesize_mb']:.2f} MB aprox.")
        print("---------------------------------\n")

        # --- 4. DEJAR QUE EL USUARIO ELIJA ---
        while True:
            try:
                eleccion = int(input("🔢 Elige el número de la resolución que quieres descargar: "))
                if 1 <= eleccion <= len(opciones_filtradas):
                    opcion_elegida = opciones_filtradas[eleccion - 1]
                    break
                else:
                    print("❌ Número fuera de rango. Inténtalo de nuevo.")
            except ValueError:
                print("❌ Entrada no válida. Por favor, introduce solo el número.")

        # --- 5. DESCARGAR LA OPCIÓN SELECCIONADA ---
        print(f"\n✅ Has elegido: {opcion_elegida['height']}p. Iniciando descarga...")

        ydl_opts_descarga = {
            'format': f"{opcion_elegida['format_id']}+bestaudio",
            'outtmpl': os.path.join(ruta_descarga, '%(title)s - %(height)sp.%(ext)s'),
            'noplaylist': True,
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'webm', # <<--- CAMBIO PRINCIPAL: AHORA EL VIDEO FINAL SERÁ .WEBM
            }]
        }

        with yt_dlp.YoutubeDL(ydl_opts_descarga) as ydl:
            ydl.download([url])
        
        print("\n🎉 ¡Descarga completada con éxito! 🎉")

    except Exception as e:
        print(f"\n😞 Ocurrió un error: {e}")

# Ejecutar la función principal
if __name__ == "__main__":
    seleccionar_y_descargar()