# utils/fondos.py
import pygame
import os

class GestorFondos:
    """Gestiona la carga y procesamiento de fondos con efectos"""
    
    def __init__(self, ancho_pantalla, alto_pantalla):
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla
        self.fondo_procesado = None
        self.cargar_fondo_juego()
    
    def cargar_fondo_juego(self):
        """Carga la imagen de fondo y la ajusta al tamaño de la pantalla"""
        ruta_fondo = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fondo_juego.png')
        
        try:
            if os.path.exists(ruta_fondo):
                imagen = pygame.image.load(ruta_fondo)
                # Escalar imagen al tamaño de la pantalla
                imagen = pygame.transform.scale(imagen, (self.ancho_pantalla, self.alto_pantalla))
                # Aplicar desenfoque suave
                imagen = self._aplicar_desenfoque_suave(imagen)
                # Aplicar transparencia (60% opacidad)
                imagen.set_alpha(150)
                self.fondo_procesado = imagen
            else:
                # Si no existe, crear fondo de color sólido como fallback
                self.fondo_procesado = pygame.Surface((self.ancho_pantalla, self.alto_pantalla))
                self.fondo_procesado.fill((245, 240, 230))
        except Exception as e:
            print(f"Error al cargar fondo: {e}")
            # Fallback a fondo de color sólido
            self.fondo_procesado = pygame.Surface((self.ancho_pantalla, self.alto_pantalla))
            self.fondo_procesado.fill((245, 240, 230))
    
    def _aplicar_desenfoque_suave(self, imagen):
        """Aplica un desenfoque muy suave a la imagen usando transform.scale"""
        # Método simple: reducir escala y volver a ampliar para efecto de desenfoque
        ancho = imagen.get_width()
        alto = imagen.get_height()
        
        # Reducir a 80% y volver a ampliar para suave desenfoque
        factor_desenfoque = 0.80
        nuevo_ancho = max(10, int(ancho * factor_desenfoque))
        nuevo_alto = max(10, int(alto * factor_desenfoque))
        
        # Reducir tamaño (baja resolución = efecto de desenfoque)
        temp = pygame.transform.scale(imagen, (nuevo_ancho, nuevo_alto))
        
        # Volver a ampliar (crea el efecto de desenfoque)
        resultado = pygame.transform.scale(temp, (ancho, alto))
        
        return resultado
    
    def dibujar_fondo(self, pantalla):
        """Dibuja el fondo en la pantalla"""
        if self.fondo_procesado:
            pantalla.blit(self.fondo_procesado, (0, 0))
