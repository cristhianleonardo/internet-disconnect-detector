# 📡 Monitor de WiFi - Historial Avanzado

## 🎯 Descripción
Monitor profesional de conexión WiFi que detecta desconexiones del router/módem y mantiene un historial detallado con colores y estadísticas.

## 📁 Archivos Incluidos

### 🚀 Para Usar Directamente:
- **`Monitor WiFi HISTORIAL AVANZADO.exe`** - Ejecutable principal (NO requiere Python instalado)

### 🔧 Para Desarrolladores:
- **`monitor_wifi_enhanced.py`** - Código fuente Python
- **`requirements.txt`** - Dependencias necesarias

## 🎮 Cómo Usar

### Opción 1: Ejecutable (Recomendado)
1. **Doble clic** en `Monitor WiFi HISTORIAL AVANZADO.exe`
2. **Haz clic** en "▶️ Iniciar Monitoreo"
3. **¡Listo!** El monitor comenzará a funcionar

### Opción 2: Desde Python
```bash
pip install -r requirements.txt
python monitor_wifi_enhanced.py
```

## ✨ Características

### 🎨 Historial Avanzado
- **Formato organizado** con columnas
- **Colores por estado** (Verde=Conectado, Rojo=Desconectado)
- **Timestamps precisos** con hora exacta
- **Duración de desconexiones** calculada automáticamente
- **Estadísticas en tiempo real**

### 🚨 Alertas Inmediatas
- **Sonidos de alerta** (3 pitidos cuando se desconecta)
- **Ventana emergente** roja que no se puede ignorar
- **Notificaciones del sistema** (si está disponible)
- **Botón para activar/desactivar** alertas

### 📊 Estadísticas
- **Número total** de desconexiones
- **Tiempo acumulado** sin conexión
- **Duración de cada** desconexión individual
- **Resumen al cerrar** la aplicación

## 🎛️ Controles

| Botón | Función |
|-------|---------|
| ▶️ Iniciar Monitoreo | Comienza el monitoreo |
| ⏹️ Detener Monitoreo | Detiene el monitoreo |
| 🔔 Alertas ON/OFF | Activa/desactiva alertas |
| 🗑️ Limpiar Historial | Limpia la pantalla del historial |

## 📋 Formato del Historial

```
🕐 HORA        │ 🔌 ESTADO      │ ⏱️ DURACIÓN       │ 📊 DETALLES
20:15:30       │ ❌ DESCONECTADO │ -                 │ Desconexión #1 detectada
20:17:45       │ ✅ CONECTADO    │ 0:02:15          │ Desconexión #1 resuelta
20:25:12       │ ❌ DESCONECTADO │ -                 │ Desconexión #2 detectada
20:26:30       │ ✅ CONECTADO    │ 0:01:18          │ Desconexión #2 resuelta
```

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

- **Windows 10/11** (64-bit)
- **Sin Python requerido** (para el .exe)
- **Conexión a Internet** para funcionar correctamente

## 🐛 Solución de Problemas

### No aparecen alertas:
1. Verifica que "🔔 Alertas: ON" esté activado
2. Revisa el volumen del sistema
3. Asegúrate de que las notificaciones estén habilitadas en Windows

### No detecta desconexiones:
1. Verifica que el monitoreo esté iniciado
2. Prueba desconectando manualmente el router
3. Revisa el historial para ver si hay eventos

### Error al ejecutar:
1. Ejecuta como administrador
2. Verifica que el antivirus no esté bloqueando
3. Asegúrate de tener permisos de red

## 📞 Soporte

Si encuentras algún problema:
1. Revisa el archivo `wifi_monitor.log`
2. Verifica que el firewall permita conexiones de red
3. Asegúrate de tener los permisos necesarios

## 🎉 ¡Disfruta tu Monitor de WiFi!

Este monitor te ayudará a detectar problemas de conexión inmediatamente y mantener un registro detallado de todas las interrupciones de servicio.
