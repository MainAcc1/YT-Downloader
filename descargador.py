from yt_dlp import YoutubeDL
def pedir_url():
    enlace = input("URL: ")
    if enlace.startswith(("https://www.youtube.com/", "https://youtu.be/", "youtube.com/")):
        print("Es un enlace de youtube")
        return enlace
    else:
        print("NO es un enlace de youtube.")
        return pedir_url()

def elegir_formato():
    while(True):
        print("1. Video(mp4)")
        print("2. Audio (mp3)")
        num = int(input("Elige un formato(1 o 2): "))
        if num == 1 or num == 2:
            return num
        else:
            print("Error, numero invalido.")
def descargar_video():
   url_valida = pedir_url()
   opcion = elegir_formato()
   titulo = input("Introduce el nombre del archivo: ")
   if opcion == 1:
        ydl_opts = {
            "format": "best",
            "outtmpl": f"{titulo}.%(ext)s",
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url_valida])
   elif opcion == 2:
        ydl_opts = {
            "format": "bestaudio",
            "outtmpl": f"{titulo}.%(ext)s",
            "noplaylist": True
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url_valida])

descargar_video()