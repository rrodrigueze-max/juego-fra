# pantalla_final.py
import pygame
import random
import math
import os
from config import *

class PantallaFinal:
    def __init__(self, pantalla, fallos_totales):
        self.pantalla = pantalla
        self.fallos_totales = fallos_totales
        
        # Obtener categoría de logro
        self.categoria = obtener_categoria_logro(fallos_totales)
        
        # Fuentes
        self.fuente_titulo = pygame.font.Font(None, 70)
        self.fuente_subtitulo = pygame.font.Font(None, 48)
        self.fuente_grande = pygame.font.Font(None, 42)
        self.fuente_normal = pygame.font.Font(None, 32)
        self.fuente_pequena = pygame.font.Font(None, 24)
        
        # Cargar imagen de fondo
        self.imagen_fondo = None
        self._cargar_imagen_fondo()
        
        # Efectos visuales
        self.confeti = []
        self.estrellas = []
        self._crear_confeti()
        self._crear_estrellas()
        
        # Animaciones
        self.animacion_frame = 0.0
        self.dialogo_actual = 0
        self.tiempo_ultimo_cambio = 0
        
        # Diálogos motivadores
        self.dialogos = [
            " ¡FELICIDADES! ",
            f" Completaste el juego",
            f" Cometiste {fallos_totales} errores",
            self.categoria["nombre"],
            self.categoria["descripcion"],
            "",
            " PRESIONA ESPACIO "
        ]
    
    def _cargar_imagen_fondo(self):
        """Carga la imagen de fondo final.jpeg"""
        ruta = os.path.join(os.path.dirname(__file__), "assets", "final.jpeg")
        try:
            self.imagen_fondo = pygame.image.load(ruta)
            self.imagen_fondo = pygame.transform.scale(self.imagen_fondo, (PANTALLA_ANCHO, PANTALLA_ALTO))
        except Exception as e:
            print(f"Advertencia: No se pudo cargar la imagen de fondo: {e}")
            self.imagen_fondo = None
    
    def _crear_confeti(self):
        """Crea partículas de confeti"""
        for _ in range(80):
            self.confeti.append({
                'x': random.randint(0, PANTALLA_ANCHO),
                'y': random.randint(-500, -50),
                'vel_y': random.randint(2, 6),
                'vel_x': random.uniform(-1.5, 1.5),
                'color': random.choice([ROJO, AMARILLO, VERDE, AZUL_CLARO, ROSA, NARANJA, LILA]),
                'tamano': random.randint(4, 8),
                'rotacion': random.randint(0, 360)
            })
    
    def _crear_estrellas(self):
        """Crea estrellas parpadeantes"""
        for _ in range(40):
            self.estrellas.append({
                'x': random.randint(0, PANTALLA_ANCHO),
                'y': random.randint(0, PANTALLA_ALTO // 2),
                'brillo': random.randint(50, 255),
                'direccion': 5
            })
    
    def _actualizar_confeti(self):
        """Actualiza la posición del confeti"""
        for conf in self.confeti:
            conf['y'] += conf['vel_y']
            conf['x'] += conf['vel_x']
            conf['rotacion'] += 5
            if conf['y'] > PANTALLA_ALTO:
                conf['y'] = -20
                conf['x'] = random.randint(0, PANTALLA_ANCHO)
    
    def _actualizar_estrellas(self):
        """Actualiza el brillo de las estrellas"""
        for estrella in self.estrellas:
            estrella['brillo'] += estrella['direccion']
            if estrella['brillo'] >= 255:
                estrella['brillo'] = 255
                estrella['direccion'] = -5
            elif estrella['brillo'] <= 50:
                estrella['brillo'] = 50
                estrella['direccion'] = 5
    
    def _dibujar_medalla(self, x, y, nivel_categoria):
        """Dibuja una medalla animada según el nivel de logro"""
        self.animacion_frame += 0.05
        salto = int(math.sin(self.animacion_frame) * 8)
        
        # Colores según categoría
        color_medalla = self.categoria["color"]
        
        # Cinta
        pygame.draw.line(self.pantalla, (100, 50, 0), (x, y - 40 + salto), (x - 20, y - 80 + salto), 4)
        pygame.draw.line(self.pantalla, (100, 50, 0), (x, y - 40 + salto), (x + 20, y - 80 + salto), 4)
        
        # Círculo principal de la medalla
        pygame.draw.circle(self.pantalla, color_medalla, (x, y + salto), 50)
        pygame.draw.circle(self.pantalla, (0, 0, 0), (x, y + salto), 50, 3)
        
        # Detalle interno
        pygame.draw.circle(self.pantalla, DORADO, (x, y + salto), 45)
        
        # Ícono según nivel
        if nivel_categoria == 5:  # Maestro
            # Corona
            pygame.draw.polygon(self.pantalla, (255, 215, 0), [
                (x - 20, y + 10 + salto), (x - 10, y - 15 + salto),
                (x, y - 20 + salto), (x + 10, y - 15 + salto),
                (x + 20, y + 10 + salto)
            ])
        elif nivel_categoria == 4:  # Chef
            # Estrella
            for i in range(5):
                angulo = (i * 72 - 90) * math.pi / 180
                px = x + int(30 * math.cos(angulo))
                py = y + int(30 * math.sin(angulo)) + salto
                if i == 0:
                    puntos = [(px, py)]
                else:
                    puntos.append((px, py))
            pygame.draw.polygon(self.pantalla, DORADO, puntos)
        else:
            # Corazón o símbolo simple
            pygame.draw.circle(self.pantalla, (255, 100, 150), (x, y + salto), 15)
    
    def _dibujar_panel_logro(self):
        """Dibuja el panel con la categoría de logro"""
        # Panel semi-transparente
        panel_surf = pygame.Surface((PANTALLA_ANCHO - 100, 300))
        panel_surf.set_alpha(220)
        panel_surf.fill((50, 50, 80))
        
        panel_rect = pygame.Rect(50, PANTALLA_ALTO // 2 - 150, PANTALLA_ANCHO - 100, 300)
        self.pantalla.blit(panel_surf, panel_rect.topleft)
        
        # Borde decorativo
        pygame.draw.rect(self.pantalla, self.categoria["color"], panel_rect, 4)
        
        # Nombre de la categoría
        titulo = self.fuente_titulo.render(self.categoria["nombre"], True, self.categoria["color"])
        titulo_rect = titulo.get_rect(center=(PANTALLA_ANCHO // 2, PANTALLA_ALTO // 2 - 100))
        self.pantalla.blit(titulo, titulo_rect)
        
        # Subtítulo
        subtitulo = self.fuente_subtitulo.render(self.categoria["subtitulo"], True, AMARILLO)
        subtitulo_rect = subtitulo.get_rect(center=(PANTALLA_ANCHO // 2, PANTALLA_ALTO // 2 - 30))
        self.pantalla.blit(subtitulo, subtitulo_rect)
        
        # Descripción
        desc = self.fuente_normal.render(self.categoria["descripcion"], True, BLANCO)
        desc_rect = desc.get_rect(center=(PANTALLA_ANCHO // 2, PANTALLA_ALTO // 2 + 30))
        self.pantalla.blit(desc, desc_rect)
        
        # Estadísticas
        stats = self.fuente_pequena.render(f"Fallos: {self.fallos_totales}", True, (200, 200, 200))
        stats_rect = stats.get_rect(center=(PANTALLA_ANCHO // 2, PANTALLA_ALTO // 2 + 70))
        self.pantalla.blit(stats, stats_rect)
    
    def dibujar(self):
        """Dibuja la pantalla final completa"""
        # Fondo
        if self.imagen_fondo:
            self.pantalla.blit(self.imagen_fondo, (0, 0))
        else:
            # Degradado de colores si no hay imagen
            colores = [(255, 100, 100), (255, 180, 80), (255, 240, 80), (100, 200, 100), (80, 180, 255), (200, 100, 255)]
            ancho_banda = PANTALLA_ANCHO // len(colores)
            for i, color in enumerate(colores):
                pygame.draw.rect(self.pantalla, color, (i * ancho_banda, 0, ancho_banda, PANTALLA_ALTO))
        
        # Actualizar efectos
        self._actualizar_confeti()
        self._actualizar_estrellas()
        
        # Dibujar confeti
        for conf in self.confeti:
            pygame.draw.rect(self.pantalla, conf['color'], (conf['x'], conf['y'], conf['tamano'], conf['tamano']))
        
        # Dibujar estrellas
        for estrella in self.estrellas:
            brillo = estrella['brillo']
            pygame.draw.circle(self.pantalla, (brillo, brillo, 100), (int(estrella['x']), int(estrella['y'])), 3)
        
        # Medalla de logro
        # Determinar nivel basado en fallos
        nivel = 1
        for n in sorted(CATEGORIAS_LOGROS.keys(), reverse=True):
            if self.fallos_totales <= CATEGORIAS_LOGROS[n]["max_fallos"]:
                nivel = n
        
        self._dibujar_medalla(PANTALLA_ANCHO // 2, 100, nivel)
        
        # Panel de logro
        self._dibujar_panel_logro()
        
        # Instrucción para continuar
        if pygame.time.get_ticks() // 500 % 2 == 0:
            instruccion = self.fuente_pequena.render(" PRESIONA ESPACIO ", True, DORADO)
            instr_rect = instruccion.get_rect(center=(PANTALLA_ANCHO // 2, PANTALLA_ALTO - 30))
            pygame.draw.rect(self.pantalla, (60, 50, 70), instr_rect.inflate(20, 10), border_radius=10)
            self.pantalla.blit(instruccion, instr_rect)
    
    def esperar_inicio(self):
        """Espera a que el usuario presione espacio para continuar"""
        esperando = True
        reloj = pygame.time.Clock()
        self.tiempo_ultimo_cambio = pygame.time.get_ticks()
        
        while esperando:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        esperando = False
                    elif event.key == pygame.K_ESCAPE:
                        return False
            
            self.dibujar()
            pygame.display.flip()
            reloj.tick(30)
        
        return True
