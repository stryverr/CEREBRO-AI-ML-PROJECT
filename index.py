import tkinter as tk

# Import the App class from your main app file
from app import App  # assuming the previous code is saved as app.py

# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    
    # If you had an AuthProvider, you can initialize the user state here
    # For example, pass initial user info to App if needed
    app = App(root)
    
    root.mainloop()
