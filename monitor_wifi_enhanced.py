#!/usr/bin/env python3
"""
Script para monitorear la conexión WiFi y detectar desconexiones del router/módem.
Versión mejorada con historial organizado, colores y seguimiento de tiempo.
"""

import time
import socket
import subprocess
import platform
import threading
from datetime import datetime, timedelta
import os
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import queue
import winsound

try:
    import plyer
    NOTIFICACIONES_DISPONIBLES = True
except ImportError:
    NOTIFICACIONES_DISPONIBLES = False
    print("⚠️  plyer no está instalado. Las notificaciones del sistema no estarán disponibles.")

class MonitorWiFiGUI:
    def __init__(self):
        # Configuración de monitoreo
        self.conectado = None
        self.monitoreando = False
        self.alertas_activas = True
        
        # Seguimiento de tiempo
        self.tiempo_inicio_desconexion = None
        self.tiempo_total_desconexion = timedelta(0)
        self.numero_desconexiones = 0
        self.tiempo_inicio_sesion = datetime.now()
        
        # Configuración
        self.intervalo_verificacion = 2
        
        # Cola para comunicación entre threads
        self.queue = queue.Queue()
        
        # Crear interfaz gráfica
        self.crear_interfaz()
        
        # Thread de monitoreo
        self.thread_monitoreo = None
    
    def crear_interfaz(self):
        """Crea la interfaz gráfica principal mejorada"""
        self.root = tk.Tk()
        self.root.title("📡 Monitor de WiFi - Historial Avanzado")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Configurar cierre de ventana
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="📡 Monitor de WiFi - Historial Avanzado", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, pady=(0, 10))
        
        # Frame de controles y estadísticas
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.columnconfigure(2, weight=1)
        
        # Estado actual
        self.estado_label = ttk.Label(control_frame, text="Estado: Esperando...", 
                                     font=("Arial", 12, "bold"))
        self.estado_label.grid(row=0, column=0, columnspan=3, pady=(0, 5))
        
        # Estadísticas en tiempo real
        stats_frame = ttk.Frame(control_frame)
        stats_frame.grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        self.stats_label = ttk.Label(stats_frame, text="📊 Desconexiones: 0 | Tiempo sin conexión: 00:00:00", 
                                    font=("Arial", 10))
        self.stats_label.grid(row=0, column=0)
        
        # Botones de control
        self.btn_iniciar = ttk.Button(control_frame, text="▶️ Iniciar Monitoreo", 
                                     command=self.iniciar_monitoreo)
        self.btn_iniciar.grid(row=2, column=0, padx=(0, 5))
        
        self.btn_detener = ttk.Button(control_frame, text="⏹️ Detener Monitoreo", 
                                     command=self.detener_monitoreo, state="disabled")
        self.btn_detener.grid(row=2, column=1, padx=(5, 0))
        
        # Botón de alertas
        self.btn_alertas = ttk.Button(control_frame, text="🔔 Alertas: ON", 
                                     command=self.toggle_alertas)
        self.btn_alertas.grid(row=2, column=2, padx=(5, 0))
        
        # Botón limpiar historial
        self.btn_limpiar = ttk.Button(control_frame, text="🗑️ Limpiar Historial", 
                                     command=self.limpiar_historial)
        self.btn_limpiar.grid(row=2, column=3, padx=(5, 0))
        
        # Área de historial mejorada
        history_frame = ttk.Frame(main_frame)
        history_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(1, weight=1)
        
        # Título del historial
        ttk.Label(history_frame, text="📋 Historial Detallado de Conexiones:", 
                 font=("Arial", 12, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Text widget con scrollbar para el historial
        self.historial_text = scrolledtext.ScrolledText(
            history_frame, 
            height=20, 
            width=100,
            font=("Consolas", 9),
            wrap=tk.WORD
        )
        self.historial_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar colores en el texto
        self.configurar_colores()
        
        # Frame de información
        info_frame = ttk.Frame(main_frame)
        info_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        info_frame.columnconfigure(0, weight=1)
        
        # Información de estado
        self.info_label = ttk.Label(info_frame, text="Listo para iniciar monitoreo", 
                                   font=("Arial", 9))
        self.info_label.grid(row=0, column=0, sticky=tk.W)
        
        # Iniciar verificación de cola
        self.verificar_cola()
        
        # Mostrar encabezado del historial
        self.mostrar_encabezado_historial()
    
    def configurar_colores(self):
        """Configura los colores para el texto del historial"""
        self.historial_text.tag_configure("header", foreground="blue", font=("Consolas", 9, "bold"))
        self.historial_text.tag_configure("conectado", foreground="green", font=("Consolas", 9, "bold"))
        self.historial_text.tag_configure("desconectado", foreground="red", font=("Consolas", 9, "bold"))
        self.historial_text.tag_configure("hora", foreground="purple", font=("Consolas", 9))
        self.historial_text.tag_configure("tiempo", foreground="orange", font=("Consolas", 9))
        self.historial_text.tag_configure("separador", foreground="gray", font=("Consolas", 9))
        self.historial_text.tag_configure("estadistica", foreground="darkblue", font=("Consolas", 9, "bold"))
    
    def mostrar_encabezado_historial(self):
        """Muestra el encabezado del historial"""
        encabezado = "=" * 100 + "\n"
        encabezado += "📋 HISTORIAL DE MONITOREO DE WIFI - INICIADO: " + self.tiempo_inicio_sesion.strftime("%Y-%m-%d %H:%M:%S") + "\n"
        encabezado += "=" * 100 + "\n"
        encabezado += "🕐 HORA          │ 🔌 ESTADO        │ ⏱️ DURACIÓN         │ 📊 DETALLES\n"
        encabezado += "-" * 100 + "\n"
        
        self.historial_text.insert(tk.END, encabezado, "header")
        self.historial_text.see(tk.END)
    
    def log_evento_detallado(self, mensaje, estado=None, duracion=None, detalles=""):
        """Registra eventos con formato detallado y colores"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Crear línea formateada
        if estado == "conectado":
            estado_texto = "✅ CONECTADO"
            tag_estado = "conectado"
        elif estado == "desconectado":
            estado_texto = "❌ DESCONECTADO"
            tag_estado = "desconectado"
        else:
            estado_texto = "ℹ️ INFO"
            tag_estado = "header"
        
        # Formatear duración
        if duracion:
            duracion_texto = str(duracion).split('.')[0]  # Quitar microsegundos
        else:
            duracion_texto = "-"
        
        # Crear línea completa
        linea = f"{timestamp:12} │ {estado_texto:15} │ {duracion_texto:18} │ {detalles}\n"
        
        # Insertar en el historial con colores
        self.historial_text.insert(tk.END, f"{timestamp:12} │ ", "hora")
        self.historial_text.insert(tk.END, f"{estado_texto:15} │ ", tag_estado)
        self.historial_text.insert(tk.END, f"{duracion_texto:18} │ ", "tiempo")
        self.historial_text.insert(tk.END, f"{detalles}\n", "header")
        
        self.historial_text.see(tk.END)
        
        # También agregar a cola para notificaciones
        self.queue.put(("log", mensaje))
        
        # Escribir a archivo de log
        try:
            with open("wifi_monitor.log", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {mensaje}\n")
        except Exception as e:
            print(f"Error al escribir log: {e}")
    
    def actualizar_estadisticas(self):
        """Actualiza las estadísticas en tiempo real"""
        tiempo_total = str(self.tiempo_total_desconexion).split('.')[0]
        stats_texto = f"📊 Desconexiones: {self.numero_desconexiones} | Tiempo sin conexión: {tiempo_total}"
        self.stats_label.config(text=stats_texto)
    
    def iniciar_monitoreo(self):
        """Inicia el monitoreo en un thread separado"""
        if not self.monitoreando:
            self.monitoreando = True
            self.btn_iniciar.config(state="disabled")
            self.btn_detener.config(state="normal")
            
            self.thread_monitoreo = threading.Thread(target=self.monitorear, daemon=True)
            self.thread_monitoreo.start()
            
            self.log_evento_detallado("🚀 Monitoreo iniciado", "info", detalles="Sistema iniciado correctamente")
    
    def detener_monitoreo(self):
        """Detiene el monitoreo"""
        if self.monitoreando:
            self.monitoreando = False
            self.btn_iniciar.config(state="normal")
            self.btn_detener.config(state="disabled")
            self.log_evento_detallado("🛑 Monitoreo detenido", "info", detalles="Sistema detenido por el usuario")
    
    def toggle_alertas(self):
        """Activa/desactiva las alertas"""
        self.alertas_activas = not self.alertas_activas
        if self.alertas_activas:
            self.btn_alertas.config(text="🔔 Alertas: ON")
            self.log_evento_detallado("🔔 Alertas activadas", "info", detalles="Notificaciones y sonidos habilitados")
        else:
            self.btn_alertas.config(text="🔕 Alertas: OFF")
            self.log_evento_detallado("🔕 Alertas desactivadas", "info", detalles="Notificaciones y sonidos deshabilitados")
    
    def limpiar_historial(self):
        """Limpia el historial en pantalla"""
        self.historial_text.delete(1.0, tk.END)
        self.mostrar_encabezado_historial()
        self.log_evento_detallado("🗑️ Historial limpiado", "info", detalles="Pantalla de historial limpiada")
    
    def cerrar_aplicacion(self):
        """Cierra la aplicación de forma segura"""
        self.monitoreando = False
        if self.thread_monitoreo and self.thread_monitoreo.is_alive():
            self.thread_monitoreo.join(timeout=1)
        
        # Mostrar resumen final
        tiempo_sesion = datetime.now() - self.tiempo_inicio_sesion
        self.log_evento_detallado("📊 Resumen de sesión", "info", 
                                 duracion=tiempo_sesion, 
                                 detalles=f"Desconexiones: {self.numero_desconexiones}, Tiempo sin conexión: {self.tiempo_total_desconexion}")
        
        self.root.quit()
        self.root.destroy()
    
    def verificar_cola(self):
        """Verifica la cola de mensajes y actualiza la interfaz"""
        try:
            while True:
                tipo, mensaje = self.queue.get_nowait()
                
                if tipo == "log":
                    # Actualizar estado visual
                    if "CONECTADO" in mensaje:
                        self.estado_label.config(text="Estado: ✅ CONECTADO", foreground="green")
                        self.info_label.config(text="Conexión estable")
                    elif "DESCONECTADO" in mensaje:
                        self.estado_label.config(text="Estado: ❌ DESCONECTADO", foreground="red")
                        self.info_label.config(text="Sin conexión a Internet")
                
                elif tipo == "notificacion":
                    # Mostrar notificación del sistema
                    if NOTIFICACIONES_DISPONIBLES and self.alertas_activas:
                        try:
                            plyer.notification.notify(
                                title="📡 Monitor WiFi",
                                message=mensaje,
                                timeout=10,
                                app_name="Monitor WiFi"
                            )
                        except Exception as e:
                            print(f"Error en notificación: {e}")
                
                elif tipo == "alerta_desconexion":
                    # Mostrar alerta de desconexión
                    if self.alertas_activas:
                        self.mostrar_alerta_desconexion()
                
        except queue.Empty:
            pass
        
        # Programar siguiente verificación
        self.root.after(100, self.verificar_cola)
    
    def mostrar_alerta_desconexion(self):
        """Muestra alerta inmediata por desconexión"""
        try:
            # Sonido de alerta
            def tocar_alerta():
                for _ in range(3):
                    winsound.Beep(1000, 500)
                    time.sleep(0.2)
            
            # Ejecutar sonido en thread separado
            threading.Thread(target=tocar_alerta, daemon=True).start()
            
            # Ventana emergente de alerta
            ventana_alerta = tk.Toplevel(self.root)
            ventana_alerta.title("🚨 ALERTA - WiFi DESCONECTADO")
            ventana_alerta.geometry("450x250")
            ventana_alerta.resizable(False, False)
            
            # Centrar ventana
            ventana_alerta.transient(self.root)
            ventana_alerta.grab_set()
            
            # Frame principal
            frame = ttk.Frame(ventana_alerta, padding="20")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # Título
            titulo = ttk.Label(frame, text="🚨 ALERTA DE DESCONEXIÓN", 
                             font=("Arial", 18, "bold"), foreground="red")
            titulo.pack(pady=(0, 15))
            
            # Mensaje
            mensaje = ttk.Label(frame, text="¡Se perdió la conexión WiFi!", 
                              font=("Arial", 14, "bold"), foreground="red")
            mensaje.pack(pady=(0, 10))
            
            # Hora
            hora = datetime.now().strftime("%H:%M:%S")
            hora_label = ttk.Label(frame, text=f"Desconectado a las: {hora}", 
                                 font=("Arial", 12))
            hora_label.pack(pady=(0, 20))
            
            # Botón
            btn_ok = ttk.Button(frame, text="Entendido", 
                              command=ventana_alerta.destroy)
            btn_ok.pack()
            
            # Hacer que la ventana aparezca encima de todo
            ventana_alerta.lift()
            ventana_alerta.attributes('-topmost', True)
            ventana_alerta.after(100, lambda: ventana_alerta.attributes('-topmost', False))
            
            # Auto-cerrar después de 15 segundos
            ventana_alerta.after(15000, ventana_alerta.destroy)
            
        except Exception as e:
            print(f"Error al mostrar alerta: {e}")
    
    def test_conexion(self):
        """Prueba la conexión a Internet de forma simple y confiable"""
        try:
            # Probar con Google DNS
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return True
        except:
            try:
                # Si falla, probar con Cloudflare
                socket.create_connection(("1.1.1.1", 53), timeout=3)
                return True
            except:
                return False
    
    def monitorear(self):
        """Función principal de monitoreo con seguimiento de tiempo"""
        self.log_evento_detallado("🚀 Iniciando monitoreo de WiFi...", "info", 
                                 detalles=f"Verificando cada {self.intervalo_verificacion} segundos")
        
        # Verificación inicial
        self.conectado = self.test_conexion()
        if self.conectado:
            self.log_evento_detallado("✅ Conexión inicial: CONECTADO", "conectado", 
                                     detalles="Sistema iniciado con conexión estable")
        else:
            self.log_evento_detallado("❌ Conexión inicial: DESCONECTADO", "desconectado", 
                                     detalles="Sistema iniciado sin conexión")
            self.tiempo_inicio_desconexion = datetime.now()
            self.numero_desconexiones += 1
        
        while self.monitoreando:
            try:
                # Verificar conexión
                nuevo_estado = self.test_conexion()
                
                # Detectar cambio de estado
                if self.conectado != nuevo_estado:
                    if nuevo_estado:
                        # Se conectó
                        if self.tiempo_inicio_desconexion:
                            duracion_desconexion = datetime.now() - self.tiempo_inicio_desconexion
                            self.tiempo_total_desconexion += duracion_desconexion
                            
                            self.log_evento_detallado("🔄 RECONECTADO", "conectado", 
                                                     duracion=duracion_desconexion,
                                                     detalles=f"Desconexión #{self.numero_desconexiones} resuelta")
                            
                            self.tiempo_inicio_desconexion = None
                        else:
                            self.log_evento_detallado("🔄 RECONECTADO", "conectado", 
                                                     detalles="Conexión restablecida")
                        
                        self.conectado = True
                        
                        # Enviar notificación
                        self.queue.put(("notificacion", "Se restableció la conexión a Internet"))
                        
                    else:
                        # Se desconectó
                        self.tiempo_inicio_desconexion = datetime.now()
                        self.numero_desconexiones += 1
                        
                        self.log_evento_detallado("💥 DESCONECTADO", "desconectado", 
                                                 detalles=f"Desconexión #{self.numero_desconexiones} detectada")
                        
                        self.conectado = False
                        
                        # Enviar alertas
                        self.queue.put(("notificacion", "Se perdió la conexión a Internet"))
                        if self.alertas_activas:
                            self.queue.put(("alerta_desconexion", ""))
                
                # Actualizar estadísticas
                self.actualizar_estadisticas()
                
                time.sleep(self.intervalo_verificacion)
                
            except Exception as e:
                self.log_evento_detallado(f"❌ Error en monitoreo: {e}", "info")
                time.sleep(self.intervalo_verificacion)
        
        self.log_evento_detallado("🛑 Monitoreo detenido", "info", 
                                 detalles="Sistema de monitoreo detenido")

def main():
    """Función principal con interfaz gráfica mejorada"""
    try:
        # Crear y ejecutar la aplicación GUI
        app = MonitorWiFiGUI()
        app.root.mainloop()
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()
