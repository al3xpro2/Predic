import subprocess
import time
from pyngrok import ngrok

def iniciar_app():
    print("👨‍🍳 Entrenando el modelo en la cocina (src/train.py)...")
    subprocess.run(["python", "src/train.py"])
    
    # IMPORTANTE: Pega tu token real entre las comillas en la línea de abajo
    ngrok.set_auth_token("3ENx0cEAJCj21AMfLIoUdxoSxfQ_6N6nr1MwyD7EjMQ34Der1") 
    
    print("🏪 Abriendo el salón (Streamlit)...")
    port = 8501
    # Iniciamos Streamlit en un proceso de fondo
    streamlit_process = subprocess.Popen(["py", "-m", "streamlit", "run", "app/app.py", "--server.port", str(port)])
    # Le damos 3 segundos para que cargue bien
    time.sleep(3) 
    
    # Llamamos al repartidor (Ngrok) para que nos dé una URL pública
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