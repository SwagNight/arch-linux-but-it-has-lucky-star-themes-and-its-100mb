#!/bin/bash

# ============================================
# LUCKY STAR OS - ARCH LINUX INSTALLER
# Easy one-command installation
# ============================================

set -e  # Exit on any error

echo "╔══════════════════════════════════════════╗"
echo "║  🎨 Lucky Star OS - Arch Linux Edition  ║"
echo "║       Easy Installation Script           ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running on Arch Linux
if [ ! -f /etc/arch-release ]; then
    echo -e "${RED}✗ This script is designed for Arch Linux only${NC}"
    echo "Please install Arch Linux first, then run this installer."
    exit 1
fi

echo -e "${BLUE}[1/5]${NC} Checking system requirements..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${YELLOW}Installing Python 3...${NC}"
    sudo pacman -S --noconfirm python3
fi

# Check if pip is installed
if ! command -v pip &> /dev/null; then
    echo -e "${YELLOW}Installing pip...${NC}"
    sudo pacman -S --noconfirm python-pip
fi

# Check if tk is installed
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo -e "${YELLOW}Installing tkinter...${NC}"
    sudo pacman -S --noconfirm tk
fi

echo -e "${GREEN}✓ System requirements satisfied${NC}"
echo ""

echo -e "${BLUE}[2/5]${NC} Installing Python dependencies..."

# Create requirements file
cat > /tmp/lucky_star_requirements.txt << 'EOF'
Pillow>=10.0.0
EOF

pip install -q --user -r /tmp/lucky_star_requirements.txt

echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

echo -e "${BLUE}[3/5]${NC} Setting up installation directory..."

# Create installation directory
INSTALL_DIR="$HOME/.local/share/lucky_star_os"
mkdir -p "$INSTALL_DIR"

echo -e "${GREEN}✓ Installation directory: $INSTALL_DIR${NC}"
echo ""

echo -e "${BLUE}[4/5]${NC} Copying Lucky Star OS files..."

# Copy the main script
if [ -f "lucky_star_os_enhanced.py" ]; then
    cp lucky_star_os_enhanced.py "$INSTALL_DIR/"
    chmod +x "$INSTALL_DIR/lucky_star_os_enhanced.py"
    echo -e "${GREEN}✓ OS files copied${NC}"
else
    echo -e "${RED}✗ Error: lucky_star_os_enhanced.py not found in current directory${NC}"
    exit 1
fi

echo ""

echo -e "${BLUE}[5/5]${NC} Creating launcher script..."

# Create launcher script
LAUNCHER_DIR="$HOME/.local/bin"
mkdir -p "$LAUNCHER_DIR"

cat > "$LAUNCHER_DIR/lucky-star" << 'EOF'
#!/bin/bash
python3 "$HOME/.local/share/lucky_star_os/lucky_star_os_enhanced.py"
EOF

chmod +x "$LAUNCHER_DIR/lucky-star"

echo -e "${GREEN}✓ Launcher created${NC}"
echo ""

# Create desktop entry for applications menu
DESKTOP_DIR="$HOME/.local/share/applications"
mkdir -p "$DESKTOP_DIR"

cat > "$DESKTOP_DIR/lucky-star-os.desktop" << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=Lucky Star OS
Comment=Anime-themed OS simulator with 6 themes
Exec=python3 %HOME%/.local/share/lucky_star_os/lucky_star_os_enhanced.py
Icon=utilities-system-monitor
Categories=System;Utility;
Terminal=false
EOF

echo -e "${GREEN}✓ Desktop entry created${NC}"
echo ""

# Check if launcher is in PATH
if [[ ":$PATH:" == *":$LAUNCHER_DIR:"* ]]; then
    IN_PATH=true
else
    IN_PATH=false
fi

echo "╔══════════════════════════════════════════╗"
echo "║  ✓ Installation Complete!               ║"
echo "╚══════════════════════════════════════════╝"
echo ""
echo "To launch Lucky Star OS, use one of these commands:"
echo ""

if [ "$IN_PATH" = true ]; then
    echo -e "${GREEN}1. From terminal:${NC}"
    echo "   lucky-star"
    echo ""
else
    echo -e "${YELLOW}1. From terminal (if ~/.local/bin is in PATH):${NC}"
    echo "   lucky-star"
    echo ""
    echo -e "${YELLOW}2. Or use the full path:${NC}"
    echo "   ~/.local/bin/lucky-star"
    echo ""
    echo -e "${YELLOW}3. Add to PATH (add this to ~/.bashrc or ~/.zshrc):${NC}"
    echo "   export PATH=\$PATH:\$HOME/.local/bin"
    echo ""
fi

echo -e "${BLUE}Installation path:${NC} $INSTALL_DIR"
echo -e "${BLUE}Launcher location:${NC} $LAUNCHER_DIR/lucky-star"
echo -e "${BLUE}Desktop entry:${NC} $DESKTOP_DIR/lucky-star-os.desktop"
echo ""

echo -e "${GREEN}🎨 Enjoy your Lucky Star OS with 6 anime themes!${NC}"
echo ""
