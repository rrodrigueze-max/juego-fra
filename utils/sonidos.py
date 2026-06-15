# utils/sonidos.py
import pygame
import os

class GestorSonidos:
    """Gestiona todos los sonidos del juego"""
    
    def __init__(self):
        self.sonido_acierto = None
        self.sonido_error = None
        self.sonido_victoria = None
        self.sonido_voz_inicio = None  
        self.musica_fondo = None
        self.musica_jugando = False
        self._cargar_sonidos()
    
    def _cargar_sonidos(self):
        """Carga los archivos de sonido MP3/OGG desde la carpeta sounds/"""
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            
            ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            ruta_sounds = os.path.join(ruta_base, 'sounds')
            
            # Cargar sonidos de acierto
            ruta_acierto = os.path.join(ruta_sounds, 'si.ogg')
            if os.path.exists(ruta_acierto):
                self.sonido_acierto = pygame.mixer.Sound(ruta_acierto)
                print(f"✓ Sonido de acierto cargado: {ruta_acierto}")
            else:
                print(f"⚠ No se encontró: {ruta_acierto}")
            
            # Cargar sonido de error
            ruta_error = os.path.join(ruta_sounds, 'no.ogg')
            if os.path.exists(ruta_error):
                self.sonido_error = pygame.mixer.Sound(ruta_error)
                print(f"✓ Sonido de error cargado: {ruta_error}")
            else:
                print(f"⚠ No se encontró: {ruta_error}")
            
            # Cargar sonido de victoria
            ruta_victoria = os.path.join(ruta_sounds, 'victoria.mp3')
            if os.path.exists(ruta_victoria):
                self.sonido_victoria = pygame.mixer.Sound(ruta_victoria)
                print(f"✓ Sonido de victoria cargado: {ruta_victoria}")
            else:
                print(f"⚠ No se encontró: {ruta_victoria}")
                
            # Cargar sonido de voz para el inicio
            ruta_voz = os.path.join(ruta_sounds, 'voz.ogg')
            if os.path.exists(ruta_voz):
                self.sonido_voz_inicio = pygame.mixer.Sound(ruta_voz)
                # Ajustamos volumen para que no sature
                self.sonido_voz_inicio.set_volume(1.0)
                print(f"✓ Sonido de voz de inicio cargado: {ruta_voz}")
            else:
                print(f"⚠ No se encontró: {ruta_voz}")
            
            # Cargar música de fondo
            ruta_musica = os.path.join(ruta_sounds, 'fondo.ogg')
            if os.path.exists(ruta_musica):
                pygame.mixer.music.load(ruta_musica)
                # Bajamos volumen de la música para que se escuche la voz clara
                pygame.mixer.music.set_volume(0.2) 
                print(f"✓ Música de fondo cargada: {ruta_musica}")
            else:
                print(f"⚠ No se encontró: {ruta_musica}")
            
        except Exception as e:
            print(f"Error cargando sonidos: {e}")
            self._inicializar_sin_sonido()
    
    def _inicializar_sin_sonido(self):
        """Inicializa sonidos nulos si hay error"""
        self.sonido_acierto = self.sonido_error = self.sonido_victoria = None
        self.sonido_voz_inicio = None  
        self.musica_fondo = None
        print("Sonidos deshabilitados (modo silencioso)")
    
    def reproducir_musica_fondo(self, loops=-1):
        """Reproduce la música de fondo en bucle"""
        try:
            if pygame.mixer.music.get_busy():
                return
            pygame.mixer.music.play(loops)
            self.musica_jugando = True
            print("Música de fondo iniciada")
        except Exception as e:
            print(f"Error reproduciendo música: {e}")
    
    def detener_musica_fondo(self):
        """Detiene la música de fondo"""
        try:
            pygame.mixer.music.stop()
            self.musica_jugando = False
            print("Música de fondo detenida")
        except Exception as e:
            print(f"Error deteniendo música: {e}")
            
    def reproducir_voz_inicio(self):
        """Reproduce la voz en la pantalla de inicio evitando ecos"""
        if self.sonido_voz_inicio:
            try:
                self.sonido_voz_inicio.stop()  # Resetea si ya estaba sonando
                self.sonido_voz_inicio.play()
                print("Voz de inicio reproducida")
            except Exception as e:
                print(f"Error reproduciendo voz de inicio: {e}")
    
    def acierto(self):
        if self.sonido_acierto:
            try: self.sonido_acierto.play()
            except Exception as e: print(f"Error acierto: {e}")
    
    def error(self):
        if self.sonido_error:
            try: self.sonido_error.play()
            except Exception as e: print(f"Error error: {e}")
    
    def victoria(self):
        
        if self.sonido_victoria:
            try: self.sonido_victoria.play()
            except Exception as e: print(f"Error victoria: {e}")