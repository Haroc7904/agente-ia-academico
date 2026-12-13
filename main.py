"""
Módulo principal del Agente de IA Académico.
Desarrollado por: Hawer
Fecha: 2026
Propósito: Interfaz base para interactuar con modelos locales (Ollama).
"""

def saludar_al_usuario(nombre: str) -> str:
    """
    Saluda al usuario de manera formal.
    
    Args:
        nombre (str): El nombre del usuario.
        
    Returns:
        str: Un mensaje de bienvenida personalizado.
    """
    return f"¡Bienvenido al sistema, {nombre}! Tu agente de IA local está listo."

def main():
    """Función principal que ejecuta el flujo del programa."""
    usuario = "Hawer"
    mensaje = saludar_al_usuario(usuario)
    
    print("=" * 50)
    print(mensaje)
    print("Estado: EN ESPERA de conexión con Ollama...")
    print("=" * 50)

if __name__ == "__main__":
    main()