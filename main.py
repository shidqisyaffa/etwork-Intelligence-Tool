"""
main.py
Entry point for the Network Intelligence Tool.
Initializes and runs the Professional Cyber Security GUI.
"""
from gui_interface import NetworkApp

def main():
    try:
        app = NetworkApp()
        app.mainloop()
    except Exception as e:
        print(f"Failed to start application: {e}")

if __name__ == "__main__":
    main()
