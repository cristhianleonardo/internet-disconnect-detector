# 📡 Monitor de WiFi - Historial Avanzado

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![Windows](https://img.shields.io/badge/Platform-Windows-green.svg)](https://microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 Descripción
Monitor profesional de conexión WiFi que detecta desconexiones del router/módem y mantiene un historial detallado con colores y estadísticas en tiempo real.

## ✨ Características

### 🎨 Historial Avanzado
- **Formato organizado** con columnas (Hora | Estado | Duración | Detalles)
- **Colores por estado** (Verde=Conectado, Rojo=Desconectado)
- **Timestamps precisos** con hora exacta
- **Duración de desconexiones** calculada automáticamente
- **Estadísticas en tiempo real**

### 🚨 Alertas Inmediatas
- **Sonidos de alerta** (3 pitidos cuando se desconecta)
- **Ventana emergente** roja que no se puede ignorar
- **Notificaciones del sistema** (si está disponible)
- **Botón para activar/desactivar** alertas

### 📊 Estadísticas Completas
- **Número total** de desconexiones
- **Tiempo acumulado** sin conexión
- **Duración de cada** desconexión individual
- **Resumen al cerrar** la aplicación

## 🚀 Instalación y Uso

### Opción 1: Ejecutar desde Código (Recomendado para Desarrolladores)
```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/monitor-wifi.git
cd monitor-wifi

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python monitor_wifi_enhanced.py
```

### Opción 2: Compilar Ejecutable
```bash
# Instalar PyInstaller
pip install pyinstaller

# Compilar
pyinstaller --onefile --windowed --name "Monitor WiFi" monitor_wifi_enhanced.py
```

## 📋 Formato del Historial

```
====================================================================================================
📋 HISTORIAL DE MONITOREO DE WIFI - INICIADO: 2025-09-29 20:15:30
====================================================================================================
🕐 HORA          │ 🔌 ESTADO        │ ⏱️ DURACIÓN         │ 📊 DETALLES
----------------------------------------------------------------------------------------------------
20:15:30         │ ❌ DESCONECTADO  │ -                   │ Desconexión #1 detectada
20:17:45         │ ✅ CONECTADO     │ 0:02:15            │ Desconexión #1 resuelta
20:25:12         │ ❌ DESCONECTADO  │ -                   │ Desconexión #2 detectada
20:26:30         │ ✅ CONECTADO     │ 0:01:18            │ Desconcexión #2 resuelta
```

## 🎛️ Controles

| Botón | Función |
|-------|---------|
| ▶️ Iniciar Monitoreo | Comienza el monitoreo |
| ⏹️ Detener Monitoreo | Detiene el monitoreo |
| 🔔 Alertas ON/OFF | Activa/desactiva alertas |
| 🗑️ Limpiar Historial | Limpia la pantalla del historial |

## 🔧 Configuración

- **Intervalo de verificación:** 2 segundos
- **Servidores de prueba:** Google DNS (8.8.8.8), Cloudflare (1.1.1.1)
- **Timeout:** 3 segundos por prueba
- **Ventana:** 800x600 píxeles

## 📝 Logs

- **Archivo de log:** `wifi_monitor.log` (se crea automáticamente)
- **Formato:** Timestamp + evento
- **Ubicación:** Misma carpeta que el ejecutable

## ⚠️ Requisitos del Sistema

- **Python 3.7+** (para ejecutar desde código)
- **Windows 10/11** (64-bit)
- **tkinter** (incluido con Python)
- **winsound** (incluido con Python)

### Dependencias Opcionales:
- **plyer** (para notificaciones del sistema)
  ```bash
  pip install plyer
  ```

## 🐛 Solución de Problemas

### No aparecen alertas:
1. Verifica que "🔔 Alertas: ON" esté activado
2. Revisa el volumen del sistema
3. Asegúrate de que las notificaciones estén habilitadas en Windows

### No detecta desconexiones:
1. Verifica que el monitoreo esté iniciado
2. Prueba desconectando manualmente el router
3. Revisa el historial para ver si hay eventos

### Error al compilar:
1. Asegúrate de tener PyInstaller instalado
2. Verifica que todas las dependencias estén instaladas
3. Ejecuta desde el directorio correcto

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 🙏 Agradecimientos

- **tkinter** - Para la interfaz gráfica
- **PyInstaller** - Para la compilación de ejecutables
- **Google DNS** y **Cloudflare** - Para las pruebas de conectividad

## 📞 Soporte

Si encuentras algún problema:
1. Revisa el archivo `wifi_monitor.log`
2. Verifica que el firewall permita conexiones de red
3. Asegúrate de tener los permisos necesarios
4. Abre un [Issue](https://github.com/tu-usuario/monitor-wifi/issues)

---

⭐ **¡Si te gusta este proyecto, dale una estrella en GitHub!** ⭐
