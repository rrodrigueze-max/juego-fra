# classes/tarjeta.py
import pygame
import random
import math
import os
from config import MARRON, DORADO, VERDE_CLARO, ROJO, ROJO_CLARO
from utils.dibujos import DibujosTorta

class Tarjeta:
    """Representa una carta individual del juego"""
    
    # Atributo de clase para cachear imágenes
    _imagen_reverso_cache = None
    _ultima_dimension = None
    _imagenes_fracciones_cache = {}
    
    # Mapeo de fracciones a archivos de imagen
    FRACCIONES_CON_IMAGEN = {
        (1, 2): "unmedio.png",
        (1, 3): "untercio.png",
        (2, 3): "dostercios.png",
        (2, 5): "dosquintos.png",
        (1, 8): "unoctavo.png",
        (3, 8): "tresoctavos.png",
        (5, 8): "cincooctavos.png",
        (7, 8): "ochoseptimos.png",
        (5, 6): "cincosextos.png",
        (1, 4): "uncuarto.png",
        (3, 5): "tresquintos.png",
        (4, 5): "cuatroquintos.png",
        (1, 5): "unquinto.png",
        (1, 6): "unsexto.png"
    }
    
    def __init__(self, id_fraccion, tipo, numerador, denominador, color, emoji, nombre, sabor, pos_x, pos_y, ancho, alto):
        
        self.id_fraccion = id_fraccion
        self.tipo = tipo  # "texto" o "torta"
        self.numerador = numerador
        self.denominador = denominador
        self.color = color
        self.emoji = emoji
        self.nombre = nombre
        self.sabor = sabor
        self.rect = pygame.Rect(pos_x, pos_y, ancho, alto)
        self.visible = False
        self.emparejada = False
        
        # Helper para dibujar tortas
        self.dibujos_torta = DibujosTorta()
        
        # Cargar imagen del reverso (se cachea a nivel de clase)
        self._preparar_imagen_reverso()
    
    def dibujar(self, pantalla):
        """Dibuja la tarjeta en su estado actual"""
        if self.emparejada:
            self._dibujar_emparejada(pantalla)
        elif not self.visible:
            self._dibujar_reverso(pantalla)
        else:
            self._dibujar_contenido(pantalla)
    
    def _preparar_imagen_reverso(self):
        """Carga la imagen del reverso en caché a nivel de clase (se carga una sola vez)"""
        if Tarjeta._imagen_reverso_cache is None:
            ruta_imagen = os.path.join(os.path.dirname(__file__), '..', 'assets', 'foto06.png')
            if os.path.exists(ruta_imagen):
                try:
                    Tarjeta._imagen_reverso_cache = pygame.image.load(ruta_imagen)
                except Exception as e:
                    print(f"Error cargando imagen del reverso: {e}")
                    Tarjeta._imagen_reverso_cache = False
    
    def _cargar_imagen_fraccion(self, numerador, denominador):
        """Carga la imagen de una fracción si existe, con caché"""
        clave = (numerador, denominador)
        
        if clave in Tarjeta._imagenes_fracciones_cache:
            return Tarjeta._imagenes_fracciones_cache[clave]
        
        if clave not in self.FRACCIONES_CON_IMAGEN:
            return None
        
        nombre_archivo = self.FRACCIONES_CON_IMAGEN[clave]
        ruta_imagen = os.path.join(os.path.dirname(__file__), '..', 'assets', nombre_archivo)
        
        try:
            if os.path.exists(ruta_imagen):
                imagen = pygame.image.load(ruta_imagen)
                Tarjeta._imagenes_fracciones_cache[clave] = imagen
                return imagen
        except Exception as e:
            print(f"Error cargando imagen de fracción {numerador}/{denominador}: {e}")
        
        Tarjeta._imagenes_fracciones_cache[clave] = False
        return None
    
    def _dibujar_emparejada(self, pantalla):
        """Dibuja tarjeta ya emparejada (con brillo)"""
        glow = pygame.Surface((self.rect.w + 15, self.rect.h + 15))
        glow.set_alpha(100)
        glow.fill(VERDE_CLARO)
        pantalla.blit(glow, (self.rect.x - 7, self.rect.y - 7))
        self._dibujar_contenido(pantalla)
        for i in range(4):
            pygame.draw.rect(pantalla, DORADO, self.rect, 3, border_radius=15)
    
    def _dibujar_reverso(self, pantalla):
        """Dibuja el reverso de la tarjeta usando la imagen foto06.png"""
        if Tarjeta._imagen_reverso_cache is False or Tarjeta._imagen_reverso_cache is None:
            # Fallback a diseño simple si la imagen no se cargó
            pygame.draw.rect(pantalla, (200, 200, 200), self.rect, border_radius=20)
            pygame.draw.rect(pantalla, MARRON, self.rect, 4, border_radius=20)
            return
        
        x, y = self.rect.x, self.rect.y
        w, h = self.rect.w, self.rect.h
        
        # Obtener dimensiones de la imagen original
        img_w, img_h = Tarjeta._imagen_reverso_cache.get_size()
        
        # Calcular dimensiones escaladas manteniendo relación de aspecto
        # Se escala para llenar la carta sin deformar
        ratio_imagen = img_w / img_h
        ratio_carta = w / h
        
        if ratio_imagen > ratio_carta:
            # Imagen más ancha: escalar por altura
            nueva_h = h
            nueva_w = int(nueva_h * ratio_imagen)
        else:
            # Imagen más alta: escalar por ancho
            nueva_w = w
            nueva_h = int(nueva_w / ratio_imagen)
        
        # Escalar la imagen
        img_escalada = pygame.transform.scale(Tarjeta._imagen_reverso_cache, (nueva_w, nueva_h))
        
        # Centrar la imagen en la superficie de la carta
        offset_x = (w - nueva_w) // 2
        offset_y = (h - nueva_h) // 2
        
        # Crear una máscara para las esquinas redondeadas
        mask_surface = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(mask_surface, (255, 255, 255, 255), (0, 0, w, h), border_radius=20)
        
        # Crear superficie para la imagen con transparencia
        img_surface = pygame.Surface((w, h), pygame.SRCALPHA)
        img_surface.blit(img_escalada, (offset_x, offset_y))
        
        # Aplicar máscara a la imagen
        img_masked = pygame.Surface((w, h), pygame.SRCALPHA)
        img_masked.blit(img_surface, (0, 0))
        img_masked.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        
        # Dibujar la imagen enmascarada en la pantalla
        pantalla.blit(img_masked, (x, y))
        
        # Dibujar marco con esquinas redondeadas
        pygame.draw.rect(pantalla, MARRON, self.rect, 4, border_radius=20)
        
        # Dibujar signo de interrogación sutil como elemento integrado
        self._dibujar_signo_interrogacion_sutil(pantalla, x, y, w, h)
    
    def _dibujar_contenido(self, pantalla):
        """Dibuja el contenido de la tarjeta (boca arriba)"""
        x, y = self.rect.x, self.rect.y
        w, h = self.rect.w, self.rect.h
        
        # Fondo con gradiente
        for i in range(4):
            color_fondo = (255 - i*12, 252 - i*10, 230 - i*8)
            pygame.draw.rect(pantalla, color_fondo, 
                           (x + i, y + i, w - 2*i, h - 2*i), 
                           border_radius=18 - i)
        
        pygame.draw.rect(pantalla, MARRON, self.rect, 3, border_radius=18)
        
        if self.tipo == "texto":
            self._dibujar_texto(pantalla, x, y, w, h)
        else:
            # Intentar cargar imagen para fracciones específicas
            imagen = self._cargar_imagen_fraccion(self.numerador, self.denominador)
            if imagen:
                self._dibujar_imagen_fraccion(pantalla, imagen, x, y, w, h)
            else:
                # Fallback: usar el sistema de dibujo tradicional
                self.dibujos_torta.dibujar(pantalla, self.rect, self.numerador, self.denominador, self.color, self.sabor, self.nombre)
    
    def _dibujar_texto(self, pantalla, x, y, w, h):
        """Dibuja la representación textual de la fracción"""
        fuente_frac = pygame.font.Font(None, int(h * 0.45))
        
        # Sombra
        sombra = fuente_frac.render(f"{self.numerador}/{self.denominador}", True, (180, 160, 120))
        sombra_rect = sombra.get_rect(center=(x + w//2 + 3, y + h//2 + 3))
        pantalla.blit(sombra, sombra_rect)
        
        # Texto principal
        texto = fuente_frac.render(f"{self.numerador}/{self.denominador}", True, (80, 40, 20))
        texto_rect = texto.get_rect(center=(x + w//2, y + h//2))
        pantalla.blit(texto, texto_rect)
        
        # Emoji decorativo
        fuente_emoji = pygame.font.Font(None, int(h * 0.3))
        texto_emoji = fuente_emoji.render(self.emoji, True, (80, 40, 20))
        emoji_rect = texto_emoji.get_rect(center=(x + w - 25, y + 25))
        pantalla.blit(texto_emoji, emoji_rect)
    
    def _dibujar_signo_interrogacion_sutil(self, pantalla, x, y, w, h):
        """Dibuja un signo de interrogación sutil integrado en el reverso"""
        # Tamaño del signo (más pequeño que elementos principales)
        tamaño_fuente = int(h * 0.25)
        fuente = pygame.font.Font(None, tamaño_fuente)
        
        # Renderizar el signo de interrogación
        signo = fuente.render("?", True, (100, 100, 100))
        
        # Crear superficie con transparencia para aplicar opacidad
        superficie_signo = pygame.Surface((signo.get_width() + 10, signo.get_height() + 10), pygame.SRCALPHA)
        
        # Opacidad entre 30-50% (40% de 255 ≈ 102)
        signo_transparente = signo.copy()
        signo_transparente.set_alpha(102)
        
        # Blitear el signo transparente en la superficie
        superficie_signo.blit(signo_transparente, (5, 5))
        
        # Centrar verticalmente en la tarjeta (ligeramente desplazado hacia el centro)
        pos_x = x + w // 2 - superficie_signo.get_width() // 2
        pos_y = y + h // 2 - superficie_signo.get_height() // 2
        
        # Dibujar en la pantalla
        pantalla.blit(superficie_signo, (pos_x, pos_y))
    
    def _dibujar_imagen_fraccion(self, pantalla, imagen, x, y, w, h):
        """Dibuja una imagen de fracción centrada y escalada dentro de la tarjeta"""
        # Definir márgenes y área de contenido
        margen_superior = int(h * 0.05)
        margen_inferior = int(h * 0.10)  # Espacio para el nombre de la fracción
        margen_lateral = int(w * 0.05)   # Márgenes laterales (5% a cada lado)
        
        # Calcular dimensiones máximas disponibles para la imagen
        max_ancho = w - (margen_lateral * 2)
        max_alto = h - margen_superior - margen_inferior
        
        # Obtener dimensiones originales de la imagen
        img_w, img_h = imagen.get_size()
        
        if img_w == 0 or img_h == 0:
            # Prevenir división por cero
            return
        
        ratio_imagen = img_w / img_h
        ratio_area = max_ancho / max_alto
        
        # Calcular tamaño escalado manteniendo relación de aspecto
        # Y asegurar que NUNCA exceda los límites máximos
        if ratio_imagen > ratio_area:
            # Imagen más ancha: escalar por ancho máximo
            nueva_w = min(int(max_ancho), max_ancho)
            nueva_h = int(nueva_w / ratio_imagen)
            # Si aún sobresale en altura, escalar por altura
            if nueva_h > max_alto:
                nueva_h = max_alto
                nueva_w = int(nueva_h * ratio_imagen)
        else:
            # Imagen más alta: escalar por altura máxima
            nueva_h = min(int(max_alto), max_alto)
            nueva_w = int(nueva_h * ratio_imagen)
            # Si aún sobresale en ancho, escalar por ancho
            if nueva_w > max_ancho:
                nueva_w = max_ancho
                nueva_h = int(nueva_w / ratio_imagen)
        
        # Asegurar que las dimensiones finales nunca exceden los límites
        nueva_w = min(nueva_w, max_ancho)
        nueva_h = min(nueva_h, max_alto)
        
        # Escalar la imagen
        img_escalada = pygame.transform.scale(imagen, (nueva_w, nueva_h))
        
        # Calcular posición centrada dentro del área de contenido
        offset_x = x + margen_lateral + (max_ancho - nueva_w) // 2
        offset_y = y + margen_superior + (max_alto - nueva_h) // 2
        
        # Dibujar la imagen escalada
        pantalla.blit(img_escalada, (offset_x, offset_y))
        
        # Dibujar el nombre de la fracción debajo
        self._dibujar_nombre_fraccion(pantalla, x, y, w, h)
    
    def _dibujar_nombre_fraccion(self, pantalla, x, y, w, h):
        """Dibuja el nombre de la fracción en la parte inferior de la tarjeta"""
        fuente_nom = pygame.font.Font(None, max(10, int(h * 0.11)))
        texto_nom = fuente_nom.render(self.nombre, True, (60, 40, 30))
        nom_rect = texto_nom.get_rect(center=(x + w // 2, y + h - 12))
        fondo_nom = pygame.Rect(nom_rect.x - 8, nom_rect.y - 4, nom_rect.w + 16, nom_rect.h + 8)
        pygame.draw.rect(pantalla, (255, 245, 230), fondo_nom, border_radius=10)
        pygame.draw.rect(pantalla, (150, 100, 60), fondo_nom, 1, border_radius=10)
        pantalla.blit(texto_nom, nom_rect)