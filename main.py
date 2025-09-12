#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cryptography Assignment Main Program
Cryptosystem Security Analysis Tool
"""

import sys
import os
from src.menu_en import MainMenu

def main():
    """Main program entry point"""
    print("=" * 60)
    print("🔐 Cryptography Assignment - Cryptosystem Security Analysis Tool")
    print("🔐 Cryptosystem Security Analysis Tool")
    print("=" * 60)
    print()
    
    # Check dependencies
    try:
        import cryptography
        import numpy
        import matplotlib
        print("✅ All dependencies are correctly installed")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return
    
    # Start main menu
    menu = MainMenu()
    menu.run()

if __name__ == "__main__":
    main()
