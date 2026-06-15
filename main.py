# main.py
import pygame
import sys
import asyncio  # IMPORTANTE: Para la compatibilidad web con Pygbag
from classes.juego import JuegoMemory
from config import PANTALLA_ANCHO, PANTALLA_ALTO
from pantalla_historia import PantallaHistoria
from utils.sonidos import GestorSonidos  # Importamos tu gestor de sonidos

async def main():  
    """Punto de entrada principal del juego"""
    pygame.init()
    
    # 1. Inicializamos tu gestor de sonidos unificado
    gestor_audio = GestorSonidos()
    
    pantalla = pygame.display.set_mode((PANTALLA_ANCHO, PANTALLA_ALTO))
    pygame.display.set_caption(" Memory de Fracciones - ¡Aprende con Tortas! ")
    
    # 2. Enviamos el gestor a la pantalla historia para coordinar voz y fondo
    historia = PantallaHistoria(pantalla, gestor_sonidos=gestor_audio)
    
    # El bucle asíncrono reproducirá el audio nativamente
    if not await historia.esperar_inicio():
        pygame.quit()
        sys.exit()
    
    # 3. Iniciar juego base (Dejado como estaba originalmente para evitar cierres repentinos)
    juego = JuegoMemory(pantalla)
    
    corriendo = True
    while corriendo:
        corriendo = juego.manejar_eventos()
        juego.actualizar()
        juego.dibujar()
        juego.reloj.tick(60)
        
        # CRÍTICO PARA LA WEB: Mantiene vivo el hilo del navegador sin congelar la pestaña
        await asyncio.sleep(0)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    # Ejecución asíncrona requerida por pygbag
    asyncio.run(main())