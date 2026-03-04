import customtkinter as ctk
import tkinter as tk
import math
import pygame
import os

ALARM_FILE = "alarm.mp3"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class UltraTimer(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Ultra Modern Timer")
        self.geometry("420x600")
        self.resizable(False, False)
        
        pygame.mixer.init()

        self.total_seconds = 0
        self.initial_seconds = 0
        self.running = False

        self.create_background()
        self.create_glass_panel()
        self.animate_background()

    # ---------- Градієнтний фон ----------
    def create_background(self):
        self.canvas_bg = tk.Canvas(self, width=420, height=600, highlightthickness=0)
        self.canvas_bg.place(x=0, y=0)
        self.draw_gradient("#667eea", "#764ba2")

    def draw_gradient(self, color1, color2):
        for i in range(600):
            r1, g1, b1 = self.winfo_rgb(color1)
            r2, g2, b2 = self.winfo_rgb(color2)

            r = int(r1 + (r2 - r1) * i / 600) >> 8
            g = int(g1 + (g2 - g1) * i / 600) >> 8
            b = int(b1 + (b2 - b1) * i / 600) >> 8

            color = f"#{r:02x}{g:02x}{b:02x}"
            self.canvas_bg.create_line(0, i, 420, i, fill=color)

    # ---------- Скляна панель ----------
    def create_glass_panel(self):
        self.glass = ctk.CTkFrame(self,
                                  width=350,
                                  height=500,
                                  corner_radius=30,
                                  fg_color=("#ffffff", "#1a1a1a"),
                                  bg_color="transparent")
        self.glass.place(relx=0.5, rely=0.5, anchor="center")

        self.create_ui()

    # ---------- UI ----------
    def create_ui(self):
        title = ctk.CTkLabel(self.glass,
                             text="TIMER",
                             font=("Segoe UI", 24, "bold"))
        title.pack(pady=15)

        input_frame = ctk.CTkFrame(self.glass, fg_color="transparent")
        input_frame.pack(pady=10)

        self.min_entry = ctk.CTkEntry(input_frame, width=60, placeholder_text="Хв")
        self.min_entry.pack(side="left", padx=5)

        self.sec_entry = ctk.CTkEntry(input_frame, width=60, placeholder_text="Сек")
        self.sec_entry.pack(side="left", padx=5)

        # КРУГЛИЙ ПРОГРЕС
        self.canvas = tk.Canvas(self.glass, width=250, height=250,
                                bg=self.glass.cget("fg_color")[1],
                                highlightthickness=0)
        self.canvas.pack(pady=20)

        self.arc = self.canvas.create_arc(20, 20, 230, 230,
                                          start=90, extent=0,
                                          width=15,
                                          style="arc",
                                          outline="#4CAF50")

        self.time_text = self.canvas.create_text(125, 125,
                                                 text="00:00",
                                                 fill="white",
                                                 font=("Segoe UI", 28, "bold"))

        btn_frame = ctk.CTkFrame(self.glass, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(btn_frame, text="Старт",
                      command=self.start_timer).pack(side="left", padx=5)

        ctk.CTkButton(btn_frame, text="Пауза",
                      command=self.pause_timer).pack(side="left", padx=5)

        ctk.CTkButton(btn_frame, text="Скинути",
                      command=self.reset_timer).pack(side="left", padx=5)

    # ---------- Логіка ----------
    def update_display(self):
        minutes = self.total_seconds // 60
        seconds = self.total_seconds % 60
        time_string = f"{minutes:02}:{seconds:02}"

        # Плавна анімація тексту
        self.canvas.itemconfig(self.time_text, text=time_string)

        if self.initial_seconds > 0:
            progress = (self.initial_seconds - self.total_seconds) / self.initial_seconds
            extent = -360 * progress
            self.canvas.itemconfig(self.arc, extent=extent)

            # Зміна кольору
            if progress < 0.5:
                color = "#4CAF50"
            elif progress < 0.8:
                color = "#FFC107"
            else:
                color = "#F44336"

            self.canvas.itemconfig(self.arc, outline=color)

    def countdown(self):
        if self.running and self.total_seconds > 0:
            self.total_seconds -= 1
            self.update_display()
            self.after(1000, self.countdown)
        elif self.total_seconds == 0 and self.running:
            self.running = False
            self.play_alarm()

    def start_timer(self):
        if not self.running:
            if self.total_seconds == 0:
                try:
                    minutes = int(self.min_entry.get() or 0)
                    seconds = int(self.sec_entry.get() or 0)
                except:
                    return

                self.total_seconds = minutes * 60 + seconds
                self.initial_seconds = self.total_seconds

            if self.total_seconds > 0:
                self.running = True
                self.countdown()

    def pause_timer(self):
        self.running = False

    def reset_timer(self):
        self.running = False
        self.total_seconds = 0
        self.initial_seconds = 0
        self.update_display()
        self.canvas.itemconfig(self.arc, extent=0)

    def play_alarm(self):
        if os.path.exists(ALARM_FILE):
            pygame.mixer.music.load(ALARM_FILE)
            pygame.mixer.music.play()

    def animate_background(self):
        # Легка анімація фону
        self.after(50, self.animate_background)


if __name__ == "__main__":
    app = UltraTimer()
    app.mainloop()