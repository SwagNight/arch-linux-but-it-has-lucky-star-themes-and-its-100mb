# 🎨 Lucky Star OS - Arch Linux Edition

An anime-themed OS simulator inspired by the Lucky Star anime, with 6 beautiful character-based themes and smooth animations.

## 🌟 Features

### 6 Anime Themes
1. **Konata's Gamer** 🎮 - Dark blue with gold accents
2. **Kagami's Shrine** 🏮 - Deep red with crimson tones  
3. **Miyuki's Study** 📚 - Purple and silver aesthetic
4. **Tsukasa's Pink** 💕 - Cute bright pink theme
5. **Haruhi's Purple** 💜 - Mysterious deep purple
6. **Yuki's Winter** ❄️ - Cool cyan and turquoise

### Technical Features
- ⚡ 60 FPS smooth animations
- 🎯 Hover effects and interactive UI
- 🖼️ Wallpaper system with caching
- 💻 Functional Start menu
- 🕐 Real-time system clock
- 📱 Responsive taskbar
- 🎮 Desktop icon shortcuts

---

## 📦 Installation on Arch Linux

### Quick Install (Recommended)

```bash
cd /path/to/lucky_star_os
chmod +x install_lucky_star_os.sh
./install_lucky_star_os.sh
```

The installer will:
- ✅ Check for Arch Linux
- ✅ Install Python 3 and required packages
- ✅ Install tkinter and Pillow
- ✅ Set up the OS in `~/.local/share/lucky_star_os/`
- ✅ Create a launcher in `~/.local/bin/lucky-star`
- ✅ Create a desktop application entry

### Manual Installation

If you prefer manual installation:

```bash
# 1. Install dependencies
sudo pacman -S python3 python-pip tk

# 2. Install Python packages
pip install --user Pillow

# 3. Create installation directory
mkdir -p ~/.local/share/lucky_star_os
cp lucky_star_os_enhanced.py ~/.local/share/lucky_star_os/

# 4. Create launcher
mkdir -p ~/.local/bin
cat > ~/.local/bin/lucky-star << 'EOF'
#!/bin/bash
python3 ~/.local/share/lucky_star_os/lucky_star_os_enhanced.py
EOF
chmod +x ~/.local/bin/lucky-star

# 5. Add to PATH (optional but recommended)
echo 'export PATH=$PATH:~/.local/bin' >> ~/.bashrc
source ~/.bashrc
```

---

## 🚀 Running Lucky Star OS

After installation, you can launch it in three ways:

### Option 1: Command Line (Easiest)
```bash
lucky-star
```

### Option 2: Using Python Directly
```bash
python3 ~/.local/share/lucky_star_os/lucky_star_os_enhanced.py
```

### Option 3: Application Menu
Search for "Lucky Star OS" in your application menu (if using desktop environment)

---

## 🎨 How to Use

### Change Themes
1. Click the **START** button (bottom left)
2. Select **Settings** ⚙️
3. Choose any of the 6 themes
4. OS updates instantly with new colors!

### Desktop Icons
- **Applications** 🎮 - Launch simulated apps
- **My Files** 📂 - File manager simulation
- **Trash** 🗑️ - Empty trash (simulated)
- **Settings** ⚙️ - Change themes and wallpapers

### Start Menu
- Applications
- My Files
- Settings
- Web Browser (simulated)
- Log Off / Shut Down

---

## 📋 System Requirements

- **OS**: Arch Linux (any recent version)
- **Python**: 3.7 or higher
- **RAM**: 100MB minimum
- **Disk Space**: ~50MB (with dependencies)
- **Display**: Any X11/Wayland display server

---

## 📂 File Structure

```
~/.local/share/lucky_star_os/
├── lucky_star_os_enhanced.py      # Main OS application

~/.local/bin/
├── lucky-star                      # Launcher script

~/.local/share/applications/
├── lucky-star-os.desktop           # Desktop entry
```

---

## 🔧 Customization

### Add Custom Wallpapers

Place image files in the same directory as the OS:

```bash
cp your_image.png ~/.local/share/lucky_star_os/konata_wallpaper.png
```

Supported formats: PNG, JPG, BMP, etc.

### Modify Themes

Edit `lucky_star_os_enhanced.py` and modify the `THEMES` dictionary:

```python
THEMES = {
    "Your Theme": {
        "name": "Your Theme Name",
        "taskbar_bg": "#HEXCOLOR",
        "start_btn": "#HEXCOLOR",
        "accent": "#HEXCOLOR",
        "secondary": "#HEXCOLOR",
        "text": "#HEXCOLOR",
        "description": "Your description"
    },
    # ... other themes
}
```

---

## 🐛 Troubleshooting

### `lucky-star: command not found`
Add to your shell configuration file (`~/.bashrc` or `~/.zshrc`):
```bash
export PATH=$PATH:~/.local/bin
```
Then reload: `source ~/.bashrc`

### Tkinter import error
Install tkinter:
```bash
sudo pacman -S tk
```

### Pillow import error
Install Pillow:
```bash
pip install --user Pillow
```

### Wallpaper not showing
- Ensure image files are in the correct directory
- Check file permissions
- Try a different image format

---

## 📝 License

Free to use and modify for personal use.

---

## 🎌 About Lucky Star

Lucky Star is an anime series about four high school girls. This OS is themed after the main characters' personalities and aesthetics.

---

## ✨ Enjoy Your Lucky Star OS!

For updates and more information, check the included documentation.

**Happy theming!** 🎨
