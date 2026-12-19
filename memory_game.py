
import os
import random
import sys
import time
import tkinter as tk
from tkinter import messagebox
import pygame
from PIL import Image, ImageDraw, ImageFilter, ImageTk














# ============================================================
# CONFIGURATION
# ============================================================

BG = "#0f1f2a"
PANEL = "#1e2a3b"
MUTED = "#94a3b8"

HERE = os.path.dirname(os.path.abspath(__file__))
ANIMAL_DIR = os.path.join(HERE, "animals")
SOUND_DIR = os.path.join(HERE, "sounds")

# ANIMALS = sorted(
#     f[:-4] for f in os.listdir(ANIMAL_DIR)
#     if f.lower().endswith(".png")
# ) if os.path.isdir(ANIMAL_DIR) else []

#  ANIMALS = []
# if os.path.isdir(ANIMAL_DIR):
#     for f in os.listdir(ANIMAL_DIR):
#           if f.lower().endswith(".png"):  CAT.PNG ->cat.png
#           ANIMALS.append(f[:-4])  ["cat", "dog", "elephant", ...]

# if len(ANIMALS) < 8:
#     sys.exit(
#         "Please put the 'animals' folder with at least 8 PNG pictures "
#         "next to memory_game.py"
#     )

def is_valid_image(path):
    try:
        with Image.open(path) as im:
            im.load()
        return True
    except (OSError, ValueError, SyntaxError):
        return False

ANIMAL_FILES = {}
if os.path.isdir(ANIMAL_DIR):
    for f in sorted(os.listdir(ANIMAL_DIR)):
        name, ext = os.path.splitext(f)
        path = os.path.join(ANIMAL_DIR, f)
        if ext.lower() == ".png" and is_valid_image(path):
            ANIMAL_FILES[name] = path

ANIMALS = list(ANIMAL_FILES)

if len(ANIMALS) < 8:
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror("Memory Match", "The 'animals' folder needs at least 8 valid PNG images.")
    root.destroy()
    sys.exit(1)
















# ============================================================
# SOUND SYSTEM
# ============================================================

pygame.mixer.init()

SOUNDS = {}

for name in ["flip", "match", "wrong", "victory", "lose", "click"]:
    path = os.path.join(SOUND_DIR, name + ".wav") 
    # \memory_game.py\sounds\flip.wav, match.wav, wrong.wav, victory.wav, lose.wav, click.wav

    if os.path.exists(path):
        try:
            SOUNDS[name] = pygame.mixer.Sound(path) 
            # {'flip': <Sound object>, 'match': <Sound object>, ...}
        except pygame.error:
            print("Cannot load sound:", name)


def play_sound(name, enabled=True):
    if enabled and name in SOUNDS:
        try:
            SOUNDS[name].play() 
        except pygame.error:
            pass


def play_background():
    path = os.path.join(SOUND_DIR, "background.mp3")

    if os.path.exists(path):
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(0.25)
            pygame.mixer.music.play(-1)
        except pygame.error:
            print("Cannot play background music")




















# ============================================================
# CARD COLORS
# ============================================================

PALETTES = [  #(R, G, B) tuples for top, bottom, border colors
    ((255, 224, 238), (255, 160, 200), (236, 72, 153)),
    ((209, 238, 255), (130, 196, 255), (59, 130, 246)),
    ((220, 252, 231), (130, 232, 168), (34, 197, 94)),
    ((255, 246, 187), (255, 218, 90), (245, 158, 11)),
    ((238, 228, 255), (190, 160, 255), (139, 92, 246)),
    ((255, 230, 208), (255, 178, 132), (249, 115, 22)),
    ((204, 251, 241), (94, 226, 205), (20, 184, 166)),
    ((255, 218, 218), (255, 150, 150), (239, 68, 68)),
]


# ============================================================
# CARD ART WORK
# ============================================================

def lerp(a, b, t):  # makes a linear interpolation تدريج between two colors a and b based on the parameter t (0 <= t <= 1)
    return tuple(
        int(a[i] + (b[i] - a[i]) * t)
        for i in range(3)
    )

# Storage for loaded sticker images to avoid reloading them from disk multiple times
_stickers = {}


def sticker(name):
    if name not in _stickers:
        path = os.path.join(ANIMAL_DIR, name + ".png") #cat.png, dog.png, elephant.png, etc.
        _stickers[name] = Image.open(path).convert("RGBA") #convert the image to RGBA mode (Red, Green, Blue, Alpha) to ensure it has an alpha channel for transparency

    return _stickers[name]














def sparkle(d, cx, cy, r, fill): #sparkle effect on the card face ✨ Sparkle
    s = r * 0.28

    d.polygon([
        (cx, cy - r),
        (cx + s, cy - s),
        (cx + r, cy),
        (cx + s, cy + s),
        (cx, cy + r),
        (cx - s, cy + s),
        (cx - r, cy),
        (cx - s, cy - s)
    ], fill=fill)


def make_face(name, w, h, pal=0):
    k = 4
    W, H = w * k, h * k

    top, bot, border = PALETTES[pal % len(PALETTES)]

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    r = int(0.12 * W)

    d.rounded_rectangle(
        (0, 0, W - 1, H - 1),
        r,
        fill=border + (255,)
    )

    ins = int(0.045 * W)

    inner = Image.new("RGBA", (W, H))
    idr = ImageDraw.Draw(inner)

    for y in range(H):
        idr.line(
            [(0, y), (W, y)],
            fill=lerp(top, bot, y / H) + (255,)
        )

    dec = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dec)

    rnd = random.Random(sum(map(ord, name)))

    for _ in range(8):
        cx = rnd.uniform(0, W)
        cy = rnd.uniform(0, H)
        rr = rnd.uniform(0.04, 0.11) * W

        dd.ellipse(
            (cx - rr, cy - rr, cx + rr, cy + rr),
            fill=(255, 255, 255, 60)
        )

    glow = int(0.40 * W)

    dd.ellipse(
        (
            W / 2 - glow,
            H / 2 - glow,
            W / 2 + glow,
            H / 2 + glow
        ),
        fill=(255, 255, 255, 80)
    )

    sparkle(dd, 0.17 * W, 0.12 * H, 0.07 * W, (255, 255, 255, 230))
    sparkle(dd, 0.85 * W, 0.88 * H, 0.06 * W, (255, 255, 255, 230))
    sparkle(dd, 0.86 * W, 0.15 * H, 0.04 * W, (255, 255, 255, 190))

    inner = Image.alpha_composite(inner, dec)

    m = Image.new("L", (W, H), 0)

    ImageDraw.Draw(m).rounded_rectangle(
        (ins, ins, W - 1 - ins, H - 1 - ins),
        r - ins // 2,
        fill=255
    )

    img.paste(inner, (0, 0), m)

    d.rounded_rectangle(
        (ins, ins, W - 1 - ins, H - 1 - ins),
        r - ins // 2,
        outline=(255, 255, 255, 230),
        width=max(3, k)
    )

    st = sticker(name)

    s = min(
        0.82 * W / st.width,
        0.76 * H / st.height
    )

    st = st.resize(
        (
            max(2, int(st.width * s)),
            max(2, int(st.height * s))
        ),
        Image.LANCZOS
    )

    x = (W - st.width) // 2
    y = (H - st.height) // 2

    sh = st.split()[3].filter(
        ImageFilter.GaussianBlur(k * 3)
    ).point(lambda v: int(v * 0.35))

    img.paste(
        Image.new("RGBA", st.size, (60, 30, 80, 255)),
        (x + k, y + k * 4),
        sh
    )

    img.alpha_composite(st, (x, y))

    return img.resize((w, h), Image.LANCZOS)


def make_back(w, h):
    k = 4

    W, H = w * k, h * k

    top = (255, 126, 190)
    bot = (124, 77, 255)

    grad = Image.new("RGBA", (W, H))
    gd = ImageDraw.Draw(grad)

    for y in range(H):
        gd.line(
            [(0, y), (W, y)],
            fill=lerp(top, bot, y / H) + (255,)
        )

    pat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pat)

    step = W // 5

    for row, y in enumerate(range(0, H + step, step)):
        for x in range(-step, W + step, step):

            cx = x + (step // 2 if row % 2 else 0)

            pd.ellipse(
                (
                    cx - 9 * k // 2,
                    y - 9 * k // 2,
                    cx + 9 * k // 2,
                    y + 9 * k // 2
                ),
                fill=(255, 255, 255, 70)
            )

    grad = Image.alpha_composite(grad, pat)

    gd = ImageDraw.Draw(grad)

    r = int(0.12 * W)
    ins = int(0.07 * W)

    gd.rounded_rectangle(
        (ins, ins, W - 1 - ins, H - 1 - ins),
        r - ins // 2,
        outline=(255, 236, 250, 255),
        width=max(3, k)
    )

    cx, cy = W / 2, H / 2
    rad = 0.27 * W

    gd.ellipse(
        (cx - rad - 8, cy - rad - 8,
         cx + rad + 8, cy + rad + 8),
        fill=(255, 214, 240, 255)
    )

    gd.ellipse(
        (cx - rad, cy - rad, cx + rad, cy + rad),
        fill=(255, 255, 255, 245)
    )

    paw = (236, 72, 153, 255)

    gd.ellipse(
        (
            cx - 0.13 * W,
            cy,
            cx + 0.13 * W,
            cy + 0.15 * H
        ),
        fill=paw
    )

    for dx, dy, rr in (
        (-0.15, -0.035, 0.045),
        (-0.055, -0.095, 0.048),
        (0.055, -0.095, 0.048),
        (0.15, -0.035, 0.045)
    ):
        gd.ellipse(
            (
                cx + (dx - rr) * W,
                cy + dy * H - rr * W,
                cx + (dx + rr) * W,
                cy + dy * H + rr * W
            ),
            fill=paw
        )

    sparkle(gd, 0.2 * W, 0.17 * H, 0.06 * W, (255, 255, 255, 230))
    sparkle(gd, 0.8 * W, 0.84 * H, 0.06 * W, (255, 255, 255, 230))

    mask = Image.new("L", (W, H), 0)

    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, W - 1, H - 1),
        r,
        fill=255
    )

    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(grad, (0, 0), mask)

    ImageDraw.Draw(out).rounded_rectangle(
        (0, 0, W - 1, H - 1),
        r,
        outline=(255, 255, 255, 240),
        width=int(0.03 * W)
    )

    return out.resize((w, h), Image.LANCZOS)











# ============================================================
# BUTTON
# ============================================================
# Canvas بيسمحلنا نرسم أشكال بنفسنا，
#  زي:
# - Rounded Rectangle.
# - Circle.
# - Polygon.
# - Text.
class RoundBtn(tk.Canvas):

    def __init__(
        self,
        master,
        text,
        command,
        w=340,
        h=66,
        color="#6366f1",
        hover="#818cf8",
        fg="white",
        size=16
    ):

        super().__init__(
            master,
            width=w,
            height=h,
            bg=master["bg"],
            highlightthickness=0,
            cursor="hand2"
        )

        self.cmd = command
        self.color = color
        self.hover = hover

        r = h // 2

        x1, y1, x2, y2 = 2, 2, w - 2, h - 2

        pts = [
            x1 + r, y1, x2 - r, y1,
            x2, y1, x2, y1 + r,
            x2, y2 - r, x2, y2,
            x2 - r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r,
            x1, y1 + r, x1, y1
        ]

        self.shape = self.create_polygon(
            pts,
            smooth=True,
            fill=color,
            outline=""
        )

        self.create_text(
            w // 2,
            h // 2,
            text=text,
            fill=fg,
            font=("Segoe UI", size, "bold")
        )

        self.bind(
            "<Enter>",
            lambda e: self.itemconfig(self.shape, fill=self.hover)
        )

        self.bind(
            "<Leave>",
            lambda e: self.itemconfig(self.shape, fill=self.color)
        )

        self.bind(
            "<ButtonRelease-1>",
            lambda e: self.cmd()
        )

















class ComputerAgent:
    def __init__(self, recall):
        self.recall = recall
        self.memory = {}

    def remember(self, i, card_id):
        if random.random() < self.recall:
            self.memory[i] = card_id

    def choose(self, available, first_id=None):
        known = [i for i in available if i in self.memory]
        ids = [self.memory[i] for i in known]
        for i in known:
            card_id = self.memory[i]
            if card_id == first_id or (first_id is None and ids.count(card_id) > 1):
                return i
        unknown = [i for i in available if i not in self.memory]
        return random.choice(unknown or available)



# ============================================================
# APPLICATION
# ============================================================

class App(tk.Tk):

    def __init__(self):

        super().__init__()

        self.title("Memory Match")
        self.configure(bg=BG)

        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()

        self.geometry(f"{sw - 60}x{sh - 120}+30+30")

        try:
            self.state("zoomed")
        except tk.TclError:
            try:
                self.attributes("-zoomed", True)
            except tk.TclError:
                pass

        self.fullscreen = False

        self.bind("<F11>", self.toggle_fullscreen)
        self.bind("<Escape>", lambda e: self.set_fullscreen(False))

        self.sound_enabled = True
        self.music_enabled = True

        self.music_playing = False

        self.update()  #tk

        self.session = 0
        self.frame = None
        self.keep = []
        self.cache = {}

        self.measure() #function in App class

        # Start background music
        self.start_music()#function in App class

        self.show_menu()#function in App class

    # ========================================================
    # SOUND CONTROLS
    # ========================================================

    def sound(self, name):
        play_sound(name, self.sound_enabled)

    def start_music(self):

        if not self.music_enabled:
            return

        if not self.music_playing:

            path = os.path.join(SOUND_DIR, "background.mp3")

            if os.path.exists(path):
                try:
                    pygame.mixer.music.load(path)
                    pygame.mixer.music.set_volume(0.25)
                    pygame.mixer.music.play(-1)

                    self.music_playing = True

                except pygame.error:
                    pass

    def toggle_sound(self):

        self.sound_enabled = not self.sound_enabled

        self.sound_btn_text()

    def sound_btn_text(self):

        if hasattr(self, "sound_button"):
            self.sound_button.itemconfig(
                self.sound_button.text_item,
                text="Sound ON" if self.sound_enabled else "Sound OFF"
            )

    def toggle_music(self):

        self.music_enabled = not self.music_enabled

        if self.music_enabled:
            self.music_playing = False
            self.start_music()
        else:
            pygame.mixer.music.stop()
            self.music_playing = False

        self.music_btn_text()

    def music_btn_text(self):

        if hasattr(self, "music_button"):
            self.music_button.itemconfig(
                self.music_button.text_item,
                text="Music ON" if self.music_enabled else "Music OFF"
            )

    # ========================================================
    # RESPONSIVE HELPERS
    # ========================================================

    def measure(self):

        self.update_idletasks()

        self.W = max(640, self.winfo_width())
        self.H = max(480, self.winfo_height())

        self.u = max(
            0.55,
            min(self.W / 880, self.H / 790, 1.8)
        )

    def px(self, n):
        return max(1, int(n * self.u))

    def font(self, size, bold=True):

        return (
            "Segoe UI",
            max(8, int(size * self.u)),
            "bold" if bold else "normal"
        )

    def btn(self,parent,text,cmd,w=340,h=66,size=16,**kw):

        def action():
            self.sound("click")
            cmd()

        return RoundBtn(
            parent,
            text,
            action,
            w=self.px(w),
            h=self.px(h),
            size=max(9, int(size * self.u)),
            **kw
        )

    def toggle_fullscreen(self, event=None):

        self.set_fullscreen(not self.fullscreen)

    def set_fullscreen(self, on):

        self.fullscreen = on
        self.attributes("-fullscreen", on)
        self.update()

    # ========================================================
    # SCREEN MANAGEMENT
    # ========================================================

    def clear(self):

        self.session += 1

        if self.frame is not None:
            self.frame.destroy()

        self.measure()

        self.frame = tk.Frame(self, bg=BG)
        self.frame.pack(fill="both", expand=True)

        self.keep = []

    def later(self, ms, fn):

        sid = self.session

        self.after(
            ms,
            lambda: fn() if sid == self.session else None
        )




































    # ========================================================
    # ANIMAL FAN
    # ========================================================

    def fan(self, parent):

        cw = self.px(520)
        ch = self.px(250)

        cv = tk.Canvas(
            parent,
            width=cw,
            height=ch,
            bg=BG,
            highlightthickness=0
        )

        cv.pack(pady=(self.px(40), 0))

        picks = random.sample(ANIMALS, 3)

        positions = [
            (picks[0], 14, 150, 140),
            (picks[1], -14, 370, 140),
            (picks[2], 0, 260, 120)
        ]

        for (name, ang, x, y), pal in zip(positions, (0, 1, 3)):

            im = make_face(
                name,
                self.px(130),
                self.px(165),
                pal
            )

            im = im.rotate(
                ang,
                expand=True,
                resample=Image.BICUBIC
            )

            ph = ImageTk.PhotoImage(im)

            self.keep.append(ph)

            cv.create_image(
                self.px(x),
                self.px(y),
                image=ph
            )

    # ========================================================
    # MAIN MENU
    # ========================================================

    def show_menu(self):

        self.clear()

        f = self.frame

        self.fan(f)

        tk.Label(
            f,
            text="MEMORY MATCH",
            bg=BG,
            fg="white",
            font=self.font(44)
        ).pack(pady=(self.px(10), 0))

        tk.Label(
            f,
            text="Train your memory  •  Find all the pairs",
            bg=BG,
            fg=MUTED,
            font=self.font(14, False)
        ).pack(pady=(0, self.px(32)))

        self.btn(
            f,
            "Single Player",
            lambda: self.show_levels("single")
        ).pack(pady=self.px(9))

        self.btn(
            f,
            "Player vs Computer",
            lambda: self.show_levels("vs"),
            color="#ec4899",
            hover="#f472b6"
        ).pack(pady=self.px(9))

        self.btn(
            f,
            "Quit",
            self.destroy,
            w=200,
            h=50,
            size=13,
            color="#334155",
            hover="#475569"
        ).pack(pady=(self.px(22), 0))

    # ========================================================
    # LEVEL MENU
    # ========================================================

    def show_levels(self, mode):

        self.clear()

        f = self.frame

        self.fan(f)

        tk.Label(
            f,
            text="Choose Level",
            bg=BG,
            fg="white",
            font=self.font(38)
        ).pack(pady=(self.px(10), 0))

        tk.Label(
            f,
            text="Single Player" if mode == "single" else "Player vs Computer",
            bg=BG,
            fg=MUTED,
            font=self.font(14, False)
        ).pack(pady=(0, self.px(32)))

        self.btn(
            f,
            "Easy   •   8 Cards",
            lambda: self.start_game(mode, "easy"),
            color="#22c55e",
            hover="#4ade80"
        ).pack(pady=self.px(9))

        self.btn(
            f,
            "Hard   •   16 Cards",
            lambda: self.start_game(mode, "hard"),
            color="#ef4444",
            hover="#f87171"
        ).pack(pady=self.px(9))

        self.btn(
            f,
            "Back",
            self.show_menu,
            w=200,
            h=50,
            size=13,
            color="#334155",
            hover="#475569"
        ).pack(pady=(self.px(22), 0))

    # ========================================================
    # GAME SETUP
    # ========================================================

    def start_game(self, mode, level):

        self.clear()

        f = self.frame

        self.mode = mode
        self.level = level

        self.pairs = 4 if level == "easy" else 8

        cols = 4
        rows = 2 if level == "easy" else 4

        gap = self.px(18 if level == "easy" else 12)

        # HUD

        hud = tk.Frame(f, bg=PANEL)

        hud.pack(
            side="top",
            fill="x",
            padx=self.px(24),
            pady=(self.px(14), 0)
        )

        self.hl = tk.Label(
            hud,
            bg=PANEL,
            fg="white",
            font=self.font(15)
        )

        self.hc = tk.Label(
            hud,
            bg=PANEL,
            fg="#facc15",
            font=self.font(15)
        )

        self.hr = tk.Label(
            hud,
            bg=PANEL,
            fg="white",
            font=self.font(15)
        )

        for lb in (self.hl, self.hc, self.hr):
            lb.pack(
                side="left",
                expand=True,
                fill="x",
                pady=self.px(10)
            )

        self.hl.config(text="Moves   0")

        # Bottom buttons

        bar = tk.Frame(f, bg=BG)

        bar.pack(
            side="bottom",
            pady=self.px(12)
        )

        self.btn(
    bar,
    "Exit",
    self.on_close,
    w=120,
    h=46,
    size=12,
    color="#dc2626",
    hover="#ef4444").pack(side="left", padx=self.px(5))

        self.btn(
            bar,
            "Restart",
            lambda: self.start_game(mode, level),
            w=120,
            h=46,
            size=12,
            color="#6366f1",
            hover="#818cf8"
        ).pack(side="left", padx=self.px(5))

        # Sound button

        self.sound_button = RoundBtn(
            bar,
            "Sound ON" if self.sound_enabled else "Sound OFF",
            self.toggle_sound,
            w=self.px(120),
            h=self.px(46),
            size=max(9, int(11 * self.u)),
            color="#0891b2",
            hover="#06b6d4"
        )

        self.sound_button.pack(side="left", padx=self.px(5))

        self.sound_button.text_item = 2

        # Music button

        self.music_button = RoundBtn(
            bar,
            "Music ON" if self.music_enabled else "Music OFF",
            self.toggle_music,
            w=self.px(120),
            h=self.px(46),
            size=max(9, int(11 * self.u)),
            color="#9333ea",
            hover="#a855f7"
        )

        self.music_button.pack(side="left", padx=self.px(5))

        self.music_button.text_item = 2

        # Calculate card size

        self.update_idletasks()

        used = (
            hud.winfo_reqheight()
            + self.px(14)
            + bar.winfo_reqheight()
            + 2 * self.px(12)
            + self.px(14)
            + self.px(30)
            + self.px(10)
        )

        avail_w = self.W - self.px(40)
        avail_h = self.H - used

        ch = (avail_h - (rows - 1) * gap) // rows

        cw = ch * 150 // 190

        max_cw = (avail_w - (cols - 1) * gap) // cols

        if cw > max_cw:
            cw = max_cw
            ch = max_cw * 190 // 150

        cap = self.px(300 if level == "easy" else 230)

        if ch > cap:
            ch = cap
            cw = cap * 150 // 190

        self.CW = max(60, cw)
        self.CH = max(76, ch)

        # Create cards

        names = random.sample(ANIMALS, self.pairs)

        self.faces = {
            n: make_face(n, self.CW, self.CH, i)
            for i, n in enumerate(names)
        }

        self.back = make_back(self.CW, self.CH)

        self.cache = {}

        deck = names * 2

        random.shuffle(deck)

        # Board

        bw = self.W - self.px(40)

        bh = (
            rows * self.CH
            + (rows - 1) * gap
            + self.px(30)
        )

        self.board = tk.Canvas(
            f,
            width=bw,
            height=bh,
            bg=BG,
            highlightthickness=0
        )

        self.board.pack(
            side="top",
            pady=(self.px(14), 0)
        )

        total_w = cols * self.CW + (cols - 1) * gap

        x0 = (bw - total_w) // 2 + self.CW // 2
        y0 = self.px(15) + self.CH // 2

        self.cards = []

        for i, name in enumerate(deck):

            cx = x0 + (i % cols) * (self.CW + gap)
            cy = y0 + (i // cols) * (self.CH + gap)

            item = self.board.create_image(
                cx,
                cy,
                image=self.photo(None, 1.0)
            )

            self.board.tag_bind(
                item,
                "<Button-1>",
                lambda e, i=i: self.click(i)
            )

            self.board.tag_bind(
                item,
                "<Enter>",
                lambda e: self.board.config(cursor="hand2")
            )

            self.board.tag_bind(
                item,
                "<Leave>",
                lambda e: self.board.config(cursor="")
            )

            self.cards.append({
                "id": name,
                "item": item,
                "x": cx,
                "y": cy,
                "state": "down"
            })

        # Game state

        self.open = []
        self.flipping = 0

        self.resolving = False
        self.finished = False

        self.moves = 0
        self.matched_pairs = 0

        self.t0 = None
        self.elapsed = 0

        self.turn = "human"

        self.scores = {
            "human": 0,
            "cpu": 0
        }

        # self.memory = {}

        # self.recall = 0.55 if level == "easy" else 0.88
        self.agent = ComputerAgent(0.55 if level == "easy" else 0.88)

        self.update_hud()

        if mode == "single":
            self.tick()

    # ========================================================
    # IMAGE CACHE
    # ========================================================

    def photo(self, name, f):

        w = max(2, int(self.CW * f))

        key = (name, w)

        if key not in self.cache:

            base = self.back if name is None else self.faces[name]

            im = (
                base
                if w == self.CW
                else base.resize(
                    (w, self.CH),
                    Image.LANCZOS
                )
            )

            self.cache[key] = ImageTk.PhotoImage(im)

        return self.cache[key]
    


































    # ========================================================
    # CARD FLIP ANIMATION
    # ========================================================

    def flip(self, i, face_up, done=None):

        c = self.cards[i]

        seq = [
            (0.8, not face_up),
            (0.55, not face_up),
            (0.3, not face_up),
            (0.1, not face_up),
            (0.1, face_up),
            (0.3, face_up),
            (0.55, face_up),
            (0.8, face_up),
            (1.0, face_up)
        ]

        def step(k=0):

            if k >= len(seq):

                if done:
                    done()

                return

            f, up = seq[k]

            self.board.itemconfig(
                c["item"],
                image=self.photo(c["id"] if up else None, f)
            )

            self.later(16, lambda: step(k + 1))

        step()

    # ========================================================
    # HUD
    # ========================================================

    def update_hud(self):

        if self.mode == "single":

            self.hl.config(text=f"Moves   {self.moves}")

            self.hc.config(
                text=f"Time   {self.elapsed // 60:02d}:{self.elapsed % 60:02d}"
            )

            self.hr.config(
                text=f"Pairs   {self.matched_pairs}/{self.pairs}"
            )

        else:

            self.hl.config(
                text=f"You   {self.scores['human']}"
            )

            self.hr.config(
                text=f"Computer   {self.scores['cpu']}"
            )

            if self.turn == "human":

                self.hc.config(
                    text="Your turn",
                    fg="#4ade80"
                )

            else:

                self.hc.config(
                    text="Computer's turn...",
                    fg="#fbbf24"
                )

    def tick(self):  #الوقت اللي عدى من بداية اللعبة.

        if self.finished:
            return

        if self.t0 is not None:

            self.elapsed = int(time.time() - self.t0)#بعد ما حسبنا الوقت الجديد، بنحدث الشاشة عشان اللاعب يشوف الوقت الحالي.

            self.update_hud()

        self.later(300, self.tick)  #Repeat every 300 milliseconds 
        #Scheduled Recursion



    # ========================================================
    # GAMEPLAY
    # ========================================================

    def click(self, i):

        c = self.cards[i]

        if (
            self.finished
            or self.resolving
            or len(self.open) >= 2
            or c["state"] != "down"
        ):
            return

        if self.mode == "vs" and self.turn != "human":
            return

        self.pick(i)

    def pick(self, i):

        c = self.cards[i]

        c["state"] = "up"

        self.open.append(i)

        # Sound when flipping card
        self.sound("flip")

        if self.mode == "single" and self.t0 is None:
            self.t0 = time.time()

        # if random.random() < self.recall:
        #     self.memory[i] = c["id"]
        self.agent.remember(i, c["id"])

        self.flipping += 1

        def fin():

            self.flipping -= 1

            self.try_eval()

        self.flip(i, True, fin)

    def try_eval(self):

        if (
            len(self.open) == 2
            and self.flipping == 0
            and not self.resolving
        ):

            self.resolving = True

            self.evaluate()



    # ========================================================
    # MATCH EVALUATION
    # ========================================================

    def evaluate(self):

        a, b = self.open

        self.moves += 1

        if self.cards[a]["id"] == self.cards[b]["id"]:

            # Matching sound
            self.sound("match")

            def ok():

                for i in (a, b):
                    self.mark(i)

                self.matched_pairs += 1

                if self.mode == "vs":
                    self.scores[self.turn] += 1

                self.open = []

                self.resolving = False

                self.update_hud()

                if self.matched_pairs == self.pairs:

                    self.finish()

                else:

                    self.next_turn()

            self.later(350, ok)

        else:

            # Wrong sound
            self.sound("wrong")

            def bad():

                self.flip(a, False)
                self.flip(b, False)

                self.later(300, done)

            def done():

                for i in (a, b):
                    self.cards[i]["state"] = "down"

                self.open = []

                self.resolving = False

                if self.mode == "vs":

                    self.turn = (
                        "cpu"
                        if self.turn == "human"
                        else "human"
                    )

                self.update_hud()

                self.next_turn()

            self.later(750, bad)

    def mark(self, i):

        c = self.cards[i]

        c["state"] = "matched"

        hw = self.CW // 2 + 3
        hh = self.CH // 2 + 3

        # self.board.create_rectangle(
        #     c["x"] - hw,
        #     c["y"] - hh,
        #     c["x"] + hw,
        #     c["y"] + hh,
        #     outline="#22c55e",
        #     width=3
        # )

    def next_turn(self):

        self.update_hud()

        if (
            self.mode == "vs"
            and self.turn == "cpu"
            and not self.finished
        ):

            self.later(650, self.cpu_first)



































    # ========================================================
    # COMPUTER PLAYER
    # ========================================================

    def available(self):

        return [
            i for i, c in enumerate(self.cards)
            if c["state"] == "down"
        ]
    
    #returns a list of indices of cards that are still face down and available for the CPU to pick.
    #  available_cards = []
    # for i in range(len(self.cards)):
    #     card = self.cards[i]
    #     if card["state"] == "down":
    #         available_cards.append(i)
    # return available_cards #بترجع أرقام الكروت المقفولة فقط.

#     def cpu_first(self):

#         if self.finished:
#             return



# # self.memory = {
# #     0: "cat",
# #     2: "dog",
# #     4: "cat",
# #     5: "bird"
# # }


# # known = {
# #     "cat": [0, 4],
# #     "dog": [2],
# #     "bird": [5]
# # }
#         known = {}

#         for i, nm in self.memory.items():

#             if self.cards[i]["state"] == "down":

#                 known.setdefault(nm, []).append(i)           #setdefault() : معناها: لو النوع مش موجود في Dictionary، اعمله بقائمة فاضية.

#         pair = [
#             v for v in known.values()
#             if len(v) >= 2
#         ]

# # pair = []
# # for v in known.values():
# #     if len(v) >= 2:
# #         pair.append(v)

#         if pair:

#             i = pair[0][0]
#             self.cpu_target = pair[0][1]

#         else:

#             av = self.available()

#             unknown = [
#                 k for k in av
#                 if k not in self.memory
#             ] or av

#             i = random.choice(unknown)
#             self.cpu_target = None

#         self.pick(i)

#         self.later(900, self.cpu_second)

#     def cpu_second(self):

#         if self.finished or not self.open:
#             return

#         first = self.open[0]

#         if self.cpu_target is not None:

#             j = self.cpu_target

#         else:

#             nm = self.cards[first]["id"]

#             match = [
#                 k for k, v in self.memory.items()
#                 if (
#                     v == nm
#                     and k != first
#                     and self.cards[k]["state"] == "down"
#                 )
#             ]

#             if match:

#                 j = match[0]

#             else:

#                 av = [
#                     k for k in self.available()
#                     if k != first
#                 ]

#                 j = random.choice(
#                     [k for k in av if k not in self.memory] or av
#                 )

#         self.pick(j)
    def cpu_first(self):
        if not self.finished:
            self.pick(self.agent.choose(self.available()))
            self.later(900, self.cpu_second)
    def cpu_second(self):
        if not self.finished and self.open:
            first_id = self.cards[self.open[0]]["id"]
            self.pick(self.agent.choose(self.available(), first_id))
    # ========================================================
    # FINISH GAME
    # ========================================================

    def finish(self):

        self.finished = True

        box = tk.Frame(
            self.frame,
            bg=PANEL,
            highlightbackground="#6366f1",
            highlightthickness=3
        )

        box.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        if self.mode == "single":

            stars = (
                3 if self.moves <= self.pairs * 1.5
                else 2 if self.moves <= self.pairs * 2.2
                else 1
            )

            title = "You Win!"

            sub = (
                "\u2605" * stars
                + "\u2606" * (3 - stars)
            )

            info = (
                f"Moves: {self.moves}     "
                f"Time: {self.elapsed // 60:02d}:{self.elapsed % 60:02d}"
            )

            self.sound("victory")

        else:

            h = self.scores["human"]
            c = self.scores["cpu"]

            if h > c:

                title = "You Win!"
                sub = "\u2605"
                self.sound("victory")

            elif c > h:

                title = "Computer Wins"
                sub = ""
                self.sound("lose")

            else:

                title = "It's a Draw"
                sub = ""
                self.sound("victory")

            info = f"You {h}   -   {c} Computer"

        tk.Label(
            box,
            text=title,
            bg=PANEL,
            fg="white",
            font=self.font(34)
        ).pack(
            padx=self.px(60),
            pady=(self.px(28), 0)
        )

        tk.Label(
            box,
            text=sub,
            bg=PANEL,
            fg="#facc15",
            font=self.font(30, False)
        ).pack()

        tk.Label(
            box,
            text=info,
            bg=PANEL,
            fg=MUTED,
            font=self.font(15, False)
        ).pack(
            pady=(4, self.px(18))
        )

        self.btn(
            box,
            "Play Again",
            lambda: self.start_game(self.mode, self.level),
            w=260,
            h=54,
            size=14,
            color="#22c55e",
            hover="#4ade80"
        ).pack(pady=5)

        self.btn(
            box,
            "Menu",
            self.show_menu,
            w=260,
            h=54,
            size=14,
            color="#334155",
            hover="#475569"
        ).pack(
            pady=(5, self.px(28))
        )








    # ========================================================
    # CLOSE APPLICATION
    # ========================================================

    def on_close(self):

        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except pygame.error:
            pass

        self.destroy()


# ============================================================
# RUN GAME
# ============================================================

if __name__ == "__main__":

    app = App()
    	#protocol ربط حدث بوظيفة
        	# .xحدث الضغط على  WM_DELETE_WINDOW
            #  لإغلاق النافذة 
    app.protocol("WM_DELETE_WINDOW", app.on_close)

    app.mainloop()
