"""
Hand Gesture Detection System
--------------------------------
Controls system actions using hand gestures.
"""

import os

def main():
    print("🚀 Starting Hand Gesture System")
    
    print("Choose mode:")
    print("1. Window Control")
    print("2. Media Control")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        os.system("python gesture-control-windows.py")
    elif choice == "2":
        os.system("python gesture-control-media.py")
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()