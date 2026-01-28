import tkinter as tk
from tkinter import ttk

# --- Views / Pages ---
def DashboardHome(frame):
    ttk.Label(frame, text="Dashboard Home", font=("Arial", 14)).pack(pady=20)

def NewsScanner(frame):
    ttk.Label(frame, text="Fake News Detector", font=("Arial", 14)).pack(pady=20)

def CyberMonitor(frame):
    ttk.Label(frame, text="Cyber Threat Monitor", font=("Arial", 14)).pack(pady=20)

def MediaForensics(frame):
    ttk.Label(frame, text="Media Forensics", font=("Arial", 14)).pack(pady=20)

def Team(frame):
    ttk.Label(frame, text="Team Page", font=("Arial", 14)).pack(pady=20)

def AdminPanel(frame):
    ttk.Label(frame, text="Admin Panel", font=("Arial", 14)).pack(pady=20)

def Profile(frame, user):
    ttk.Label(frame, text=f"Profile: {user.name}", font=("Arial", 14)).pack(pady=20)

def Auth(frame, login_callback):
    ttk.Label(frame, text="Login Screen", font=("Arial", 14)).pack(pady=10)
    email_var = tk.StringVar()
    password_var = tk.StringVar()
    
    ttk.Label(frame, text="Email:").pack()
    ttk.Entry(frame, textvariable=email_var).pack()
    ttk.Label(frame, text="Password:").pack()
    ttk.Entry(frame, textvariable=password_var, show="*").pack()
    
    ttk.Button(frame, text="Login", command=lambda: login_callback(email_var.get(), password_var.get())).pack(pady=10)

# --- Intro Animation ---
def IntroAnimation(frame, on_complete):
    ttk.Label(frame, text="Intro Animation...", font=("Arial", 14)).pack(pady=20)
    ttk.Button(frame, text="Finish Intro", command=on_complete).pack(pady=10)

# --- Views equivalent ---
class View:
    DASHBOARD = "DASHBOARD"
    NEWS_SCANNER = "NEWS_SCANNER"
    CYBER_MONITOR = "CYBER_MONITOR"
    MEDIA_FORENSICS = "MEDIA_FORENSICS"
    ADMIN_LOGS = "ADMIN_LOGS"
    TEAM = "TEAM"
    PROFILE = "PROFILE"

# --- Mock User ---
class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

# --- Main App ---
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("CEREBRO Threat Intelligence System")
        self.root.geometry("900x600")

        self.current_view = View.DASHBOARD
        self.intro_complete = False
        self.user = None
        self.loading = False

        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill="both", expand=True)

        self.check_intro()

    # --- Intro ---
    def check_intro(self):
        if not self.intro_complete:
            self.show_intro()
        else:
            self.render_app()

    def show_intro(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        IntroAnimation(self.main_frame, self.finish_intro)

    def finish_intro(self):
        self.intro_complete = True
        self.render_app()

    # --- App Rendering ---
    def render_app(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if self.loading:
            ttk.Label(self.main_frame, text="Loading...", font=("Arial", 14)).pack(pady=20)
            return

        if not self.user:
            Auth(self.main_frame, self.login)
            return

        container = ttk.Frame(self.main_frame)
        container.pack(fill="both", expand=True)

        self.render_sidebar(container)
        self.render_main_content(container)

    # --- Sidebar ---
    def render_sidebar(self, parent):
        sidebar = ttk.Frame(parent, width=200)
        sidebar.pack(side="left", fill="y", padx=5, pady=5)

        ttk.Label(sidebar, text="CEREBRO", font=("Arial", 16, "bold")).pack(pady=10)

        menu_items = [
            (View.DASHBOARD, "Dashboard"),
            (View.NEWS_SCANNER, "Fake News Detector"),
            (View.CYBER_MONITOR, "Cyber Threat Monitor"),
            (View.MEDIA_FORENSICS, "Media Forensics"),
            (View.ADMIN_LOGS, "System Logs"),
            (View.TEAM, "About Team"),
            (View.PROFILE, "My Profile")
        ]

        for view, label in menu_items:
            ttk.Button(sidebar, text=label, width=20,
                       command=lambda v=view: self.change_view(v)).pack(pady=2)

        # User Info
        ttk.Label(sidebar, text=f"{self.user.name}", font=("Arial", 10)).pack(side="bottom", pady=10)
        ttk.Label(sidebar, text=f"{'Administrator' if self.user.role=='ADMIN' else 'Agent'}", font=("Arial", 8)).pack(side="bottom")

    def change_view(self, view):
        self.current_view = view
        self.render_app()

    # --- Main Content ---
    def render_main_content(self, parent):
        content_frame = ttk.Frame(parent)
        content_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        # Header
        header_text = {
            View.DASHBOARD: "Dashboard Overview",
            View.NEWS_SCANNER: "Information Security",
            View.CYBER_MONITOR: "Network Security",
            View.MEDIA_FORENSICS: "Media Forensics Lab",
            View.ADMIN_LOGS: "System Administration",
            View.TEAM: "Project Team",
            View.PROFILE: "User Profile"
        }.get(self.current_view, "Dashboard Overview")

        ttk.Label(content_frame, text=header_text, font=("Arial", 14, "bold")).pack(anchor="w", pady=5)

        # Page Content
        view_map = {
            View.DASHBOARD: DashboardHome,
            View.NEWS_SCANNER: NewsScanner,
            View.CYBER_MONITOR: CyberMonitor,
            View.MEDIA_FORENSICS: MediaForensics,
            View.ADMIN_LOGS: AdminPanel,
            View.TEAM: Team,
            View.PROFILE: lambda frame: Profile(frame, self.user)
        }

        view_map.get(self.current_view, DashboardHome)(content_frame)

    # --- Auth ---
    def login(self, email, password):
        # Mock login - you can replace with AuthContext logic
        if email and password:
            self.user = User("Kashaf Fatima", "ADMIN")
            self.render_app()

# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()