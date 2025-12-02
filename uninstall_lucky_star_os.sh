#!/bin/bash

# ============================================
# LUCKY STAR OS - UNINSTALLER
# Removes all Lucky Star OS files
# ============================================

set -e

echo "╔══════════════════════════════════════════╗"
echo "║  Lucky Star OS - Uninstaller            ║"
echo "╚══════════════════════════════════════════╝"
echo ""

echo "⚠️  This will remove Lucky Star OS from your system."
read -p "Are you sure? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Uninstall cancelled."
    exit 0
fi

echo ""
echo "Removing Lucky Star OS files..."

# Remove installation directory
if [ -d "$HOME/.local/share/lucky_star_os" ]; then
    rm -rf "$HOME/.local/share/lucky_star_os"
    echo "✓ Removed installation directory"
fi

# Remove launcher
if [ -f "$HOME/.local/bin/lucky-star" ]; then
    rm "$HOME/.local/bin/lucky-star"
    echo "✓ Removed launcher script"
fi

# Remove desktop entry
if [ -f "$HOME/.local/share/applications/lucky-star-os.desktop" ]; then
    rm "$HOME/.local/share/applications/lucky-star-os.desktop"
    echo "✓ Removed desktop entry"
fi

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║  ✓ Uninstall Complete                   ║"
echo "╚══════════════════════════════════════════╝"
echo ""
echo "Lucky Star OS has been removed from your system."
