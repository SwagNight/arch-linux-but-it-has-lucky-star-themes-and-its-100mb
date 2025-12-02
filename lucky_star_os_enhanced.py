import tkinter as tk
from tkinter import messagebox
import os
import random
import time
import datetime
import webbrowser
import urllib.request
import urllib.error
from PIL import Image, ImageTk

# ============================================
# LUCKY STAR OS - ANIME THEMED
# ============================================

# --- THEME DEFINITIONS (Based on Lucky Star Characters) ---
THEMES = {
    "Konata's Gamer": {
        "name": "Konata's Gamer Theme",
        "taskbar_bg": "#1A237E",
        "start_btn": "#E74C3C",
        "accent": "#FFD700",
        "secondary": "#2C3E50",
        "text": "white",
        "description": "Dark blue gamer aesthetic"
    },
    "Kagami's Shrine": {
        "name": "Kagami's Shrine Theme",
        "taskbar_bg": "#8B0000",
        "start_btn": "#DC143C",
        "accent": "#FFD700",
        "secondary": "#1A1A1A",
        "text": "#FFF8DC",
        "description": "Red and crimson shrine colors"
    },
    "Miyuki's Study": {
        "name": "Miyuki's Study Theme",
        "taskbar_bg": "#4A5568",
        "start_btn": "#7B68EE",
        "accent": "#FFB347",
        "secondary": "#2D3748",
        "text": "#F0F8FF",
        "description": "Calm purple and silver tones"
    },
    "Tsukasa's Pink": {
        "name": "Tsukasa's Pink Theme",
        "taskbar_bg": "#FF1493",
        "start_btn": "#FF69B4",
        "accent": "#FFB6C1",
        "secondary": "#FFC0CB",
        "text": "white",
        "description": "Cute pink theme"
    },
    "Haruhi's Purple": {
        "name": "Haruhi's Purple Theme",
        "taskbar_bg": "#4B0082",
        "start_btn": "#9932CC",
        "accent": "#DA70D6",
        "secondary": "#2F1B3C",
        "text": "#E6E6FA",
        "description": "Mysterious purple theme"
    },
    "Yuki's Winter": {
        "name": "Yuki's Winter Theme",
        "taskbar_bg": "#00CED1",
        "start_btn": "#20B2AA",
        "accent": "#00FFFF",
        "secondary": "#E0FFFF",
        "text": "#000080",
        "description": "Cool cyan and turquoise"
    }
}

current_theme = "Konata's Gamer"
CURRENT = THEMES[current_theme]

WALLPAPERS = {
    "Konata's Game Room": {"path": "konata_wallpaper.png", "color": "#2C3E50"},
    "Kagami's Shrine": {"path": "kagami_wallpaper.png", "color": "#A93226"},
    "Miyuki's Library": {"path": "miyuki_wallpaper.png", "color": "#5D6D7E"},
    "Classroom": {"path": "classroom_wallpaper.png", "color": "#76D7C4"},
    "Haruhi's Room": {"path": "haruhi_wallpaper.png", "color": "#663399"},
    "Yuki's Ice": {"path": "yuki_wallpaper.png", "color": "#00CED1"}
}

# --- SHORTCUT MANAGEMENT ---
shortcuts = {}  # {name: (emoji, command)}
SHORTCUTS_FILE = "desktop_shortcuts.txt"

def load_shortcuts():
    """Load shortcuts from file."""
    global shortcuts
    try:
        if os.path.exists(SHORTCUTS_FILE):
            with open(SHORTCUTS_FILE, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and '|' in line:
                        name, emoji, cmd = line.split('|', 2)
                        shortcuts[name] = (emoji, cmd)
    except Exception as e:
        print(f"Error loading shortcuts: {e}")

def save_shortcuts():
    """Save shortcuts to file."""
    try:
        with open(SHORTCUTS_FILE, 'w') as f:
            for name, (emoji, cmd) in shortcuts.items():
                f.write(f"{name}|{emoji}|{cmd}\n")
    except Exception as e:
        print(f"Error saving shortcuts: {e}")

# Load shortcuts on startup
load_shortcuts()

# --- ANIMATION MANAGER (Optimized) ---
class AnimationManager:
    def __init__(self):
        self.animations = {}
        self.active = True
    
    def add_animation(self, widget, animation_id, duration, callback):
        """Add animation with automatic cleanup"""
        if animation_id in self.animations:
            return  # Prevent duplicate animations
        
        self.animations[animation_id] = {
            "widget": widget,
            "start_time": time.time(),
            "duration": duration,
            "callback": callback
        }
    
    def update(self):
        """Update all active animations - called once per frame"""
        current_time = time.time()
        completed = []
        
        for anim_id, anim_data in list(self.animations.items()):
            elapsed = current_time - anim_data["start_time"]
            progress = min(elapsed / anim_data["duration"], 1.0)
            
            try:
                anim_data["callback"](progress)
            except:
                pass
            
            if progress >= 1.0:
                completed.append(anim_id)
        
        # Clean up completed animations
        for anim_id in completed:
            del self.animations[anim_id]
    
    def cleanup(self):
        self.active = False
        self.animations.clear()

# --- UTILITIES ---
def open_konata_app():
    app_name = random.choice(["Gamer's Guide", "Haruhi MMO Launcher", "Chocolate Cornets 3D"])
    messagebox.showinfo(app_name, f"Launching: {app_name}...\n(Simulated)")


def open_web_browser(start_url: str = "https://www.google.com"):
    """Open the system default web browser to a given URL."""
    try:
        webbrowser.open(start_url)
    except Exception as e:
        messagebox.showerror("Browser Error", f"Could not open web browser:\n{e}")


def create_shortcut_dialog():
    """Create a dialog to add a new desktop shortcut."""
    dialog = tk.Toplevel(root)
    dialog.title("Create Shortcut")
    dialog.geometry("350x250")
    dialog.resizable(False, False)
    
    tk.Label(dialog, text="Shortcut Name:", font=("Tahoma", 10)).pack(pady=5, padx=10, anchor="w")
    name_var = tk.StringVar()
    tk.Entry(dialog, textvariable=name_var, font=("Tahoma", 10)).pack(fill="x", padx=10, pady=5)
    
    tk.Label(dialog, text="Emoji:", font=("Tahoma", 10)).pack(pady=5, padx=10, anchor="w")
    emoji_var = tk.StringVar(value="⭐")
    tk.Entry(dialog, textvariable=emoji_var, font=("Tahoma", 10)).pack(fill="x", padx=10, pady=5)
    
    tk.Label(dialog, text="Command/URL (e.g., https://google.com):", font=("Tahoma", 10)).pack(pady=5, padx=10, anchor="w")
    cmd_var = tk.StringVar()
    tk.Entry(dialog, textvariable=cmd_var, font=("Tahoma", 10)).pack(fill="x", padx=10, pady=5)
    
    def save_shortcut():
        name = name_var.get().strip()
        emoji = emoji_var.get().strip()
        cmd = cmd_var.get().strip()
        
        if not name or not emoji or not cmd:
            messagebox.showwarning("Input Required", "All fields are required!")
            return
        
        shortcuts[name] = (emoji, cmd)
        save_shortcuts()
        create_shortcut_icon(icon_frame, name, emoji, cmd)
        dialog.destroy()
        messagebox.showinfo("Success", f"Shortcut '{name}' created!")
    
    tk.Button(dialog, text="Create", command=save_shortcut, bg=CURRENT["accent"], fg=CURRENT["text"], font=("Tahoma", 10)).pack(pady=10)


def execute_shortcut_command(cmd):
    """Execute a shortcut command (URL or app launcher)."""
    if cmd.startswith("http://") or cmd.startswith("https://"):
        open_web_browser(cmd)
    else:
        messagebox.showinfo("Shortcut", f"Running: {cmd}")


def create_shortcut_icon(parent, name, emoji, cmd):
    """Create a shortcut icon on the desktop."""
    icon_container = tk.Frame(parent, bg="", padx=5, pady=5, highlightthickness=0)
    icon_container.config(bg=root.cget("bg"))
    
    tk.Label(icon_container, text=emoji, font=("Segoe UI", 30), bg=root.cget("bg")).pack()
    tk.Label(icon_container, text=name, font=("Tahoma", 8, "bold"), fg=CURRENT["text"], bg=root.cget("bg")).pack(ipady=2)
    
    def on_enter(e):
        icon_container.config(bg="#444444")
    
    def on_leave(e):
        icon_container.config(bg=root.cget("bg"))
    
    def on_click(e):
        animate_button_press(icon_container, root.cget("bg"), CURRENT["accent"], 0.15)
        root.after(100, lambda: execute_shortcut_command(cmd))
    
    def on_right_click(e):
        # Right-click to delete shortcut
        menu = tk.Menu(root, tearoff=0)
        menu.add_command(label="Delete", command=lambda: delete_shortcut(name, icon_container))
        menu.post(e.x_root, e.y_root)
    
    icon_container.bind("<Enter>", on_enter)
    icon_container.bind("<Leave>", on_leave)
    icon_container.bind("<Button-1>", on_click)
    icon_container.bind("<Button-3>", on_right_click)
    
    icon_container.pack(pady=5)


def delete_shortcut(name, widget):
    """Delete a shortcut."""
    if messagebox.askyesno("Delete", f"Delete shortcut '{name}'?"):
        if name in shortcuts:
            del shortcuts[name]
            save_shortcuts()
            widget.destroy()
            messagebox.showinfo("Deleted", f"Shortcut '{name}' deleted!")


def open_settings():
    settings_win = tk.Toplevel(root, bg=CURRENT["secondary"], bd=5, relief="raised")
    settings_win.title("Lucky Star OS - Settings")
    settings_win.geometry("350x450")
    settings_win.resizable(False, False)
    
    # Theme selector
    tk.Label(settings_win, text="🎨 Choose Theme:", font=("Tahoma", 12, "bold"), 
             bg=CURRENT["secondary"], fg=CURRENT["text"]).pack(pady=10, padx=20)
    
    for theme_key, theme_data in THEMES.items():
        btn = tk.Button(settings_win, text=f"● {theme_data['name']}", 
                       command=lambda t=theme_key: apply_theme(t),
                       relief="raised", bg=theme_data["taskbar_bg"], 
                       activebackground=theme_data["accent"],
                       fg=theme_data["text"], font=("Tahoma", 9), pady=8)
        btn.pack(fill="x", padx=20, pady=3)
    
    tk.Label(settings_win, text="", bg=CURRENT["secondary"]).pack(pady=10)
    tk.Label(settings_win, text="🖼️ Choose Wallpaper:", font=("Tahoma", 12, "bold"),
             bg=CURRENT["secondary"], fg=CURRENT["text"]).pack(pady=10, padx=20)
    
    for name in WALLPAPERS:
        btn = tk.Button(settings_win, text=name, 
                       command=lambda n=name: set_wallpaper(n),
                       relief="raised", bg=CURRENT["accent"],
                       fg=CURRENT["text"], font=("Tahoma", 9), pady=5)
        btn.pack(fill="x", padx=20, pady=3)

    # Separator
    tk.Label(settings_win, text="", bg=CURRENT["secondary"]).pack(pady=6)

    # Web browser launcher
    tk.Label(settings_win, text="🌐 Web Browser:", font=("Tahoma", 12, "bold"),
             bg=CURRENT["secondary"], fg=CURRENT["text"]).pack(pady=(6, 4), padx=20)
    tk.Button(settings_win, text="Open Browser (Default)", command=lambda: open_web_browser(),
              bg=CURRENT["taskbar_bg"], fg=CURRENT["text"]).pack(fill="x", padx=20, pady=3)

    # Download wallpaper from URL
    def wallpaper_from_url_ui():
        dl_win = tk.Toplevel(settings_win)
        dl_win.title("Download Wallpaper from URL")
        dl_win.geometry("400x150")
        dl_win.resizable(False, False)
        tk.Label(dl_win, text="Image URL:", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
        url_var = tk.StringVar()
        url_entry = tk.Entry(dl_win, textvariable=url_var)
        url_entry.pack(fill="x", padx=10, pady=5)

        tk.Label(dl_win, text="Name (optional):", anchor="w").pack(fill="x", padx=10, pady=(6, 0))
        name_var = tk.StringVar()
        name_entry = tk.Entry(dl_win, textvariable=name_var)
        name_entry.pack(fill="x", padx=10, pady=5)

        def do_download():
            url = url_var.get().strip()
            name = name_var.get().strip()
            if not url:
                messagebox.showwarning("Input Required", "Please enter an image URL.")
                return
            dl_win.destroy()
            download_and_set_wallpaper(url, name)

        tk.Button(dl_win, text="Download and Set", command=do_download, bg=CURRENT["accent"], fg=CURRENT["text"]).pack(pady=8)

    tk.Button(settings_win, text="Download Wallpaper from URL", command=wallpaper_from_url_ui,
              bg=CURRENT["accent"], fg=CURRENT["text"]).pack(fill="x", padx=20, pady=6)

def apply_theme(theme_key):
    """Apply theme to entire OS"""
    global current_theme, CURRENT
    current_theme = theme_key
    CURRENT = THEMES[theme_key]
    
    # Update taskbar
    taskbar.config(bg=CURRENT["taskbar_bg"])
    start_button.config(bg=CURRENT["start_btn"], activebackground=CURRENT["start_btn"])
    window_tabs.config(bg=CURRENT["taskbar_bg"])
    tabs_label.config(bg=CURRENT["taskbar_bg"], fg=CURRENT["text"])
    
    tray.config(bg=CURRENT["secondary"])
    time_label.config(bg=CURRENT["secondary"], fg=CURRENT["text"])
    
    # Update wallpaper fallback color
    wallpaper_label.config(bg=CURRENT["secondary"])
    
    messagebox.showinfo("Theme Applied", f"✓ {CURRENT['name']} activated!")

# --- WALLPAPER SYSTEM (Cached) ---
wallpaper_cache = {}
current_wallpaper_key = "Konata's Game Room"

def set_wallpaper(key):
    global current_wallpaper_key, wallpaper_img
    
    if key == current_wallpaper_key and hasattr(wallpaper_label, 'image'):
        return
    
    current_wallpaper_key = key
    config = WALLPAPERS[key]
    wallpaper_path = config["path"]
    
    try:
        if not os.path.exists(wallpaper_path):
            wallpaper_label.config(bg=CURRENT["secondary"], image="")
            wallpaper_label.image = ""
        else:
            cache_key = f"{key}_{root.winfo_width()}x{root.winfo_height()}"
            
            if cache_key in wallpaper_cache:
                wallpaper_img = wallpaper_cache[cache_key]
            else:
                img = Image.open(wallpaper_path)
                img = img.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
                wallpaper_img = ImageTk.PhotoImage(img)
                wallpaper_cache[cache_key] = wallpaper_img
            
            wallpaper_label.config(image=wallpaper_img, bg=CURRENT["secondary"])
            wallpaper_label.image = wallpaper_img
    except:
        wallpaper_label.config(bg=CURRENT["secondary"], image="")
        wallpaper_label.image = ""


def download_and_set_wallpaper(url: str, name: str = ""):
    """Download an image from `url`, save locally and set as wallpaper."""
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        wallpapers_dir = os.path.join(script_dir, "downloaded_wallpapers")
        os.makedirs(wallpapers_dir, exist_ok=True)

        # Determine filename
        if name:
            base = name
        else:
            base = os.path.basename(urllib.request.urlparse(url).path) or "wallpaper"

        # Ensure extension
        if not os.path.splitext(base)[1]:
            base = base + ".png"

        dest_path = os.path.join(wallpapers_dir, base)

        # Download
        urllib.request.urlretrieve(url, dest_path)

        # Verify image can be opened
        try:
            img = Image.open(dest_path)
            img.verify()  # verify won't load full image but checks validity
        except Exception:
            # Remove invalid file
            os.remove(dest_path)
            messagebox.showerror("Download Error", "Downloaded file is not a valid image.")
            return

        # Register in WALLPAPERS and set
        key = f"Downloaded: {base}"
        WALLPAPERS[key] = {"path": dest_path, "color": CURRENT["secondary"]}
        set_wallpaper(key)
        messagebox.showinfo("Wallpaper Set", f"Wallpaper downloaded and set: {base}")
    except urllib.error.URLError as e:
        messagebox.showerror("Download Error", f"Could not download image:\n{e}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

# --- SMOOTH BUTTON ANIMATIONS ---
def interpolate_color(color1, color2, progress):
    """Interpolate between two hex colors"""
    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def rgb_to_hex(rgb):
        return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))
    
    rgb1 = hex_to_rgb(color1)
    rgb2 = hex_to_rgb(color2)
    
    interpolated = tuple(
        rgb1[i] + (rgb2[i] - rgb1[i]) * progress
        for i in range(3)
    )
    return rgb_to_hex(interpolated)

def animate_button_press(button, original_bg, pressed_bg, duration=0.2):
    """Smooth button press animation"""
    def button_callback(progress):
        if progress < 0.5:
            color = interpolate_color(original_bg, pressed_bg, progress * 2)
        else:
            color = interpolate_color(pressed_bg, original_bg, (progress - 0.5) * 2)
        button.config(bg=color)
    
    anim_mgr.add_animation(button, f"btn_{id(button)}", duration, button_callback)

# --- START MENU ANIMATION ---
def show_start_menu(event):
    menu_window = tk.Toplevel(root, bg=CURRENT["taskbar_bg"], bd=3, relief="raised")
    menu_window.overrideredirect(True)
    menu_window.withdraw()
    
    start_btn_x = root.winfo_rootx() + start_button.winfo_x()
    start_btn_y = root.winfo_rooty() + start_button.winfo_y()
    
    menu_width = 280
    menu_height = 250
    menu_window.geometry(f"{menu_width}x{menu_height}+{start_btn_x}+{start_btn_y - menu_height}")
    
    header_frame = tk.Frame(menu_window, bg=CURRENT["taskbar_bg"])
    tk.Label(header_frame, text=" Lucky Star OS ", bg=CURRENT["taskbar_bg"], fg=CURRENT["text"],
             font=("Tahoma", 14, "bold"), anchor="w", padx=10).pack(fill="x", pady=10)
    header_frame.pack(fill="x")
    
    menu_content = tk.Frame(menu_window, bg=CURRENT["secondary"])
    menu_buttons = [
        ("🎮 Applications", lambda: [open_konata_app(), menu_window.destroy()]),
        ("📂 My Files", lambda: [messagebox.showinfo("Files", "Opening file manager... (Simulated)"), menu_window.destroy()]),
        ("🎨 Settings", lambda: [open_settings(), menu_window.destroy()]),
        ("🌐 Web Browser", lambda: [open_web_browser(), menu_window.destroy()]),
    ]
    
    for text, cmd in menu_buttons:
        btn = tk.Button(menu_content, text=text, command=cmd, relief="flat", 
                       bg=CURRENT["secondary"], fg=CURRENT["text"],
                       activebackground=CURRENT["accent"], anchor="w", padx=10, 
                       font=("Tahoma", 10), pady=6)
        btn.pack(fill="x", pady=2)
    
    menu_content.pack(fill="both", expand=True)
    
    shutdown_frame = tk.Frame(menu_window, bg=CURRENT["taskbar_bg"])
    tk.Button(shutdown_frame, text="  Log Off", command=lambda: menu_window.destroy(),
             relief="flat", bg=CURRENT["taskbar_bg"], fg=CURRENT["text"], 
             font=("Tahoma", 10, "bold")).pack(side="left", padx=10, pady=5)
    tk.Button(shutdown_frame, text="  Shut Down", command=lambda: root.destroy(),
             relief="flat", bg=CURRENT["accent"], fg=CURRENT["taskbar_bg"], 
             font=("Tahoma", 10, "bold")).pack(side="right", padx=10, pady=5)
    shutdown_frame.pack(side="bottom", fill="x")
    
    def menu_appear(progress):
        menu_window.attributes('-alpha', min(progress, 1.0))
    
    anim_mgr.add_animation(menu_window, "menu_appear", 0.3, menu_appear)
    menu_window.deiconify()

# --- DESKTOP ICONS ---
def create_icon(parent, text, command, emoji="📂"):
    icon_container = tk.Frame(parent, bg="", padx=5, pady=5, highlightthickness=0)
    icon_container.config(bg=root.cget("bg"))
    
    tk.Label(icon_container, text=emoji, font=("Segoe UI", 30), bg=root.cget("bg")).pack()
    tk.Label(icon_container, text=text, font=("Tahoma", 9, "bold"), fg=CURRENT["text"], bg=root.cget("bg")).pack(ipady=2)
    
    def on_enter(e):
        icon_container.config(bg="#444444")
    
    def on_leave(e):
        icon_container.config(bg=root.cget("bg"))
    
    def on_click(e):
        animate_button_press(icon_container, root.cget("bg"), CURRENT["accent"], 0.15)
        root.after(100, command)
    
    icon_container.bind("<Enter>", on_enter)
    icon_container.bind("<Leave>", on_leave)
    icon_container.bind("<Button-1>", on_click)
    
    icon_container.pack(pady=5)
    return icon_container

# --- PERFORMANCE OPTIMIZATION ---
class UIUpdater:
    def __init__(self, root):
        self.root = root
        self.running = True
    
    def update_loop(self):
        """Main update loop - 60 FPS"""
        if self.running:
            anim_mgr.update()
            self.root.after(16, self.update_loop)

# --- MAIN WINDOW ---
root = tk.Tk()
root.title("Lucky Star OS - Anime Edition")
root.geometry("1024x768")
root.config(bg=CURRENT["taskbar_bg"])

# Center window on screen
root.update_idletasks()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 1024
window_height = 768
center_x = (screen_width - window_width) // 2
center_y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

# Initialize managers
anim_mgr = AnimationManager()
ui_updater = UIUpdater(root)

# Wallpaper
wallpaper_label = tk.Label(root, bg=CURRENT["secondary"])
wallpaper_label.place(x=0, y=0, relwidth=1, relheight=1)
set_wallpaper(current_wallpaper_key)

# Right-click context menu on wallpaper
def show_wallpaper_context_menu(event):
    menu = tk.Menu(root, tearoff=0)
    menu.add_command(label="New Shortcut", command=create_shortcut_dialog)
    menu.add_separator()
    menu.add_command(label="Settings", command=open_settings)
    menu.post(event.x_root, event.y_root)

wallpaper_label.bind("<Button-3>", show_wallpaper_context_menu)

# Desktop Icons
icon_frame = tk.Frame(root)
icon_frame.config(bg=root.cget("bg"))
icon_frame.place(x=10, y=10)

create_icon(icon_frame, "Applications", open_konata_app, "🎮")
create_icon(icon_frame, "My Files", lambda: messagebox.showinfo("Files", "File manager... (Simulated)"), "📂")
create_icon(icon_frame, "Trash", lambda: messagebox.showinfo("Trash", "It's empty."), "🗑️")
create_icon(icon_frame, "Settings", open_settings, "⚙️")

# Load and display user-created shortcuts
load_shortcuts()
for name, (emoji, cmd) in shortcuts.items():
    create_shortcut_icon(icon_frame, name, emoji, cmd)

# Taskbar
taskbar = tk.Frame(root, height=35, bg=CURRENT["taskbar_bg"], bd=1, relief="raised")
taskbar.pack(side="bottom", fill="x")

start_button = tk.Button(taskbar, text="START", font=("Tahoma", 10, "bold"),
                         fg="white", bg=CURRENT["start_btn"], activebackground=CURRENT["accent"],
                         relief="raised", bd=3, padx=15, pady=2, cursor="hand2")
start_button.bind("<Button-1>", show_start_menu)
start_button.pack(side="left", padx=(3, 0), pady=2)

window_tabs = tk.Frame(taskbar, bg=CURRENT["taskbar_bg"])
window_tabs.pack(side="left", fill="both", expand=True)

tabs_label = tk.Label(window_tabs, text=" Lucky Star OS | Anime Edition | Themes", 
                      bg=CURRENT["taskbar_bg"], fg=CURRENT["text"], font=("Tahoma", 9))
tabs_label.pack(side="left", padx=10)

# System Tray
tray = tk.Frame(taskbar, bg=CURRENT["secondary"], padx=5)
tray.pack(side="right", fill="y", padx=2)

def update_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    time_label.config(text=current_time)
    root.after(1000, update_time)

time_label = tk.Label(tray, text="12:00 PM", fg=CURRENT["text"], bg=CURRENT["secondary"], 
                      font=("Tahoma", 9, "bold"))
time_label.pack(side="right", padx=5)

# Start updates
update_time()
ui_updater.update_loop()

# Cleanup on exit
def on_closing():
    anim_mgr.cleanup()
    ui_updater.running = False
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()
