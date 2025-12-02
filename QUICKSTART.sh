#!/bin/bash

# ============================================
# LUCKY STAR OS - QUICK START GUIDE
# For Arch Linux Users
# ============================================

echo "╔═══════════════════════════════════════════════════════╗"
echo "║     🎨 Lucky Star OS - Quick Start Guide             ║"
echo "║           For Arch Linux                              ║"
echo "╚═══════════════════════════════════════════════════════╝"
echo ""

# Detect shell
SHELL_NAME=$(basename "$SHELL")

echo "📌 INSTALLATION STEPS:"
echo ""
echo "1️⃣  Make the installer executable:"
echo "    chmod +x install_lucky_star_os.sh"
echo ""
echo "2️⃣  Run the installer:"
echo "    ./install_lucky_star_os.sh"
echo ""
echo "3️⃣  After installation completes, launch the OS:"
echo "    lucky-star"
echo ""

echo "═══════════════════════════════════════════════════════"
echo ""

echo "🚀 IF YOU ALREADY HAVE IT INSTALLED:"
echo ""
echo "Launch with:"
echo "    lucky-star"
echo ""

echo "═══════════════════════════════════════════════════════"
echo ""

echo "⚙️  SYSTEM REQUIREMENTS (Arch Linux):"
echo "   • Python 3.7+"
echo "   • tkinter (tk package)"
echo "   • Pillow (Python image library)"
echo ""

echo "📝 DETECTED SHELL: $SHELL_NAME"
echo ""

# Offer to run installer
read -p "Do you want to run the installer now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    if [ -f "install_lucky_star_os.sh" ]; then
        chmod +x install_lucky_star_os.sh
        ./install_lucky_star_os.sh
    else
        echo "❌ Error: install_lucky_star_os.sh not found in current directory"
        exit 1
    fi
else
    echo "You can run the installer later with: ./install_lucky_star_os.sh"
    exit 0
fi
