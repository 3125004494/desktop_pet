import math
import random
import tkinter as tk
from dataclasses import dataclass
from tkinter import messagebox


TRANSPARENT_COLOR = "#ff00ff"
WINDOW_SIZE = 320


@dataclass(frozen=True)
class CatPalette:
    ink: str = "#202b32"
    soft_ink: str = "#3c464c"
    stripe: str = "#646b6d"
    dark_tabby: str = "#4d555b"
    mid_gray: str = "#928f89"
    silver: str = "#c4beb4"
    warm_silver: str = "#d8d1c5"
    face_cream: str = "#f7eddb"
    chest_cream: str = "#fff4e4"
    ear_peach: str = "#efb299"
    ear_line: str = "#c77e6c"
    blush: str = "#f2c3ad"
    amber: str = "#e18d2f"
    gold: str = "#ffc759"
    nose: str = "#d98762"
    mouth: str = "#8c5141"
    ground: str = "#ad9384"


class SilverTabbyRenderer:
    def __init__(self, canvas: tk.Canvas, palette: CatPalette) -> None:
        self.canvas = canvas
        self.palette = palette
        self.fur = self.make_fur()

    def make_fur(self) -> list[tuple[float, float, float, float, str]]:
        rng = random.Random(47)
        colors = ["#eee5d7", "#d1cbc1", "#aaa8a2", "#787f82", "#5f676b"]
        strokes = []
        for _ in range(92):
            x = rng.uniform(50, 252)
            y = rng.uniform(76, 238)
            length = rng.uniform(3.0, 10.0)
            tilt = rng.uniform(-5.5, 5.5)
            strokes.append((x, y, length, tilt, rng.choice(colors)))
        return strokes

    def oval_stack(self, x1: float, y1: float, x2: float, y2: float, colors: list[str]) -> None:
        for index, color in enumerate(colors):
            inset_x = (x2 - x1) * 0.026 * index
            inset_y = (y2 - y1) * 0.026 * index
            self.canvas.create_oval(
                x1 + inset_x,
                y1 + inset_y,
                x2 - inset_x,
                y2 - inset_y,
                fill=color,
                outline="",
                tags="pet",
            )

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str, width: int = 2) -> None:
        self.canvas.create_line(x1, y1, x2, y2, fill=color, width=width, capstyle=tk.ROUND, tags="pet")

    def polygon(self, points: list[float], fill: str, outline: str = "", width: int = 1) -> None:
        self.canvas.create_polygon(points, smooth=True, fill=fill, outline=outline, width=width, tags="pet")

    def draw(self, frame: int, mood: str, blink: bool) -> None:
        self.canvas.delete("pet")
        t = frame / 12
        bounce = math.sin(t * 0.68) * 2.4
        excited = mood == "excited"
        happy = mood == "happy"
        hop = abs(math.sin(t * 1.9)) * 9 if excited else 0
        y = bounce - hop
        breathe = math.sin(t) * 2.2

        self.draw_ground()
        self.draw_tail(y, t, excited)
        self.draw_body(y, breathe)
        self.draw_ears(y)
        self.draw_head(y, breathe)
        self.draw_markings(y, t)
        self.draw_face(y, blink or happy)
        self.draw_whiskers(y)
        self.draw_front_fluff(y, breathe)

        if happy or excited:
            self.canvas.create_text(
                255,
                58 + math.sin(t * 2) * 5,
                text="\u2665",
                fill="#ff6685",
                font=("Segoe UI Symbol", 24, "bold"),
                tags="pet",
            )

    def draw_ground(self) -> None:
        self.canvas.create_oval(54, 252, 263, 276, fill="#000000", outline="", stipple="gray75", tags="pet")
        self.canvas.create_arc(48, 247, 269, 282, start=4, extent=344, outline=self.palette.ground, width=2, tags="pet")

    def draw_tail(self, y: float, t: float, excited: bool) -> None:
        wave = math.sin(t * 1.45) * 8 + (12 if excited else 0)
        p = self.palette
        tail = [
            219,
            205 + y,
            285,
            179 + y + wave,
            264,
            104 + y + wave * 0.35,
            225,
            119 + y,
            232,
            194 + y,
        ]
        self.polygon(tail, p.dark_tabby, p.ink, 3)
        self.polygon(
            [
                232,
                194 + y,
                266,
                174 + y + wave,
                251,
                124 + y + wave * 0.28,
                232,
                135 + y,
            ],
            p.silver,
        )
        for top, width in ((112, 5), (137, 5), (164, 4), (190, 4)):
            self.canvas.create_arc(
                227,
                top + y + wave * 0.22,
                279,
                top + 39 + y + wave * 0.30,
                start=113,
                extent=92,
                style=tk.ARC,
                outline=p.stripe,
                width=width,
                tags="pet",
            )

    def draw_body(self, y: float, breathe: float) -> None:
        p = self.palette
        self.oval_stack(
            62,
            121 + y,
            240,
            261 + y + breathe,
            [p.ink, p.dark_tabby, p.mid_gray, p.silver, p.warm_silver],
        )
        self.canvas.create_oval(76, 156 + y, 222, 250 + y, fill=p.face_cream, outline="", tags="pet")
        self.canvas.create_oval(91, 177 + y, 206, 254 + y, fill=p.chest_cream, outline="", tags="pet")

        for x1, x2 in ((75, 124), (183, 232)):
            self.canvas.create_oval(x1, 225 + y, x2, 260 + y, fill=p.warm_silver, outline=p.ink, width=2, tags="pet")
        for x in (91, 105, 199, 213):
            self.line(x, 242 + y, x + 4, 253 + y, "#777b7a", 2)

        for x, start in ((73, 204), (95, 191), (205, 191), (227, 204)):
            self.canvas.create_arc(x - 18, start + y - 38, x + 53, start + y + 4, start=200, extent=100, style=tk.ARC, outline=p.stripe, width=4, tags="pet")

    def draw_ears(self, y: float) -> None:
        p = self.palette
        self.polygon([59, 123 + y, 84, 31 + y, 133, 113 + y], p.mid_gray, p.ink, 3)
        self.polygon([176, 113 + y, 226, 31 + y, 251, 123 + y], p.mid_gray, p.ink, 3)
        self.polygon([76, 104 + y, 88, 55 + y, 118, 103 + y], p.ear_peach)
        self.polygon([191, 103 + y, 222, 55 + y, 234, 104 + y], p.ear_peach)
        for offset in (0, 6, 12, 18):
            self.line(90 + offset * 0.3, 61 + y, 111 - offset * 0.55, 101 + y, p.ear_line, 1)
            self.line(220 - offset * 0.3, 61 + y, 199 + offset * 0.55, 101 + y, p.ear_line, 1)

    def draw_head(self, y: float, breathe: float) -> None:
        p = self.palette
        self.oval_stack(
            47,
            68 + y,
            253,
            209 + y + breathe,
            [p.soft_ink, p.mid_gray, p.silver, p.warm_silver],
        )
        self.canvas.create_oval(67, 122 + y, 141, 178 + y, fill=p.face_cream, outline="", tags="pet")
        self.canvas.create_oval(168, 122 + y, 242, 178 + y, fill=p.face_cream, outline="", tags="pet")
        self.canvas.create_oval(92, 135 + y, 217, 199 + y, fill=p.chest_cream, outline="", tags="pet")
        self.canvas.create_arc(75, 163 + y, 225, 224 + y, start=190, extent=160, style=tk.ARC, outline="#c8b9a9", width=7, tags="pet")

    def draw_markings(self, y: float, t: float) -> None:
        p = self.palette
        crown = [
            (0, 76, 119, 14),
            (-18, 79, 116, 11),
            (18, 79, 116, 11),
            (-36, 89, 115, 9),
            (36, 89, 115, 9),
        ]
        for dx, top, bottom, half in crown:
            self.polygon([150 + dx, top + y, 150 - half + dx, bottom + y, 150 + half + dx, bottom + y], p.stripe)

        for side in (-1, 1):
            left = 64 if side < 0 else 190
            for row, top in enumerate((120, 141, 162)):
                self.canvas.create_arc(
                    left,
                    top + y - 14,
                    left + 58,
                    top + y + 16,
                    start=18 if side < 0 else 162,
                    extent=100 if side < 0 else -100,
                    style=tk.ARC,
                    outline=p.stripe,
                    width=4 - (row // 2),
                    tags="pet",
                )

        for x, yy, length, tilt, color in self.fur:
            if 84 < x < 221 and 126 < yy < 190:
                continue
            sway = math.sin(t + x * 0.035) * 0.9
            self.line(x, yy + y, x + tilt + sway, yy + y + length, color, 1)

    def draw_eye(self, x1: float, y1: float, x2: float, y2: float, y: float) -> None:
        p = self.palette
        self.canvas.create_oval(x1, y1 + y, x2, y2 + y, fill="#101b20", outline="#0a1115", width=2, tags="pet")
        self.canvas.create_oval(x1 + 5, y1 + 10 + y, x2 - 5, y2 - 2 + y, fill=p.gold, outline="", tags="pet")
        self.canvas.create_oval(x1 + 11, y1 + 12 + y, x2 - 9, y2 - 5 + y, fill=p.amber, outline="", tags="pet")
        self.canvas.create_oval(x1 + 18, y1 + 7 + y, x2 - 10, y2 - 7 + y, fill="#102027", outline="", tags="pet")
        self.canvas.create_oval(x1 + 8, y1 + 7 + y, x1 + 20, y1 + 19 + y, fill="#ffffff", outline="", tags="pet")
        self.canvas.create_oval(x1 + 24, y1 + 31 + y, x1 + 31, y1 + 39 + y, fill="#ffe7a8", outline="", tags="pet")

    def draw_face(self, y: float, closed: bool) -> None:
        p = self.palette
        if closed:
            self.canvas.create_arc(86, 123 + y, 135, 150 + y, start=194, extent=145, style=tk.ARC, outline=p.ink, width=4, tags="pet")
            self.canvas.create_arc(166, 123 + y, 215, 150 + y, start=201, extent=145, style=tk.ARC, outline=p.ink, width=4, tags="pet")
        else:
            self.draw_eye(85, 104, 136, 154, y)
            self.draw_eye(164, 104, 215, 154, y)

        self.canvas.create_oval(141, 151 + y, 160, 162 + y, fill=p.nose, outline="#a85d45", width=2, tags="pet")
        self.canvas.create_line(150, 162 + y, 150, 172 + y, fill=p.mouth, width=2, tags="pet")
        self.canvas.create_arc(129, 164 + y, 150, 182 + y, start=300, extent=142, style=tk.ARC, outline=p.mouth, width=2, tags="pet")
        self.canvas.create_arc(150, 164 + y, 171, 182 + y, start=98, extent=142, style=tk.ARC, outline=p.mouth, width=2, tags="pet")
        self.canvas.create_oval(75, 147 + y, 116, 171 + y, fill=p.blush, outline="", stipple="gray50", tags="pet")
        self.canvas.create_oval(184, 147 + y, 225, 171 + y, fill=p.blush, outline="", stipple="gray50", tags="pet")
        for start_x in (87, 97, 107, 194, 204, 214):
            direction = -1 if start_x < 150 else 1
            self.line(start_x, 155 + y, start_x + direction * 18, 166 + y, "#e2ad97", 1)

    def draw_whiskers(self, y: float) -> None:
        p = self.palette
        for base_x, end_x in ((136, 62), (164, 238)):
            self.line(base_x, 157 + y, end_x, 142 + y, p.ink, 2)
            self.line(base_x, 164 + y, end_x, 164 + y, p.ink, 2)
            self.line(base_x, 171 + y, end_x, 186 + y, p.ink, 2)

    def draw_front_fluff(self, y: float, breathe: float) -> None:
        p = self.palette
        for x, height in ((112, 10), (130, 14), (150, 9), (171, 14), (190, 10)):
            self.canvas.create_arc(
                x - 16,
                181 + y + breathe * 0.2,
                x + 16,
                207 + y + height,
                start=200,
                extent=110,
                style=tk.ARC,
                outline="#c8b9a9",
                width=2,
                tags="pet",
            )


class DesktopPet:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("DesktopPet")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg=TRANSPARENT_COLOR)

        try:
            self.root.wm_attributes("-transparentcolor", TRANSPARENT_COLOR)
            self.root.attributes("-alpha", 0.98)
        except tk.TclError:
            pass

        self.canvas = tk.Canvas(
            self.root,
            width=WINDOW_SIZE,
            height=WINDOW_SIZE,
            bg=TRANSPARENT_COLOR,
            highlightthickness=0,
            bd=0,
        )
        self.canvas.pack()

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = screen_w - WINDOW_SIZE - 72
        y = screen_h - WINDOW_SIZE - 92
        self.root.geometry(f"{WINDOW_SIZE}x{WINDOW_SIZE}+{x}+{y}")

        self.frame = 0
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.mood = "idle"
        self.mood_until = 0
        self.blink_until = 0
        self.next_blink = 95
        self.renderer = SilverTabbyRenderer(self.canvas, CatPalette())

        self.menu = tk.Menu(self.root, tearoff=False)
        self.menu.add_command(label="\u6478\u6478\u5b83", command=self.pet)
        self.menu.add_command(label="\u5f00\u5fc3\u4e00\u4e0b", command=self.cheer)
        self.menu.add_separator()
        self.menu.add_command(label="\u5173\u4e8e", command=self.show_about)
        self.menu.add_command(label="\u9000\u51fa", command=self.root.destroy)

        self.canvas.bind("<ButtonPress-1>", self.start_drag)
        self.canvas.bind("<B1-Motion>", self.drag)
        self.canvas.bind("<ButtonRelease-1>", self.end_drag)
        self.canvas.bind("<Double-Button-1>", lambda _event: self.pet())
        self.canvas.bind("<Button-3>", self.open_menu)
        self.root.bind("<Escape>", lambda _event: self.root.destroy())

    def start_drag(self, event: tk.Event) -> None:
        self.drag_start_x = event.x
        self.drag_start_y = event.y

    def drag(self, event: tk.Event) -> None:
        x = self.root.winfo_x() + event.x - self.drag_start_x
        y = self.root.winfo_y() + event.y - self.drag_start_y
        self.root.geometry(f"+{x}+{y}")

    def end_drag(self, _event: tk.Event) -> None:
        if self.frame >= self.mood_until:
            self.mood = "idle"

    def open_menu(self, event: tk.Event) -> None:
        self.menu.tk_popup(event.x_root, event.y_root)

    def pet(self) -> None:
        self.mood = "happy"
        self.mood_until = self.frame + 130
        self.say("\u547c\u565c...")

    def cheer(self) -> None:
        self.mood = "excited"
        self.mood_until = self.frame + 150
        self.say("\u55b5\uff01")

    def show_about(self) -> None:
        messagebox.showinfo(
            "DesktopPet",
            "\u4e00\u53ea\u900f\u660e\u7f6e\u9876\u3001\u53ef\u62d6\u62fd\u7684\u5c0f\u684c\u5ba0\u3002\n"
            "\u5de6\u952e\u62d6\u52a8\uff0c\u53cc\u51fb\u4e92\u52a8\uff0c\u53f3\u952e\u6253\u5f00\u83dc\u5355\uff0cEsc \u9000\u51fa\u3002",
        )

    def say(self, text: str) -> None:
        self.canvas.delete("bubble")
        self.canvas.create_oval(88, 10, 248, 55, fill="#fff8ea", outline="#cab6a0", width=2, tags="bubble")
        self.canvas.create_polygon(144, 50, 162, 50, 151, 68, fill="#fff8ea", outline="#cab6a0", tags="bubble")
        self.canvas.create_text(168, 33, text=text, fill="#202b32", font=("Microsoft YaHei UI", 10, "bold"), tags="bubble")
        self.root.after(1800, lambda: self.canvas.delete("bubble"))

    def animate(self) -> None:
        self.frame += 1
        if self.frame >= self.mood_until and self.mood != "idle":
            self.mood = "idle"

        if self.frame >= self.next_blink:
            self.blink_until = self.frame + 7
            self.next_blink = self.frame + random.randint(90, 180)

        blink = self.frame < self.blink_until
        self.renderer.draw(self.frame, self.mood, blink)
        self.root.after(33, self.animate)

    def draw_pet(self) -> None:
        blink = self.frame < self.blink_until
        self.renderer.draw(self.frame, self.mood, blink)

    def run(self) -> None:
        self.animate()
        self.root.mainloop()


if __name__ == "__main__":
    DesktopPet().run()
