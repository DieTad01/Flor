# Flor

## Requisitos

- Python 3.10 o superior
- pip en el path

## Instalación

**1. Clona el repositorio**
```bash
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo
```

**2. Instala Manim y dependencias**
```bash
pip install manim
```

> En Windows también necesitas instalar [FFmpeg](https://ffmpeg.org/download.html) y agregarlo al PATH.

## Uso

**Baja calidad (para pruebas rápidas)**
```bash
manim -pql lirio.py DibujarLirio
```

**Alta calidad (render final)**
```bash
manim -pqh lirio.py DibujarLirio
```

| Flag | Significado |
|------|-------------|
| `-p` | Abre el video automáticamente al terminar |
| `-ql` | Calidad baja (480p) — más rápido |
| `-qm` | Calidad media (720p) |
| `-qh` | Calidad alta (1080p) |

## Estructura del proyecto
```
📁 tu-repo/
├── lirio.py       # Escena principal
└── README.md
```
