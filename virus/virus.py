import tkinter as tk
import random
import copy

# --- CONFIGURACIÓN DE MAPA EN ESCALA 4X ---
GRID_W = 136  
GRID_H = 44   

COLOR_OCEANO = "#02040A"
COLOR_SANO = "#00F5FF"       
COLOR_ALERTA = "#FF6B00"     
COLOR_PELIGRO = "#FF0055"    
COLOR_SOMBRA1 = "#0F1320"    
COLOR_SOMBRA2 = "#0A0D16"    

OCEANO = -1
SANO = 0
INFI_NARANJA = 1
INFI_ROJO = 2

class SimuladorPlague4XCronologico:
    def __init__(self, root):
        self.root = root
        self.root.title("☣️ HISTORICAL COVID-19 TRACKER - CRONOLOGÍA DE PRECISIÓN")
        self.root.geometry("1280x780")
        self.root.configure(bg="#020306")

        # Variables Históricas
        self.anio = 2019
        self.mes = 11
        self.muertos = 0
        self.simulando = False
        
        # Sistema de Cámara (Zoom y Arrastre Suave)
        self.factor_zoom = 0.65  
        self.pan_x = 280
        self.pan_y = 80
        self.start_x = 0
        self.start_y = 0

        # Generar Geografía Escala 4x
        self.matriz = [[OCEANO for _ in range(GRID_H)] for _ in range(GRID_W)]
        self.generar_geografia_4x()

        # --- ESTRUCTURA DE LA INTERFAZ ---
        self.panel = tk.Frame(root, bg="#060913", width=380)
        self.panel.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        self.panel.pack_propagate(False)

        tk.Label(self.panel, text="CRÓNICA GLOBAL COVID-19", font=("Courier New", 14, "bold"), bg="#060913", fg="#FF0055").pack(pady=10)

        self.lbl_fecha = self.crear_item_panel("CRONOLOGÍA:", "Noviembre, 2019", "#FFFF00")
        self.lbl_muertos = self.crear_item_panel("FALLECIDOS GLOBALES:", "0", "#FF1744")
        self.lbl_infectados = self.crear_item_panel("CASOS ACTIVOS:", "0", COLOR_ALERTA)
        self.lbl_fase = self.crear_item_panel("ALERTA OMS:", "MONITOREO PREVIO", "#00E676")

        # Botones y controles abajo del panel izquierdo
        self.btn_brote = tk.Button(self.panel, text="☣️ INICIAR PACIENTE CERO", font=("Arial", 12, "bold"),
                                   bg="#FF0055", fg="white", activebackground="#D50000", relief="flat", cursor="hand2",
                                   command=self.comenzar_crisis)
        self.btn_brote.pack(side=tk.BOTTOM, fill=tk.X, padx=15, pady=15)

        instrucciones = "🖱️ ARRASTRAR MAPA: Click Izquierdo + Mover\n⚙️ ZOOM: Rueda del Ratón (Scroll)"
        tk.Label(self.panel, text=instrucciones, font=("Arial", 8, "italic"), bg="#060913", fg="#57606A", justify=tk.LEFT).pack(side=tk.BOTTOM, pady=5)

        # Historial dinámico en el centro del panel
        tk.Label(self.panel, text="DIARIO OFICIAL DE LA PANDEMIA", font=("Arial", 10, "bold"), bg="#060913", fg="#8B949E").pack(pady=(15, 2))
        self.txt_log = tk.Text(self.panel, bg="#010307", fg="#00FF66", font=("Courier New", 9), wrap=tk.WORD, bd=0)
        self.txt_log.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

        # LIENZO DEL MAPA MUNDIAL EXPANDIBLE
        self.canvas = tk.Canvas(root, bg=COLOR_OCEANO, highlightthickness=0)
        self.canvas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Eventos del Mouse
        self.canvas.bind("<ButtonPress-1>", self.iniciar_paneo)
        self.canvas.bind("<B1-Motion>", self.mover_paneo)
        self.canvas.bind("<MouseWheel>", self.zoom_mouse)
        self.canvas.bind("<Button-4>", self.zoom_mouse)
        self.canvas.bind("<Button-5>", self.zoom_mouse)

        self.log_evento("SISTEMA DE CRONOLOGÍA DETALLADA REINICIADO. Velocidad reducida a 1.5s por mes.")
        self.renderizar_mundo_3d()

    def crear_item_panel(self, titulo, default, color):
        f = tk.Frame(self.panel, bg="#060913")
        f.pack(fill=tk.X, padx=15, pady=5)
        tk.Label(f, text=titulo, font=("Arial", 9, "bold"), bg="#060913", fg="#8B949E").pack(side=tk.LEFT)
        lbl = tk.Label(f, text=default, font=("Courier New", 12, "bold"), bg="#060913", fg=color)
        lbl.pack(side=tk.RIGHT)
        return lbl

    def log_evento(self, texto):
        self.txt_log.insert(tk.END, f"\n📝 {texto}\n")
        self.txt_log.see(tk.END)

    def generar_geografia_4x(self):
        def circulo_tierra(cx, cy, r):
            for x in range(GRID_W):
                for y in range(GRID_H):
                    if ((x - cx)**2 + (y - cy)**2)**0.5 < r + random.uniform(-r*0.1, r*0.1):
                        if 0 <= x < GRID_W and 0 <= y < GRID_H:
                            self.matriz[x][y] = SANO

        # América del Norte
        circulo_tierra(20, 12, 9)
        circulo_tierra(30, 10, 8)
        # América del Sur
        circulo_tierra(28, 30, 9)
        circulo_tierra(34, 38, 5)
        # Centroamérica
        for x in range(22, 29): self.matriz[x][21] = SANO
        # Europa y África
        circulo_tierra(68, 11, 9)  
        circulo_tierra(70, 28, 10) 
        circulo_tierra(74, 37, 6)   
        # Asia
        circulo_tierra(100, 13, 13)
        circulo_tierra(116, 14, 10)
        circulo_tierra(92, 18, 7)
        # Oceanía
        circulo_tierra(118, 35, 6)

    def iniciar_paneo(self, event):
        self.start_x = event.x
        self.start_y = event.y

    def mover_paneo(self, event):
        self.pan_x += event.x - self.start_x
        self.pan_y += event.y - self.start_y
        self.start_x = event.x
        self.start_y = event.y
        self.renderizar_mundo_3d()

    def zoom_mouse(self, event):
        if event.num == 4 or event.delta > 0:
            self.factor_zoom *= 1.12
        elif event.num == 5 or event.delta < 0:
            self.factor_zoom /= 1.12
        self.factor_zoom = max(0.3, min(self.factor_zoom, 3.5))
        self.renderizar_mundo_3d()

    def renderizar_mundo_3d(self):
        self.canvas.delete("all")
        base = 15 * self.factor_zoom

        cw = self.canvas.winfo_width()
        ch = self.canvas.winfo_height()
        if cw <= 1: cw, ch = 900, 700 

        for y in range(GRID_H):
            for x in range(GRID_W):
                estado = self.matriz[x][y]
                if estado == OCEANO: continue

                if estado == SANO:
                    h = 4 * self.factor_zoom
                    color_top = COLOR_SANO
                elif estado == INFI_NARANJA:
                    h = 20 * self.factor_zoom
                    color_top = COLOR_ALERTA
                else:
                    h = 48 * self.factor_zoom  
                    color_top = COLOR_PELIGRO

                iso_x = self.pan_x + (x - y) * (base * 1.05)
                iso_y = self.pan_y + (x + y) * (base * 0.52)

                if iso_x < -40 or iso_x > cw + 40 or iso_y < -40 or iso_y > ch + 80:
                    continue

                p_top = [iso_x, iso_y - h,  iso_x + base*1.05, iso_y + base*0.52 - h,  iso_x, iso_y + base*1.05 - h,  iso_x - base*1.05, iso_y + base*0.52 - h]
                p_left = [iso_x - base*1.05, iso_y + base*0.52 - h,  iso_x, iso_y + base*1.05 - h,  iso_x, iso_y + base*1.05,  iso_x - base*1.05, iso_y + base*0.52]
                p_right = [iso_x, iso_y + base*1.05 - h,  iso_x + base*1.05, iso_y + base*0.52 - h,  iso_x + base*1.05, iso_y + base*0.52,  iso_x, iso_y + base*1.05]

                self.canvas.create_polygon(p_left, fill=COLOR_SOMBRA1, outline="#02050B")
                self.canvas.create_polygon(p_right, fill=COLOR_SOMBRA2, outline="#02050B")
                self.canvas.create_polygon(p_top, fill=color_top, outline="#141926")

    def comenzar_crisis(self):
        if not self.simulando:
            self.simulando = True
            self.btn_brote.config(state=tk.DISABLED, bg="#1F2937", text="EJECUTANDO LÍNEA TEMPORAL")
            self.matriz[100][13] = INFI_ROJO
            self.renderizar_mundo_3d()
            self.ciclo_ejecucion()

    # --- HISTORIAL COMPLETO MES A MES (2019 - 2023) ---
    def avanzar_calendario(self):
        self.mes += 1
        if self.mes > 12:
            self.mes = 1
            self.anio += 1

        meses_lista = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
        self.lbl_fecha.config(text=f"{meses_lista[self.mes-1]}, {self.anio}")

        # --- LÍNEA DE TIEMPO EXTENDIDA REALISTA ---
        if self.anio == 2019:
            if self.mes == 11:
                self.lbl_fase.config(text="PACIENTE CERO", fg="#FF9100")
                self.log_evento("[NOV 2019] Brote inicial oculto en el mercado de Wuhan. Neumonías de origen desconocido ponen en alerta a médicos locales.")
            elif self.mes == 12:
                self.log_evento("[DIC 2019] El Dr. Li Wenliang advierte sobre un virus similar al SARS. El brote es oficialmente notificado a las autoridades de salud.")

        elif self.anio == 2020:
            if self.mes == 1:
                self.lbl_fase.config(text="ALERTA NACIONAL", fg="#FF5500")
                self.log_evento("[ENE 2020] China aisla por completo la provincia de Hubei. Se secuencia el genoma del virus. Primeros casos en aviones internacionales.")
            elif self.mes == 2:
                self.log_evento("[FEB 2020] La enfermedad recibe el nombre de COVID-19. Cuarentena extrema en el crucero Diamond Princess en Japón.")
            elif self.mes == 3:
                self.lbl_fase.config(text="🚨 PANDEMIA GLOBAL", fg="#FF0055")
                self.log_evento("[MAR 2020] LA OMS DECLARA LA PANDEMIA. Italia, España e Hispanoamérica entran en confinamiento estricto. Cierran fronteras mundiales.")
            elif self.mes == 4:
                self.log_evento("[ABR 2020] Nueva York se convierte en zona de desastre. Hospitales de campaña en Central Park. El 50% de la humanidad está encerrada.")
            elif self.mes == 6:
                self.log_evento("[JUN 2020] Colapso de oxígeno y morgues móviles en América Latina. Brasil y Ecuador registran situaciones sanitarias extremas.")
            elif self.mes == 8:
                self.log_evento("[AGO 2020] Ensayos clínicos de vacunas avanzan a fase 3. Se debate el uso obligatorio generalizado de mascarillas.")
            elif self.mes == 10:
                self.log_evento("[OCT 2020] Segunda gran ola en Europa. Regresan los toques de queda nocturnos y restricciones masivas en comercios.")
            elif self.mes == 12:
                self.lbl_fase.config(text="VACUNACIÓN DE EMER.", fg="#00E676")
                self.log_evento("[DIC 2020] Reino Unido y EE.UU. inician la vacunación pública masiva con la tecnología de ARNm (Pfizer).")

        elif self.anio == 2021:
            if self.mes == 1:
                self.log_evento("[ENE 2021] El planeta supera los 100 millones de contagios. Confinamientos intermitentes por nuevas variantes europeas.")
            elif self.mes == 4:
                self.lbl_fase.config(text="VARIANTE DELTA 🧬", fg="#AA00FF")
                self.log_evento("[ABR 2021] Crisis humanitaria en India. La variante Delta rompe récords mundiales de mortalidad. Satura los crematorios.")
            elif self.mes == 7:
                self.log_evento("[JUL 2021] Los Juegos Olímpicos de Tokio se celebran insólitamente en estadios completamente vacíos y bajo estrictas burbujas.")
            elif self.mes == 10:
                self.log_evento("[OCT 2021] Las campañas de vacunación logran bajar la letalidad general en países desarrollados, abriendo paso a la reactivación.")
            elif self.mes == 11:
                self.lbl_fase.config(text="MUTACIÓN ÓMICRON", fg="#FF3D00")
                self.log_evento("[NOV 2021] Científicos en Sudáfrica detectan la variante Ómicron, con una capacidad de contagio nunca antes vista.")

        elif self.anio == 2022:
            if self.mes == 1:
                self.log_evento("[ENE 2022] Ómicron explota a nivel mundial causando el mayor pico de contagios de la historia. Las vacunas salvan de muertes masivas.")
            elif self.mes == 4:
                self.log_evento("[ABR 2022] China mantiene su política radical de 'Zero COVID' y confina por completo la metrópolis financiera de Shanghái.")
            elif self.mes == 8:
                self.log_evento("[AGO 2022] La mayoría de los países eliminan el uso obligatorio de mascarillas en exteriores y abren aeropuertos sin restricciones.")
            elif self.mes == 12:
                self.log_evento("[DIC 2022] China relaja de golpe todas las medidas restrictivas tras históricas protestas civiles de su población.")

        elif self.anio == 2023:
            if self.mes == 1:
                self.lbl_fase.config(text="TRANSICIÓN ENDÉMICA", fg="#00E676")
                self.log_evento("[ENE 2023] El virus se debilita globalmente. Los sistemas de salud tratan la enfermedad de forma similar a una influenza estacional.")
            elif self.mes == 5:
                self.lbl_fase.config(text="✅ FIN DE LA EMERGENCIA", fg="#00FF66")
                self.log_evento("[MAY 2023] FIN DE LA CRISIS MUNDIAL: La OMS levanta de forma oficial el estado de Emergencia Sanitaria Global. Fin del capítulo.")
            elif self.mes == 12:
                self.simulando = False
                self.log_evento("[DICIEMBRE 2023] La simulación ha finalizado con éxito. El virus quedó integrado como endémico en la población mundial.")

    def procesar_contagios(self):
        nueva_matriz = copy.deepcopy(self.matriz)
        tasa_contagio = 0.28
        if self.anio == 2021: tasa_contagio = 0.40
        if self.anio == 2022: tasa_contagio = 0.65

        for x in range(GRID_W):
            for y in range(GRID_H):
                estado = self.matriz[x][y]
                if estado == OCEANO: continue

                vecinos = 0
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if i == 0 and j == 0: continue
                        nx, ny = x + i, y + j
                        if 0 <= nx < GRID_W and 0 <= ny < GRID_H:
                            if self.matriz[nx][ny] in (INFI_NARANJA, INFI_ROJO):
                                vecinos += 1

                if estado == SANO and vecinos >= 1:
                    vacunacion = 0.80 if self.anio >= 2022 else 0.0
                    if random.random() < (tasa_contagio - (tasa_contagio * vacunacion)):
                        nueva_matriz[x][y] = INFI_NARANJA
                elif estado == INFI_NARANJA:
                    if random.random() < 0.12:
                        nueva_matriz[x][y] = INFI_ROJO
                        if self.anio <= 2021: self.muertos += random.randint(15000, 35000)
                    elif random.random() < 0.22:
                        nueva_matriz[x][y] = SANO
                elif estado == INFI_ROJO:
                    self.muertos += random.randint(30000, 75000)
                    if random.random() < 0.28:
                        nueva_matriz[x][y] = SANO

        # Vuelos internacionales espontáneos
        if self.anio >= 2020 and random.random() < 0.42:
            sanas = [(cx, cy) for cx in range(GRID_W) for cy in range(GRID_H) if self.matriz[cx][cy] == SANO]
            if sanas:
                rx, ry = random.choice(sanas)
                nueva_matriz[rx][ry] = INFI_NARANJA

        self.matriz = nueva_matriz

    def ciclo_ejecucion(self):
        if self.simulando:
            self.avanzar_calendario()
            self.procesar_contagios()
            self.renderizar_mundo_3d()
            
            enfermos = sum(1 for x in range(GRID_W) for y in range(GRID_H) if self.matriz[x][y] in (INFI_NARANJA, INFI_ROJO))
            self.lbl_infectados.config(text=f"{enfermos}")
            self.lbl_muertos.config(text=f"{self.muertos:,}")

            # EL CAMBIO CLAVE: 1500ms (1.5 segundos) de espera por mes para lectura cómoda
            self.root.after(1500, self.ciclo_ejecucion)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorPlague4XCronologico(root)
    root.mainloop()