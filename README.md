# 🎥 Descargador de Videos

Una aplicación de escritorio moderna y fácil de usar para descargar videos y playlists de YouTube, Vimeo y muchas otras plataformas de video.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

## 📋 Características

- ✅ **Múltiples plataformas**: YouTube, Vimeo, Dailymotion, SoundCloud y más
- ✅ **Videos individuales y playlists**: Descarga un solo video o toda una playlist
- ✅ **Múltiples calidades**: todas las resoluciones del video, o solo audio en MP3/M4A
- ✅ **Interfaz gráfica intuitiva**: Tema claro/oscuro y miniatura del video
- ✅ **Progreso en tiempo real**: Visualiza el progreso de descarga con detalles
- ✅ **Registro detallado**: Historial completo de todas las operaciones
- ✅ **Gestión de carpetas**: Selecciona donde guardar tus descargas
- ✅ **Análisis previo**: Ve información del video antes de descargarlo

## 🚀 Instalación

### Requisitos del Sistema
- Python 3.10 o superior
- [ffmpeg](https://ffmpeg.org/) (une video y audio, convierte a MP3)
- [Deno](https://deno.com/) o Node.js (necesario para YouTube)
- Sistema operativo: Windows, macOS o Linux

### Instalación Rápida

1. **Clona el repositorio**:
   ```bash
   git clone https://github.com/tu-usuario/descargador-videos.git
   cd descargador-videos
   ```

2. **Instala las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecuta la aplicación**:
   ```bash
   python run.py
   ```

### Instalación con Entorno Virtual (Recomendado)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python run.py
```

## 📖 Cómo Usar

1. Pega el enlace y pulsa **Analizar**.
2. Elige **Video** o **Audio**, la calidad y la carpeta.
3. Activa **Playlist completa** si quieres todos los videos.
4. Pulsa **Descargar**. **Cancelar** detiene la descarga.

### Si deja de funcionar

Las plataformas cambian a menudo. Pulsa **Actualizar motor** y reinicia la aplicación.
Desde la terminal: `pip install -U "yt-dlp[default]"`.

## 🏗️ Estructura del Proyecto

```
run.py                  # Punto de entrada
assets/icono.ico        # Imagen del programa
descargador/
├── config.py           # Constantes
├── core/               # Lógica, sin interfaz
│   ├── info.py         # Analiza un enlace
│   ├── downloader.py   # Descarga, progreso y cancelación
│   ├── options.py      # Opciones de yt-dlp
│   ├── updater.py      # Actualiza yt-dlp
│   └── system.py       # Carpetas y ffmpeg
└── ui/                 # CustomTkinter
    ├── app.py          # Ventana principal
    ├── header.py, url_bar.py, info_card.py
    ├── options_panel.py, progress_panel.py, log_panel.py
    └── tasks.py, theme.py
```

## 🔧 Solución de Problemas

- **No analiza o no descarga**: actualiza el motor y revisa el registro (parte inferior de la ventana).
- **Calidad baja o sin MP3**: instala ffmpeg.
- **Archivos**: se guardan por defecto en la carpeta de descargas del sistema; las playlists, en una subcarpeta propia.

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Si quieres mejorar el proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Añadir nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

### Ideas para Contribuir

- [ ] Soporte para más plataformas de video
- [ ] Descarga de subtítulos automáticos
- [ ] Conversión de formatos de video
- [ ] Interfaz en múltiples idiomas
- [ ] Descarga programada
- [ ] Integración con gestores de descargas

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## ⚠️ Descargo de Responsabilidad

Esta aplicación es solo para uso educativo y personal. Respeta los términos de servicio de las plataformas de video y los derechos de autor del contenido. El desarrollador no se hace responsable del uso indebido de esta herramienta.

## 🙏 Reconocimientos

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - El motor de descarga que hace posible todo esto
- [tkinter](https://docs.python.org/3/library/tkinter.html) - Para la interfaz gráfica
- Comunidad de Python por las librerías y recursos

## 📞 Soporte

Si encuentras algún problema o tienes sugerencias:
- 📧 Contacto: yjru_at@hotmail.com

---

**¡Disfruta descargando tus videos favoritos! 🎬**