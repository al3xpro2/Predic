import subprocess
import time
import os
import sys
from pyngrok import ngrok

def iniciar_app():
    print("👨‍🍳 Entrenando el modelo en la cocina (src/train.py)...")
    # Usamos sys.executable para asegurar compatibilidad en Windows/Mac/Linux
    subprocess.run([sys.executable, "src/train.py"])
    
    # IMPORTANTE: Obtenemos el token desde las variables de entorno por seguridad
    token = os.getenv("NGROK_TOKEN")
    if token:
        ngrok.set_auth_token(token)
    else:
        print("⚠️ Advertencia: No se encontró el token de Ngrok en las variables de entorno.")
        print("Recuerda configurarlo en tu terminal antes de correr este script.")
    
    print("🏪 Abriendo el salón (Streamlit)...")
    port = 8501
    
    # Iniciamos Streamlit en un proceso de fondo de manera multiplataforma
    streamlit_process = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app/app.py", "--server.port", str(port)])
    
    # Le damos 3 segundos para que cargue bien
    time.sleep(3) 
    
    # Llamamos a Ngrok para que nos dé una URL pública
    public_url = ngrok.connect(port).public_url
    
    print("\n" + "="*60)
    print(f"🚀 ¡APLICACIÓN DESPLEGADA EXITOSAMENTE!")
    print(f"🔗 URL Pública para tu profesor: {public_url}")
    print("="*60 + "\n")
    print("Presiona Ctrl+C en esta consola para apagar el servidor cuando termines.")
    
    try:
        streamlit_process.wait()
    except KeyboardInterrupt:
        print("\nCerrando la aplicación y apagando Ngrok...")
        ngrok.kill()
        streamlit_process.terminate()

if __name__ == "__main__":
    iniciar_app()