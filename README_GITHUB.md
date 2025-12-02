# 🎨 Lucky Star OS - Anime Themed Desktop Simulator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.7+](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/)
[![OS: Arch Linux & Windows](https://img.shields.io/badge/OS-Arch%20Linux%20%26%20Windows-blueviolet)]()
[![Alpha Release](https://img.shields.io/badge/Release-Alpha-red)]()

A nostalgic desktop OS simulator inspired by the Lucky Star anime series, featuring **6 beautiful character-based themes** and smooth animations.

## ✨ Features

### 🎨 6 Anime Character Themes
| Theme | Color | Character |
|-------|-------|-----------|
| **Konata's Gamer** 🎮 | Dark Blue & Gold | Konata Izumi - Gaming enthusiast |
| **Kagami's Shrine** 🏮 | Red & Crimson | Kagami Hiiragi - Traditional |
| **Miyuki's Study** 📚 | Purple & Silver | Miyuki Takara - Studious |
| **Tsukasa's Pink** 💕 | Bright Pink | Tsukasa Hiiragi - Cute & cheerful |
| **Haruhi's Purple** 💜 | Deep Purple | Haruhi Suzumiya - Mysterious |
| **Yuki's Winter** ❄️ | Cyan & Turquoise | Yuki Nagato - Cool & calm |

### ⚡ Technical Features
- **Smooth 60 FPS Animations** - Color interpolation and hover effects
- **Optimized Animation Manager** - Centralized animation system with auto-cleanup
- **Cached Wallpaper System** - Efficient image handling
- **Responsive Taskbar** - Real-time clock and window management
- **Interactive Desktop** - Hover effects and click animations
- **Theme Switching** - Change themes instantly via Settings
- **Cross-Platform** - Windows and Arch Linux support

### 💻 UI Components
- 📋 **Start Menu** - Windows XP style with character names
- 🖥️ **Desktop Icons** - Applications, Files, Trash, Settings
- 📊 **Taskbar** - Shows open windows and system time
- ⚙️ **Settings Panel** - Easy theme and wallpaper switching
- 🎯 **Hover Effects** - Interactive visual feedback

---

## 📸 Screenshots

```
┌─────────────────────────────────────────────────────┐
│  Lucky Star OS - Anime Edition              [_][□][X] │
├─────────────────────────────────────────────────────┤
│                                                      │
│  🎮 Applications                                     │
│  📂 My Files                                         │
│  🗑️  Trash                                           │
│  ⚙️  Settings                                        │
│                                                      │
│                                                      │
│  ┌────────────────────────────────────────────────┐ │
│  │ [START] Haruhi Tab | Game Store | Lucky...  [Clock] │
│  └────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Windows
```bash
# Install Python 3.7+ and run
python lucky_star_os_enhanced.py
```

### Arch Linux
```bash
# One-command installation
chmod +x install_lucky_star_os.sh
./install_lucky_star_os.sh

# Then launch
lucky-star
```

---

## 📦 Installation

### Requirements
- **Python**: 3.7 or higher
- **Pillow**: For image handling
- **Tkinter**: GUI toolkit (usually included with Python)

### Windows Installation

```bash
# 1. Install Pillow
pip install Pillow

# 2. Run the OS
python lucky_star_os_enhanced.py
```

### Arch Linux Installation

```bash
# Automatic installation
chmod +x install_lucky_star_os.sh
./install_lucky_star_os.sh

# After installation
lucky-star
```

### Manual Installation (All Systems)

```bash
# 1. Clone or download
git clone https://github.com/yourusername/lucky-star-os.git
cd lucky-star-os

# 2. Install dependencies
pip install --user Pillow

# 3. Run
python3 lucky_star_os_enhanced.py
```

---

## 🎮 Usage

### Launch the OS
```bash
python3 lucky_star_os_enhanced.py
```

### Change Theme
1. Click **START** button (bottom-left)
2. Select **Settings** ⚙️
3. Choose your favorite theme
4. OS updates instantly!

### Desktop Icons
- **Applications** 🎮 - Launch simulated apps
- **My Files** 📂 - File browser
- **Trash** 🗑️ - Empty trash
- **Settings** ⚙️ - Theme switcher

---

## 🛠️ Customization

### Add Custom Wallpapers

Place image files in the same directory as the OS:
```bash
cp your_image.png konata_wallpaper.png
```

Supported formats: PNG, JPG, BMP, GIF, TIFF

### Create Custom Themes

Edit `lucky_star_os_enhanced.py` and modify the `THEMES` dictionary:

```python
THEMES = {
    "Your Theme": {
        "name": "Your Theme Name",
        "taskbar_bg": "#1A237E",    # Taskbar color
        "start_btn": "#E74C3C",     # Start button color
        "accent": "#FFD700",        # Accent color
        "secondary": "#2C3E50",     # Secondary background
        "text": "white",            # Text color
        "description": "Your description"
    },
}
```

---

## 📋 Project Structure

```
lucky-star-os/
├── lucky_star_os_enhanced.py       # Main OS application
├── install_lucky_star_os.sh         # Arch Linux installer
├── uninstall_lucky_star_os.sh       # Arch Linux uninstaller
├── QUICKSTART.sh                    # Quick start guide
├── README.md                        # Main documentation
├── README_ARCH_LINUX.md             # Arch Linux specific guide
├── SETUP_GUIDE.md                   # Detailed setup instructions
├── LICENSE                          # MIT License
├── .gitignore                       # Git ignore rules
└── CHANGELOG.md                     # Version history
```

---

## 🔄 Animation System

The OS uses an optimized animation manager:

```python
anim_mgr = AnimationManager()

# Smooth color transitions
def animate_button_press(button, original_bg, pressed_bg):
    def callback(progress):
        color = interpolate_color(original_bg, pressed_bg, progress)
        button.config(bg=color)
    
    anim_mgr.add_animation(button, "btn_id", 0.2, callback)
```

Features:
- ✅ 60 FPS frame rate
- ✅ Automatic cleanup
- ✅ Duplicate prevention
- ✅ Smooth color interpolation

---

## 🐛 Known Issues & Limitations

### Alpha Release (v0.1.0)
- ⚠️ Wallpaper images need manual setup
- ⚠️ Some simulated features don't have full functionality
- ⚠️ File browser is simulated only
- ⚠️ Web browser is simulated only
- ℹ️ Arch Linux installer is for 64-bit systems only

### Planned Features
- ✨ Full file manager integration
- ✨ Real web browser integration
- ✨ Custom theme creator UI
- ✨ More anime themes
- ✨ Taskbar window preview
- ✨ System tray integration

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Changelog

### v0.1.0 - Alpha Release (December 1, 2025)
- ✨ Initial release
- 🎨 6 anime character themes
- ⚡ Smooth 60 FPS animations
- 💻 Functional Start menu
- 🖥️ Desktop icons
- 📊 System taskbar
- 🔧 Settings panel
- 📦 Arch Linux installer
- 📚 Complete documentation

---

## 📞 Support

For help and documentation:
- 📖 **Main Guide**: See [README.md](README.md)
- 🐧 **Arch Linux**: See [README_ARCH_LINUX.md](README_ARCH_LINUX.md)
- 🔧 **Setup Help**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- 🚀 **Quick Start**: See [QUICKSTART.sh](QUICKSTART.sh)

---

## 📜 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

**Note**: This is a fan-made project inspired by Lucky Star anime. Lucky Star © Kyoto Animation.

---

## 🌟 Acknowledgments

- **Inspiration**: Lucky Star anime series by Kyoto Animation
- **Libraries**: Python, Tkinter, Pillow
- **Community**: All contributors and testers

---

## 🎌 About Lucky Star

Lucky Star is a manga and anime series about four high school girls. This project brings their personalities and aesthetics to a desktop OS simulator:

- **Konata Izumi** 🎮 - Gaming enthusiast
- **Kagami Hiiragi** 🏮 - Traditional and responsible
- **Miyuki Takara** 📚 - Intelligent and studious
- **Tsukasa Hiiragi** 💕 - Sweet and cheerful

---

## 🚀 Getting Started

```bash
# Clone
git clone https://github.com/yourusername/lucky-star-os.git
cd lucky-star-os

# Install dependencies
pip install Pillow

# Run
python3 lucky_star_os_enhanced.py
```

**That's it! Enjoy your Lucky Star OS!** 🎨✨

---

**Status**: 🟡 Alpha Release - Not production-ready, but fully functional for entertainment purposes.

**Maintained by**: The Lucky Star OS Community
**Last Updated**: December 1, 2025
