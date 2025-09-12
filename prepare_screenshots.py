#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Screenshot Preparation Script
Automatically runs all required functions for screenshot capture
"""

import sys
import os
import time
import subprocess

# Add project root directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

def run_demo_sequence():
    """Run all demos in sequence for screenshot preparation"""
    
    print("🔐 Cryptography Assignment - Screenshot Preparation")
    print("=" * 60)
    print("This script will run all required demos for screenshot capture.")
    print("Please capture screenshots as indicated by the prompts.")
    print()
    
    demos = [
        {
            "name": "Main Menu Interface",
            "description": "Screenshot 13: Main Menu Interface",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Capture the main menu\n3. Press Ctrl+C to exit"
        },
        {
            "name": "AES Encryption Demo",
            "description": "Screenshot 1: AES Encryption Demonstration",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '1' for Symmetric Encryption\n3. Select '1' for AES Encryption/Decryption\n4. Capture the complete demo output\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "DES vs AES Performance",
            "description": "Screenshot 2: DES vs AES Performance Comparison",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '1' for Symmetric Encryption\n3. Select '4' for Performance Testing\n4. Capture the performance comparison table\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "RSA Encryption Demo",
            "description": "Screenshot 3: RSA Key Generation and Encryption",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '2' for Asymmetric Encryption\n3. Select '1' for RSA Encryption/Decryption\n4. Capture the complete RSA demo\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "Hash Function Demo",
            "description": "Screenshot 4: Hash Function Avalanche Effect Analysis",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '3' for Hash Functions\n3. Select '3' for Hash Collision Detection\n4. Capture the avalanche effect results\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "Randomness Testing",
            "description": "Screenshot 5: Randomness Test Results",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '4' for Random Number Generator\n3. Select '3' for Randomness Testing\n4. Capture the test results\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "TLS Security Analysis",
            "description": "Screenshot 6: TLS Security Analysis Report",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '5' for TLS Security Analysis\n3. Select '1' for SSL/TLS Version Detection\n4. Enter 'www.google.com' when prompted\n5. Capture the analysis results\n6. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "Frequency Analysis Attack",
            "description": "Screenshot 7: Frequency Analysis Attack Demonstration",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '6' for Cryptographic Attacks\n3. Select '1' for Frequency Analysis Attack\n4. Capture the attack demonstration\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "Brute Force Attack",
            "description": "Screenshot 8: Brute Force Attack Progress",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '6' for Cryptographic Attacks\n3. Select '2' for Brute Force Attack Demo\n4. Capture the attack progress\n5. Press Enter to continue, then select '5' to return"
        },
        {
            "name": "Performance Testing",
            "description": "Screenshot 16: Performance Test Execution",
            "command": "python main.py",
            "instructions": "1. Run the command\n2. Select '7' for Performance Testing\n3. Capture the performance test execution\n4. Press Enter to continue, then select '8' to exit"
        }
    ]
    
    for i, demo in enumerate(demos, 1):
        print(f"\n{'='*60}")
        print(f"Demo {i}/{len(demos)}: {demo['name']}")
        print(f"Description: {demo['description']}")
        print(f"{'='*60}")
        print(f"Instructions:")
        print(demo['instructions'])
        print()
        
        input("Press Enter when ready to run this demo...")
        
        print(f"Running: {demo['command']}")
        print("=" * 40)
        
        try:
            # Run the command
            result = subprocess.run(demo['command'], shell=True, text=True)
            print(f"\nDemo completed with exit code: {result.returncode}")
        except KeyboardInterrupt:
            print("\nDemo interrupted by user")
        except Exception as e:
            print(f"\nError running demo: {e}")
        
        print(f"\nDemo {i} completed. Please capture the screenshot.")
        input("Press Enter to continue to the next demo...")
    
    print(f"\n{'='*60}")
    print("All demos completed!")
    print("Please also run the following additional commands for remaining screenshots:")
    print()
    print("Additional Commands:")
    print("1. python test_quick_en.py  # Screenshot 11: Complete Test Suite")
    print("2. python test_all_functions.py  # Screenshot 15: Detailed Test Logs")
    print("3. Show installation process  # Screenshot 12: Installation")
    print("4. Show code structure  # Screenshot 14: Code Structure")
    print()
    print("Screenshot preparation complete!")

def run_quick_tests():
    """Run quick tests for screenshot capture"""
    print("\n🔐 Running Quick Tests for Screenshots")
    print("=" * 50)
    
    print("Running test_quick_en.py...")
    try:
        result = subprocess.run("python test_quick_en.py", shell=True, text=True)
        print(f"Quick tests completed with exit code: {result.returncode}")
    except Exception as e:
        print(f"Error running quick tests: {e}")
    
    print("\nRunning test_all_functions.py...")
    try:
        result = subprocess.run("python test_all_functions.py", shell=True, text=True)
        print(f"All function tests completed with exit code: {result.returncode}")
    except Exception as e:
        print(f"Error running all function tests: {e}")

def show_project_structure():
    """Show project structure for screenshot"""
    print("\n🔐 Project Structure for Screenshot")
    print("=" * 50)
    
    def print_tree(directory, prefix="", max_depth=3, current_depth=0):
        if current_depth >= max_depth:
            return
        
        items = sorted(os.listdir(directory))
        for i, item in enumerate(items):
            if item.startswith('.'):
                continue
            
            item_path = os.path.join(directory, item)
            is_last = i == len(items) - 1
            current_prefix = "└── " if is_last else "├── "
            print(f"{prefix}{current_prefix}{item}")
            
            if os.path.isdir(item_path) and current_depth < max_depth - 1:
                next_prefix = prefix + ("    " if is_last else "│   ")
                print_tree(item_path, next_prefix, max_depth, current_depth + 1)
    
    print("Project Structure:")
    print("cryptosystem-assignment/")
    print_tree(".", max_depth=3)

def main():
    """Main function"""
    print("🔐 Cryptography Assignment Screenshot Preparation")
    print("=" * 60)
    print("This script will help you prepare all required screenshots.")
    print()
    
    while True:
        print("Select an option:")
        print("1. Run all demos in sequence")
        print("2. Run quick tests only")
        print("3. Show project structure")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            run_demo_sequence()
            break
        elif choice == '2':
            run_quick_tests()
            break
        elif choice == '3':
            show_project_structure()
            input("\nPress Enter to continue...")
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
