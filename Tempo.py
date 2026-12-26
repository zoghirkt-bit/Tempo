import os
import random
import sys
import tkinter as tk
import winreg
from datetime import datetime


# ============================================================
# CONFIGURATION
# ============================================================

APP_NAME = "Tempo"
START_HOUR = 9
END_HOUR = 17
THURSDAY_END_HOUR = 13
UPDATE_INTERVAL = 50

BG = "#050706"
PANEL = "#0B110E"
PANEL_ALT = "#0E1712"
GREEN = "#24C879"
GREEN_BRIGHT = "#35E493"
TRACK = "#202923"
WHITE = "#F4F8F5"
GREY = "#89958E"
MUTED = "#56635B"
BORDER = "#1A2820"
FONT = "Segoe UI"

DAILY_PHRASES = [
    "God, revoke my shift privileges.",
    "I was not built for this.",
    "Another day, another unpaid emotion.",
    "Send help. Or a resignation letter.",
    "My soul has left the premises.",
    "Who approved this lifestyle?",
    "I miss being unemployed.",
    "Surely this is a clerical error.",
    "One more email and I become folklore.",
    "Please return me to the loading screen.",
    "My ambitions have called in sick.",
    "What a suspicious way to spend a life.",
    "I demand a refund on adulthood.",
    "This could have been a nap.",
    "The economy has me in a headlock.",
    "I see no reason to continue this meeting.",
    "Born to wander, forced to clock in.",
    "My resignation is currently buffering.",
    "I would like to speak to the universe's manager.",
    "The plot is getting unnecessarily employment-based.",
    "Is there a witness protection program for employees?",
    "My enthusiasm is under investigation.",
    "I have become a calendar notification.",
    "Let the record show I was tired.",
    "I did not consent to weekdays.",
    "Somewhere, someone is enjoying their job. Suspicious.",
    "My spirit animal is an out-of-office reply.",
    "This is a very elaborate way to earn money.",
    "Please hold. My will to work is unavailable.",
    "God, I have seen enough."
]


def register_startup():
    registry_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    if getattr(sys, "frozen", False):
        app_path = f'"{sys.executable}"'
    else:
        app_path = f'"{sys.executable}" "{os.path.abspath(__file__)}"'
    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, registry_path, 0, winreg.KEY_SET_VALUE
        ) as key:
            winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, app_path)
    except OSError:
        pass


def get_daily_phrase(date):
    return random.Random(date.toordinal()).choice(DAILY_PHRASES)


def rounded_rect(canvas, x1, y1, x2, y2, radius, fill, outline=None, width=1):
    radius = max(0, min(radius, (x2 - x1) / 2, (y2 - y1) / 2))
    points = [
        x1 + radius, y1, x2 - radius, y1, x2, y1,
        x2, y1 + radius, x2, y2 - radius, x2, y2,
        x2 - radius, y2, x1 + radius, y2, x1, y2,
        x1, y2 - radius, x1, y1 + radius, x1, y1
    ]
    return canvas.create_polygon(
        points, smooth=True, splinesteps=24, fill=fill,
        outline=outline or fill, width=width
    )


# ============================================================
# WINDOW & VISUAL SYSTEM
# ============================================================

# Give Windows a stable application identity so the window is grouped and
# represented as Tempo (rather than inheriting the Python interpreter identity).
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "AZ.Tempo.WorkdayTracker"
        )
    except (AttributeError, OSError):
        pass

root = tk.Tk()
root.title(APP_NAME)
root.geometry("720x480")
root.minsize(500, 440)
root.configure(bg=BG)
root.resizable(True, True)

# Set both the native Windows .ico (title bar/taskbar) and Tk's image icon.
# Resolve assets relative to this script, or PyInstaller's extraction folder.
ASSET_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
ICON_ICO = os.path.join(ASSET_DIR, "Tempo.ico")
ICON_PNG = os.path.join(ASSET_DIR, "Tempo.png")
_tempo_icon_image = None
try:
    root.iconbitmap(ICON_ICO)
except (tk.TclError, OSError):
    pass
try:
    _tempo_icon_image = tk.PhotoImage(file=ICON_PNG)
    root.iconphoto(True, _tempo_icon_image)
except (tk.TclError, OSError):
    pass

main = tk.Frame(root, bg=BG, padx=30, pady=22)
main.pack(fill="both", expand=True)

# Header
header = tk.Frame(main, bg=BG)
header.pack(fill="x")

brand_mark = tk.Canvas(header, width=30, height=30, bg=BG, highlightthickness=0)
brand_mark.pack(side="left", padx=(0, 10))
rounded_rect(brand_mark, 1, 1, 29, 29, 8, PANEL_ALT, BORDER)
brand_mark.create_line(8, 20, 13, 14, 17, 18, 23, 9,
                       fill=GREEN, width=2.2, capstyle="round", joinstyle="round")

brand_text = tk.Frame(header, bg=BG)
brand_text.pack(side="left", anchor="center")
tk.Label(brand_text, text="TEMPO", font=(FONT, 10, "bold"),
         fg=WHITE, bg=BG).pack(anchor="w")
tk.Label(brand_text, text="WORKDAY TRACKER", font=(FONT, 7, "bold"),
         fg=MUTED, bg=BG).pack(anchor="w", pady=(1, 0))

header_right = tk.Frame(header, bg=BG)
header_right.pack(side="right", anchor="center")
live_dot = tk.Canvas(header_right, width=9, height=9, bg=BG, highlightthickness=0)
live_dot.pack(side="left", padx=(0, 6), pady=(2, 0))
live_dot.create_oval(1, 1, 8, 8, fill=GREEN, outline=GREEN)
tk.Label(header_right, text="LIVE", font=(FONT, 8, "bold"),
         fg=GREEN, bg=BG).pack(side="left")

tk.Frame(main, bg=BORDER, height=1).pack(fill="x", pady=(18, 17))

# Main information row
overview = tk.Frame(main, bg=BG)
overview.pack(fill="x")

left_info = tk.Frame(overview, bg=BG)
left_info.pack(side="left", fill="x", expand=True)
tk.Label(left_info, text="DAY COMPLETION", font=(FONT, 8, "bold"),
         fg=GREY, bg=BG).pack(anchor="w")

percent_row = tk.Frame(left_info, bg=BG)
percent_row.pack(anchor="w", pady=(0, 0))
percentage = tk.Label(percent_row, text="00.000", font=(FONT, 43, "bold"),
                      fg=GREEN, bg=BG)
percentage.pack(side="left")
tk.Label(percent_row, text="%", font=(FONT, 17, "bold"),
         fg=GREEN, bg=BG).pack(side="left", anchor="s", padx=(5, 0), pady=(0, 8))

day_context = tk.Label(left_info, text="STANDARD WORKDAY  ·  09:00 — 17:00",
                       font=(FONT, 8), fg=MUTED, bg=BG)
day_context.pack(anchor="w", pady=(0, 1))

right_info = tk.Frame(overview, bg=BG)
right_info.pack(side="right", anchor="e", padx=(10, 0), pady=(9, 0))
clock = tk.Label(right_info, text="00:00:00", font=(FONT, 18, "bold"),
                 fg=WHITE, bg=BG)
clock.pack(anchor="e")
weekday_label = tk.Label(right_info, text="SATURDAY", font=(FONT, 8, "bold"),
                         fg=GREY, bg=BG)
weekday_label.pack(anchor="e", pady=(2, 0))

# Progress card
progress_card = tk.Frame(main, bg=PANEL, highlightbackground=BORDER,
                         highlightthickness=1, padx=17, pady=15)
progress_card.pack(fill="x", pady=(17, 0))

progress_header = tk.Frame(progress_card, bg=PANEL)
progress_header.pack(fill="x")
tk.Label(progress_header, text="YOUR WORKDAY", font=(FONT, 8, "bold"),
         fg=WHITE, bg=PANEL).pack(side="left")
progress_hint = tk.Label(progress_header, text="PROGRESS", font=(FONT, 7, "bold"),
                         fg=MUTED, bg=PANEL)
progress_hint.pack(side="right")

bar_canvas = tk.Canvas(progress_card, height=13, bg=PANEL,
                       highlightthickness=0, bd=0)
bar_canvas.pack(fill="x", pady=(12, 8))

milestone_canvas = tk.Canvas(progress_card, height=19, bg=PANEL,
                             highlightthickness=0, bd=0)
milestone_canvas.pack(fill="x")


def get_day_schedule(weekday):
    if weekday == 3:
        return 13, ["09:00", "10:00", "11:00", "12:00", "13:00"], "SHORT WORKDAY  ·  09:00 — 13:00"
    return 17, ["09:00", "11:00", "13:00", "15:00", "17:00"], "STANDARD WORKDAY  ·  09:00 — 17:00"


def draw_progress(value):
    bar_canvas.delete("all")
    width = max(1, bar_canvas.winfo_width())
    height = 13
    rounded_rect(bar_canvas, 0, 0, width, height, 6, TRACK)
    fill_width = max(0, min(width, width * value / 100))
    if fill_width >= height:
        rounded_rect(bar_canvas, 0, 0, fill_width, height, 6, GREEN)
    elif fill_width > 0:
        bar_canvas.create_oval(0, 0, height, height, fill=GREEN, outline=GREEN)


def draw_milestones(labels):
    milestone_canvas.delete("all")
    width = max(1, milestone_canvas.winfo_width())
    anchors = ["w", "center", "center", "center", "e"]
    for index, label in enumerate(labels):
        x = width * index / 4
        milestone_canvas.create_text(
            x, 9, text=label, anchor=anchors[index],
            font=(FONT, 7, "bold"), fill=GREY
        )


# Status / daily note panel
status_panel = tk.Frame(main, bg=PANEL_ALT, highlightbackground=BORDER,
                        highlightthickness=1, padx=16, pady=12)
status_panel.pack(fill="x", pady=(13, 0))

status_top = tk.Frame(status_panel, bg=PANEL_ALT)
status_top.pack(fill="x")
status_indicator = tk.Canvas(status_top, width=7, height=7, bg=PANEL_ALT,
                             highlightthickness=0)
status_indicator.pack(side="left", padx=(0, 7), pady=(2, 0))
status_indicator.create_oval(0, 0, 7, 7, fill=GREEN, outline=GREEN)
status_caption = tk.Label(status_top, text="CURRENT STATUS", font=(FONT, 7, "bold"),
                          fg=GREY, bg=PANEL_ALT)
status_caption.pack(side="left")

status_message = tk.Label(status_panel, text="", font=(FONT, 16, "bold"),
                          fg=GREEN_BRIGHT, bg=PANEL_ALT)
status_message.pack(anchor="w", pady=(5, 0))

daily_phrase = tk.Label(status_panel, text="", font=(FONT, 9),
                        fg=GREY, bg=PANEL_ALT, anchor="w", justify="left")
daily_phrase.pack(anchor="w", pady=(5, 0), fill="x")

# Footer
footer = tk.Frame(main, bg=BG)
footer.pack(fill="x", side="bottom", pady=(10, 0))
tk.Label(footer, text="Created by A.Z", font=(FONT, 7),
         fg=MUTED, bg=BG).pack(side="right")
tk.Label(footer, text="TIME IS PASSING. THAT'S THE FEATURE.",
         font=(FONT, 7, "bold"), fg=MUTED, bg=BG).pack(side="left")


# ============================================================
# LIVE WORKDAY CALCULATION — ORIGINAL SCHEDULE RULES RETAINED
# ============================================================

def update_progress():
    now = datetime.now()
    weekday = now.weekday()
    hour = now.hour

    clock.config(text=now.strftime("%I:%M:%S %p"))
    weekday_label.config(text=now.strftime("%A").upper())
    daily_phrase.config(text=get_daily_phrase(now.date()))

    # Friday remains a day off.
    if weekday == 4:
        value = 0
        percentage.config(text="00.000")
        day_context.config(text="DAY OFF  ·  NO WORK SCHEDULED")
        status_message.config(text="You're Free Today", font=(FONT, 16, "bold"))
        status_indicator.itemconfig(1, fill=GREEN, outline=GREEN)
        draw_progress(value)
        draw_milestones(["OFF", "", "", "", "OFF"])
        root.after(UPDATE_INTERVAL, update_progress)
        return

    end_hour, milestones, schedule_text = get_day_schedule(weekday)
    day_context.config(text=schedule_text)

    start = now.replace(hour=START_HOUR, minute=0, second=0, microsecond=0)
    end = now.replace(hour=end_hour, minute=0, second=0, microsecond=0)
    total = (end - start).total_seconds()
    elapsed = (now - start).total_seconds()
    value = max(0, min(100, elapsed / total * 100))

    percentage.config(text=f"{value:06.3f}")
    draw_progress(value)
    draw_milestones(milestones)

    if weekday == 5 and 7 <= hour < 12:
        message = "Ah shit, here we go again..."
        large = True
    elif value >= 100:
        message = "You're Free"
        large = True
    elif 0 < value < 100:
        message = "Fuck..."
        large = False
    else:
        message = ""
        large = False

    status_message.config(
        text=message,
        font=(FONT, 16 if large else 10, "bold"),
        fg=GREEN_BRIGHT if (value >= 100 or weekday == 4) else WHITE
    )
    status_indicator.itemconfig(
        1, fill=GREEN if value >= 100 else GREY,
        outline=GREEN if value >= 100 else GREY
    )
    root.after(UPDATE_INTERVAL, update_progress)


def refresh_layout(_event=None):
    now = datetime.now()
    if now.weekday() == 4:
        draw_milestones(["OFF", "", "", "", "OFF"])
    else:
        _, labels, _ = get_day_schedule(now.weekday())
        draw_milestones(labels)
    draw_progress(0)


bar_canvas.bind("<Configure>", refresh_layout)
milestone_canvas.bind("<Configure>", refresh_layout)

register_startup()
root.after(100, update_progress)
root.mainloop()


