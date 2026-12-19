def sparkle(d, cx, cy, r, fill): #sparkle effect on the card face ✨ Sparkle
    s = r * 0.28

    d.polygon([ #هنا بنستخدم polygon() لرسم شكل مكوّن من 8 نقاط متصلة ببعض.
        (cx, cy - r),
        (cx + s, cy - s),
        (cx + r, cy),
        (cx + s, cy + s),
        (cx, cy + r),
        (cx - s, cy + s),
        (cx - r, cy),
        (cx - s, cy - s)
    ], fill=fill)  

# بترسم شكل لمعة ثابتة على الكارت باستخدام 8 نقاط، وبتستخدم polygon() لتوصيل النقاط وتلوين الشكل.
#بتستقبل 5 parameters:
# Parameter	             وظيفته
# d	                     أداة الرسم (Drawing object)
# cx	                 مركز اللمعة على محور X
# cy	                 مركز اللمعة على محور Y
# r	                     حجم أو نصف قطر اللمعة
# fill	                 لون اللمعة


# sparkle(d, 100, 100, 30, "yellow")
# معناها:
# - مركز اللمعة عند (100,100).
# - حجم اللمعة 30.
# - لونها أصفر.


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
# Parameter	وظيفته
# self	بيمثل الـ Object نفسه
# master	الـ Parent
#  أو النافذة اللي الزرار جواها
# text	الكلام اللي هيظهر على الزرار
# command	الوظيفة اللي هتتنفذ لما ندوس
# w	عرض الزرار
# h	ارتفاع الزرار
# color	اللون الأساسي
# hover	اللون لما نقف بالماوس عليه
# fg	لون الكتابة
# size	حجم الخط

# btn = RoundBtn(
#     root,             نافذة الأب
#     "Start Game",     text على الزرار
#     start_game        command الوظيفة اللي هتتنفذ لما ندوس
# )
        super().__init__(
            master,
            width=w,
            height=h,
            bg=master["bg"],
            highlightthickness=0,
            cursor="hand2"
        )

# بنستخدم super() لاستدعاء Constructor الخاص بالـ Canvas.

# شرح الخصائص:
# - master: مكان ظهور الزرار.
# - width=w: العرض.
# - height=h: الارتفاع.
# - bg=master["bg"]: نفس لون خلفية النافذة.
# - highlightthickness=0: إزالة الإطار الخارجي.
# - cursor="hand2": تحويل شكل الماوس ليد لما نقف على الزرار.



# بنخزن القيم علشان نقدر نستخدمها في باقي الدوال.
        self.cmd = command
        self.color = color
        self.hover = hover

        r = h // 2       # // معناها Integer Division

        x1, y1, x2, y2 = 2, 2, w - 2, h - 2
# x1: بداية الشكل من الشمال.
# y1: بداية الشكل من فوق.
# x2: نهاية الشكل من اليمين.
# y2: نهاية الشكل من تحت.

        pts = [  #pts اختصار Points، يعني مجموعة نقاط بنحدد بيها الشكل اللي عايزين نرسمه.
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
# هنا بنرسم الـ Polygon.
# Property	معناها
# pts	الإحداثيات
# smooth=True	تنعيم الحواف
# fill=color	لون الشكل
# outline=""	إزالة الحدود الخارجية

    # وخزنا الشكل في:
    # self.shape
    # ليه؟
    # علشان نقدر نغير لونه بعد كده باستخدام itemconfig() لما نقف بالماوس عليه أو نسيبه.

        self.create_text(
            w // 2,
            h // 2,
            text=text,
            fill=fg,
            font=("Segoe UI", size, "bold")
        )


# w // 2: منتصف العرض.
# h // 2: منتصف الارتفاع.
# text=text: النص.
# fill=fg: لون النص.
# font: نوع الخط وحجمه وسمكه.

        self.bind(
            "<Enter>",
            lambda e: self.itemconfig(self.shape, fill=self.hover)
        )
# bind() معناها ربط Event بوظيفة.
# <Enter> معناها إن الماوس دخل مساحة الزرار.
        self.bind(
            "<Leave>",
            lambda e: self.itemconfig(self.shape, fill=self.color)
        )
# <Leave> معناها إن الماوس خرج من مساحة الزرار.
# وبالتالي بنرجع اللون الأساسي.
        self.bind(
            "<ButtonRelease-1>",
            lambda e: self.cmd()
        )

# ButtonRelease-1: لما المستخدم يسيب زر الماوس الشمال بعد الضغط.
# lambda e: بنستخدم Lambda علشان نربط الحدث بتنفيذ الوظيفة.
# self.cmd(): تنفيذ الأمر اللي المستخدم مرره للزرار.







