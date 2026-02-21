#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Torre de Hanoi - Solución con visualización gráfica
T(n) = 2^n - 1 movimientos mínimos para n discos
Requiere: Python 3.x con tkinter (incluido en instalación estándar)
"""
import tkinter as tk
from tkinter import ttk, messagebox


def T(n: int) -> int:
    """
    Número mínimo de movimientos para trasladar n discos.
    T(n) = 2*T(n-1) + 1, T(1) = 1  =>  T(n) = 2^n - 1
    """
    if n <= 0:
        return 0
    return 2**n - 1


def hanoi_movimientos(n: int, origen: int, destino: int, auxiliar: int) -> list:
    """
    Genera la secuencia de movimientos óptimos (tuplas origen, destino).
    """
    if n == 0:
        return []
    movs = []
    movs.extend(hanoi_movimientos(n - 1, origen, auxiliar, destino))
    movs.append((origen, destino))
    movs.extend(hanoi_movimientos(n - 1, auxiliar, destino, origen))
    return movs


class TorreHanoiApp:
    """Interfaz gráfica profesional para la Torre de Hanoi."""

    # Paleta de colores moderna
    COLORS = {
        "bg": "#1a1a2e",
        "card": "#16213e",
        "accent": "#e94560",
        "accent2": "#0f3460",
        "text": "#eaeaea",
        "success": "#4ade80",
        "warning": "#fbbf24",
        "disc_base": "#e94560",
        "peg": "#0f3460",
        "canvas_bg": "#0f0f23",
    }

    MAX_DISCOS = 8  # Límite moderado para evitar saturar recursos del PC

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Torre de Hanoi - T(n) = 2ⁿ − 1")
        self.root.geometry("900x700")
        self.root.configure(bg=self.COLORS["bg"])
        self.root.resizable(True, True)
        self.root.minsize(700, 550)

        # Estado
        self.n_discos = 4
        self.movimientos = []
        self.mov_actual = 0
        self.animando = False
        self.delay_ms = 500
        self.discos_objetos = {}  # id disco -> objeto canvas
        self.peg_positions = []   # posiciones x de los 3 palos

        self._crear_estilos()
        self._crear_ui()
        self._actualizar_torre()

    def _crear_estilos(self):
        """Estilos para ttk."""
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Accent.TButton",
            background=self.COLORS["accent"],
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            padding=(16, 8),
        )
        style.map("Accent.TButton", background=[("active", "#ff6b6b")])

        style.configure(
            "Card.TFrame",
            background=self.COLORS["card"],
        )

        style.configure(
            "Card.TLabel",
            background=self.COLORS["card"],
            foreground=self.COLORS["text"],
            font=("Segoe UI", 11),
        )

        style.configure(
            "Header.TLabel",
            background=self.COLORS["bg"],
            foreground=self.COLORS["text"],
            font=("Segoe UI", 16, "bold"),
        )

        style.configure(
            "TScale",
            background=self.COLORS["card"],
            troughcolor=self.COLORS["accent2"],
        )

        style.configure(
            "TCombobox",
            background=self.COLORS["card"],
            foreground=self.COLORS["text"],
            fieldbackground=self.COLORS["card"],
            arrowcolor=self.COLORS["text"],
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", self.COLORS["card"])],
            background=[("readonly", self.COLORS["card"])],
            foreground=[("readonly", self.COLORS["text"])],
        )

    def _crear_ui(self):
        """Construye la interfaz de usuario."""
        # Header
        header = ttk.Frame(self.root, padding=20)
        header.pack(fill=tk.X)
        ttk.Label(
            header,
            text="Torre de Hanoi",
            style="Header.TLabel",
        ).pack(side=tk.LEFT)

        # Panel de control (tk.Frame para control total del fondo azul)
        control = tk.Frame(
            self.root, bg=self.COLORS["card"], padx=20, pady=20
        )
        control.pack(fill=tk.X, padx=20, pady=(0, 10))

        # Filas del panel
        row1 = tk.Frame(control, bg=self.COLORS["card"])
        row1.pack(fill=tk.X, pady=(0, 12))

        tk.Label(
            row1, text="Número de discos:",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.combo_discos = ttk.Combobox(
            row1,
            values=[str(i) for i in range(1, self.MAX_DISCOS + 1)],
            width=4,
            font=("Segoe UI", 12),
            state="readonly",
        )
        self.combo_discos.set(str(self.n_discos))
        self.combo_discos.pack(side=tk.LEFT, padx=(0, 20))
        self.combo_discos.bind("<<ComboboxSelected>>", lambda e: self._on_cambio_discos())

        tk.Label(
            row1, text="T(n) = 2ⁿ − 1 =",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        ).pack(side=tk.LEFT, padx=(0, 6))

        self.label_Tn = tk.Label(
            row1, text=f"{T(self.n_discos)} movimientos",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        )
        self.label_Tn.pack(side=tk.LEFT)

        # Velocidad
        row2 = tk.Frame(control, bg=self.COLORS["card"])
        row2.pack(fill=tk.X, pady=(0, 12))
        tk.Label(
            row2, text="Velocidad:",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        ).pack(side=tk.LEFT, padx=(0, 10))
        self.scale_velocidad = ttk.Scale(
            row2, from_=50, to=1500, orient=tk.HORIZONTAL, length=200
        )
        self.scale_velocidad.set(500)
        self.scale_velocidad.pack(side=tk.LEFT, padx=(0, 10))
        self.scale_velocidad.bind("<ButtonRelease-1>", self._on_velocidad)

        self.label_velocidad = tk.Label(
            row2, text="500 ms",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        )
        self.label_velocidad.pack(side=tk.LEFT)

        # Botones
        row3 = tk.Frame(control, bg=self.COLORS["card"])
        row3.pack(fill=tk.X)
        self.btn_iniciar = ttk.Button(
            row3,
            text="▶ Iniciar animación",
            style="Accent.TButton",
            command=self._iniciar,
        )
        self.btn_iniciar.pack(side=tk.LEFT, padx=(0, 10))

        self.btn_reset = ttk.Button(
            row3, text="↺ Reiniciar", command=self._reiniciar
        )
        self.btn_reset.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(row3, text="Siguiente paso", command=self._siguiente).pack(
            side=tk.LEFT, padx=(0, 10)
        )

        # Contador de movimientos
        self.label_mov = tk.Label(
            row3, text="Movimiento 0 / 0",
            bg=self.COLORS["card"], fg=self.COLORS["text"],
            font=("Segoe UI", 11),
        )
        self.label_mov.pack(side=tk.LEFT, padx=(20, 0))

        # Canvas para la torre
        self.canvas_frame = tk.Frame(self.root, bg=self.COLORS["bg"])
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        self.canvas = tk.Canvas(
            self.canvas_frame,
            bg=self.COLORS["canvas_bg"],
            highlightthickness=0,
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.root.bind("<Configure>", self._on_resize)

    def _on_velocidad(self, event=None):
        v = int(self.scale_velocidad.get())
        self.delay_ms = v
        self.label_velocidad.config(text=f"{v} ms")

    def _on_cambio_discos(self, event=None):
        try:
            n = int(self.combo_discos.get())
            if 1 <= n <= self.MAX_DISCOS:
                self.n_discos = n
                self.label_Tn.config(text=f"{T(n)} movimientos")
                self._reiniciar()
        except (ValueError, TypeError):
            pass

    def _on_resize(self, event=None):
        if hasattr(self, "canvas") and self.canvas.winfo_exists():
            self._actualizar_torre()

    def _actualizar_torre(self):
        """Redibuja la torre con el estado actual."""
        self.canvas.delete("all")
        w = self.canvas.winfo_width() or 700
        h = self.canvas.winfo_height() or 400

        if w <= 1 or h <= 1:
            return

        # Posiciones de los 3 palos
        self.peg_positions = [w * 0.2, w * 0.5, w * 0.8]
        peg_width = max(8, w // 80)
        peg_height = h * 0.6
        base_y = h * 0.85
        top_y = base_y - peg_height

        # Base
        self.canvas.create_rectangle(
            0, base_y, w, h, fill=self.COLORS["accent2"], outline=""
        )

        # 3 palos
        for x in self.peg_positions:
            cx = x - peg_width // 2
            self.canvas.create_rectangle(
                cx, top_y, cx + peg_width, base_y,
                fill=self.COLORS["peg"], outline="#1a1a2e"
            )

        # Etiquetas
        for i, x in enumerate(self.peg_positions):
            self.canvas.create_text(
                x, base_y + 25,
                text=["Origen (1)", "Destino (2)", "Auxiliar (3)"][i],
                fill=self.COLORS["text"], font=("Segoe UI", 10)
            )

        # Discos en cada palo
        palos = [[], [], []]
        for i, (o, d) in enumerate(self.movimientos[: self.mov_actual]):
            pass  # Reconstruimos estado
        palos[0] = list(range(self.n_discos, 0, -1))
        palos[1] = []
        palos[2] = []

        for o, d in self.movimientos[: self.mov_actual]:
            disco = palos[o - 1].pop()
            palos[d - 1].append(disco)

        # Dibujar discos
        disco_height = min(20, (base_y - top_y) / (self.n_discos + 2))
        disco_max_width = w // 4
        disco_min_width = 25

        for peg_idx, p in enumerate(self.peg_positions):
            stack = palos[peg_idx]
            for i, d in enumerate(stack):
                size_ratio = d / max(self.n_discos, 1)
                disco_w = disco_min_width + (disco_max_width - disco_min_width) * size_ratio
                y = base_y - (i + 1) * disco_height - peg_width
                x1 = p - disco_w / 2
                x2 = p + disco_w / 2

                hue = (d - 1) / max(self.n_discos, 1)
                r = int(233 + (255 - 233) * (1 - hue))
                g = int(69 + (107 - 69) * (1 - hue))
                b = int(96 + (107 - 96) * (1 - hue))
                color = f"#{r:02x}{g:02x}{b:02x}"

                self.canvas.create_rectangle(
                    x1, y, x2, y + disco_height,
                    fill=color, outline="#1a1a2e", width=1
                )
                self.canvas.create_text(
                    p, y + disco_height / 2,
                    text=str(d), fill="white", font=("Segoe UI", 9, "bold")
                )

        self.label_mov.config(
            text=f"Movimiento {self.mov_actual} / {len(self.movimientos)}"
        )

    def _reiniciar(self):
        self.animando = False
        self.movimientos = hanoi_movimientos(
            self.n_discos, 1, 2, 3
        )
        self.mov_actual = 0
        self._actualizar_torre()
        self.btn_iniciar.config(state=tk.NORMAL)

    def _siguiente(self):
        if self.mov_actual < len(self.movimientos):
            self.mov_actual += 1
            self._actualizar_torre()
            if self.mov_actual == len(self.movimientos):
                messagebox.showinfo(
                    "Completado",
                    f"¡Torre completada!\n"
                    f"Total: {len(self.movimientos)} movimientos = 2^{self.n_discos} - 1"
                )

    def _iniciar(self):
        if self.animando or self.mov_actual >= len(self.movimientos):
            self._reiniciar()
        self.animando = True
        self.btn_iniciar.config(state=tk.DISABLED)
        self._animar_siguiente()

    def _animar_siguiente(self):
        if not self.animando:
            return
        if self.mov_actual >= len(self.movimientos):
            self.animando = False
            self.btn_iniciar.config(state=tk.NORMAL)
            messagebox.showinfo(
                "Completado",
                f"¡Torre completada!\n"
                f"Total: {len(self.movimientos)} movimientos = 2^{self.n_discos} - 1"
            )
            return
        self.mov_actual += 1
        self._actualizar_torre()
        self.root.after(self.delay_ms, self._animar_siguiente)

    def run(self):
        self._reiniciar()
        self.root.mainloop()


def main():
    """Punto de entrada."""
    app = TorreHanoiApp()
    app.run()


if __name__ == "__main__":
    main()
