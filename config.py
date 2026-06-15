# config.py
import pygame

# ==================== DIMENSIONES ====================
PANTALLA_ANCHO = 900
PANTALLA_ALTO = 700

# ==================== COLORES ====================
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AZUL = (70, 130, 200)
AZUL_CLARO = (135, 206, 235)
VERDE = (50, 200, 80)
VERDE_CLARO = (100, 255, 100)
ROJO = (220, 50, 50)
ROJO_CLARO = (255, 100, 100)
AMARILLO = (255, 220, 100)
NARANJA = (255, 140, 50)
MORADO = (160, 100, 200)
GRIS = (180, 180, 180)
MARRON = (139, 69, 19)
CREMA = (255, 248, 205)
DORADO = (255, 215, 0)
ROSA = (255, 192, 203)
MENTA = (152, 255, 152)
MELON = (255, 165, 79)
CELESTE = (135, 206, 250)
LILA = (200, 150, 255)
CHOCOLATE = (101, 67, 33)
FRESA = (255, 80, 80)
VAINILLA = (255, 248, 220)

# Configuración por nivel
NIVELES_CONFIG = {
    1: {"nombre": "PRINCIPIANTE", "filas": 2, "columnas": 2, "pares": 2, "color": VERDE, "tiempo": 50},
    2: {"nombre": "EXPLORADOR", "filas": 2, "columnas": 4, "pares": 4, "color": AMARILLO, "tiempo": 70},
    3: {"nombre": "MAESTRO", "filas": 4, "columnas": 4, "pares": 8, "color": ROJO, "tiempo": 90},
}

# ==================== CONFIGURACIÓN DEL JUEGO ====================
FPS = 60
TIEMPO_ESPERA_ERROR = 800
PUNTOS_POR_PAREJA = 10

# ==================== SISTEMA DE CLASIFICACIÓN FINAL ====================
CATEGORIAS_LOGROS = {
    5: {
        "nombre": " MUCHA SUERTE ",
        "subtitulo": "¡PERFECCIÓN ABSOLUTA!",
        "descripcion": "¡Eres el mejor!",
        "color": (255, 215, 0),  # Dorado
        "min_fallos": 0,
        "max_fallos": 1
    },
    4: {
        "nombre": " MEDALLA LEGENDARIA ",
        "subtitulo": "¡INCREÍBLE!",
        "descripcion": "¡Estás cada vez más cerca. Intenta superar tu logro!",
        "color": (255, 165, 0),  # Naranja
        "min_fallos": 2,
        "max_fallos": 5
    },
    3: {
        "nombre": "  MEDALLA DE ORO ",
        "subtitulo": "¡EXCELENTE!",
        "descripcion": "¡Estás cada vez más cerca. Intenta superar tu logro!",
        "color": (100, 200, 255),  # Azul claro
        "min_fallos": 6,
        "max_fallos": 12
    },
    2: {
        "nombre": " MEDALLA DE PLATA ",
        "subtitulo": "¡MUY BIEN!",
        "descripcion": "¡Estás cada vez más cerca. Intenta superar tu logro!",
        "color": (100, 255, 100),  # Verde claro
        "min_fallos": 13,
        "max_fallos": 20
    },
    1: {
        "nombre": " MEDALLA DE BRONCE ",
        "subtitulo": "¡SIGUE ADELANTE!",
        "descripcion": "¡Estás cada vez más cerca. Intenta superar tu logro!",
        "color": (255, 100, 100),  # Rojo claro
        "min_fallos": 21,
        "max_fallos": 1000
    }
}

def obtener_categoria_logro(fallos):
    """Obtiene la categoría de logro basada en el número de fallos"""
    for nivel in sorted(CATEGORIAS_LOGROS.keys(), reverse=True):
        categoria = CATEGORIAS_LOGROS[nivel]
        if categoria["min_fallos"] <= fallos <= categoria["max_fallos"]:
            return categoria
    return CATEGORIAS_LOGROS[1]  # Por defecto, novato