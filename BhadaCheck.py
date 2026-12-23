# Designed with https://visualtkinter.com 
import tkinter as tk
from tkinter import ttk
import math


# stops_data.py
# Coordinates are APPROXIMATE (written from memory). Verify each one on
# Google Maps (right-click the spot > click the coordinates to copy).

STOPS = {
    # Central
    "Ratnapark":        (27.7060, 85.3150),
    "New Road":         (27.7040, 85.3090),
    "Durbar Marg":      (27.7115, 85.3170),
    "Kantipath":        (27.7080, 85.3160),
    "Sundhara":         (27.7005, 85.3135),
    "Bagbazar":         (27.7055, 85.3195),
    "Tripureshwor":     (27.6945, 85.3125),
    "Thapathali":       (27.6925, 85.3180),

    # Thamel and nearby
    "Thamel":           (27.7154, 85.3123),
    "Lainchaur":        (27.7185, 85.3150),
    "Kalimati":         (27.6980, 85.2990),
    "Teku":             (27.6960, 85.3060),

    # East
    "Baneshwor":        (27.6893, 85.3425),
    "Koteshwor":        (27.6786, 85.3495),
    "Tinkune":          (27.6850, 85.3480),
    "Sinamangal":       (27.6965, 85.3530),
    "Chabahil":         (27.7180, 85.3460),
    "Boudha":           (27.7215, 85.3620),
    "Gaushala":         (27.7090, 85.3430),
    "Maitighar":        (27.6945, 85.3235),
    "Putalisadak":      (27.7040, 85.3225),

    # North
    "Balaju":           (27.7345, 85.3040),
    "Gongabu":          (27.7350, 85.3140),
    "Samakhusi":        (27.7340, 85.3195),
    "Maharajgunj":      (27.7370, 85.3300),
    "Basundhara":       (27.7440, 85.3370),
    "Budhanilkantha":   (27.7780, 85.3630),
    "Tokha":            (27.7550, 85.3300),

    # West and southwest
    "Kalanki":          (27.6933, 85.2812),
    "Swayambhu":        (27.7149, 85.2905),
    "Sitapaila":        (27.7090, 85.2780),
    "Balkhu":           (27.6835, 85.3010),
    "Kuleshwor":        (27.6940, 85.2945),

    # South (toward Lalitpur)
    "Jawalakhel":       (27.6730, 85.3135),
    "Kupondole":        (27.6890, 85.3175),
    "Pulchowk":         (27.6785, 85.3170),
    "Satdobato":        (27.6580, 85.3245),
    "Imadol":           (27.6525, 85.3480),
}

constant1 = 111_000
constant2 = 111_000 * math.cos(math.radians(27.7))   


THEME_BG = "#f5972d"
THEME_FG = "#1a1a1a"
THEME_ACCENT = "#2a7de1"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)


def apply_theme(root):
    """Apply the project theme as defaults; per-widget options override these."""
    root.configure(bg=THEME_BG)
    root.option_add("*background", THEME_BG)
    root.option_add("*foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)
    root.option_add("*Entry.background", THEME_FIELD_BG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Button.background", THEME_ACCENT)
    root.option_add("*Button.foreground", THEME_ACCENT_FG)
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure(".", background=THEME_BG, foreground=THEME_FG, fieldbackground=THEME_FIELD_BG, font=THEME_FONT)

def center_window(win, width, height):
    win.update_idletasks()
    x = (win.winfo_screenwidth() - width) // 2
    y = (win.winfo_screenheight() - height) // 2
    win.geometry(f"{width}x{height}+{x}+{y}")

class Application:
    def __init__(self, root):
        self.root = root
        root.title("Kathmandu Bus Fare Calculator")
        center_window(root, 520, 420)
        apply_theme(root)

        self.label1 = tk.Label(root, text="Welcome to Bhada Fare Calculator ", wraplength=320, font=("Helvetica", 16, "bold"))
        self.label1.place(x=100, y=20, width=320, height=40)

        self.label2 = tk.Label(root, text="Choose where you currently are and where you want to go", wraplength=350, font=("Helvetica", 11))
        self.label2.place(x=86, y=60, width=350, height=30)

        self.label3 = tk.Label(root, text="Current Street:", wraplength=100, font=("Helvetica", 11, "bold"))
        self.label3.place(x=210, y=100, width=100, height=30)

        self.start_box = ttk.Combobox(root, values=sorted(STOPS.keys()), state="readonly")
        self.start_box.place(x=143, y=137, width=234, height=28)

        self.label4 = tk.Label(root, text="Destination Street:", font=("Helvetica", 11, "bold"))
        self.label4.place(x=173, y=174, width=174, height=26)

        self.end_box = ttk.Combobox(root, values=sorted(STOPS.keys()), state="readonly")
        self.end_box.place(x=143, y=211, width=234, height=28)

        self.button1 = tk.Button(root, text="Proceed", command=self.on_calculate)
        self.button1.place(x=201, y=250, width=119, height=46)

        self.result_label = tk.Label(root, text="", font=("Helvetica", 12))
        self.result_label.place(x=60, y=311, width=400, height=26)

    def on_calculate(self):
        start = self.start_box.get()
        end = self.end_box.get()

        if start not in STOPS or end not in STOPS:
            self.result_label.config(text="Please choose both stops first.")
            return
        if start == end:
            self.result_label.config(text="Current and destination can't be the same.")
            return
        lat1, lon1 = STOPS[start]
        lat2, lon2 = STOPS[end]

        north_south = (lat1 - lat2) * constant1
        east_west = (lon1 - lon2) * constant2
        road_distance = math.sqrt(north_south**2 + east_west**2) * 1.3

        self.start_choice = start
        self.end_choice = end
        self.distance = road_distance
        self.root.destroy()


def calculate_base_fare(distance):
    km = distance / 1000

    if km <= 5:
        return 24
    elif km <= 10:
        return 33
    elif km <= 15:
        return 39
    elif km <= 20:
        return 44
    else:
        return 50


def calculate_discount(disability, student, senior):
    discount = 0
    category = "No discount"

    if student == "Yes":
        discount = 45
        category = "Student"

    if disability == "Yes" and discount < 50:
        discount = 50
        category = "Person with disability"

    if senior == "Yes" and discount < 50:
        discount = 50
        category = "Senior citizen"

    if discount == 50:
        if disability == "Yes" and senior == "Yes":
            category = "Person with disability / Senior citizen"

    return discount, category

       

def open_result_window(start, end, distance):
    win = tk.Tk()
    win.title("Passenger Discount Details")
    center_window(win, 520, 520)
    win.configure(bg=THEME_BG)

    # Heading
    tk.Label(
        win,
        text="Passenger Discount Eligibility",
        font=("Helvetica", 16, "bold"),
        bg=THEME_BG,
        fg=THEME_FG
    ).pack(pady=(25, 15))

    # Retain information from first popup
    tk.Label(
        win,
        text=f"From: {start}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"To: {end}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Estimated distance: {distance:.0f} m",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    # Instructions
    tk.Label(
        win,
        text="Please answer the following questions:",
        font=("Helvetica", 11, "bold"),
        bg=THEME_BG
    ).pack(pady=(20, 10))

    # Disability question
    tk.Label(
        win,
        text="Are you a person with a disability?",
        bg=THEME_BG
    ).pack(pady=5)

    disability_box = ttk.Combobox(
        win,
        values=["Yes", "No"],
        state="readonly"
    )
    disability_box.pack()

    # Student question
    tk.Label(
        win,
        text="Are you a student?",
        bg=THEME_BG
    ).pack(pady=5)

    student_box = ttk.Combobox(
        win,
        values=["Yes", "No"],
        state="readonly"
    )
    student_box.pack()

    # Senior citizen question
    tk.Label(
        win,
        text="Are you a senior citizen?",
        bg=THEME_BG
    ).pack(pady=5)

    senior_box = ttk.Combobox(
        win,
        values=["Yes", "No"],
        state="readonly"
    )
    senior_box.pack()

    # Submit function
    def submit_details():
        disability = disability_box.get()
        student = student_box.get()
        senior = senior_box.get()

        if not disability or not student or not senior:
            result_label.config(
                text="Please answer all three questions."
            )
            return

        # Save all information for the next stage
        win.user_details = {
            "start": start,
            "end": end,
            "distance": distance,
            "disability": disability,
            "student": student,
            "senior": senior

        }
        win.destroy()
        if hasattr(win, "user_details"):
         open_fare_window(win.user_details)
        

        
        

    tk.Button(
        win,
        text="Submit",
        command=submit_details,
        bg=THEME_ACCENT,
        fg=THEME_ACCENT_FG
    ).pack(pady=15)

    result_label = tk.Label(
        win,
        text="",
        bg=THEME_BG,
        font=("Helvetica", 10)
    )
    result_label.pack()

    win.mainloop()



def open_fare_window(details):

    win = tk.Tk()
    win.title("Final Bus Fare")
    center_window(win, 520, 560)
    win.configure(bg=THEME_BG)

    # Retrieve information from previous popups
    start = details["start"]
    end = details["end"]
    distance = details["distance"]

    disability = details["disability"]
    student = details["student"]
    senior = details["senior"]

    # Calculate fare
    base_fare = calculate_base_fare(distance)

    discount, category = calculate_discount(
        disability, student, senior
    )

    discount_amount = base_fare * discount / 100

    total_cost = max(0, base_fare - discount_amount)

    # Heading
    tk.Label(
        win,
        text="YOUR FINAL BUS FARE",
        font=("Helvetica", 18, "bold"),
        bg=THEME_BG,
        fg=THEME_FG
    ).pack(pady=(25, 15))

    # Journey details
    tk.Label(
        win,
        text="JOURNEY DETAILS",
        font=("Helvetica", 12, "bold"),
        bg=THEME_BG
    ).pack(pady=5)

    tk.Label(
        win,
        text=f"From: {start}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"To: {end}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Distance: {distance / 1000:.2f} km",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    # Passenger information
    tk.Label(
        win,
        text="PASSENGER DETAILS",
        font=("Helvetica", 12, "bold"),
        bg=THEME_BG
    ).pack(pady=(15, 5))

    tk.Label(
        win,
        text=f"Person with disability: {disability}",
        bg=THEME_BG
    ).pack(pady=2)

    tk.Label(
        win,
        text=f"Student: {student}",
        bg=THEME_BG
    ).pack(pady=2)

    tk.Label(
        win,
        text=f"Senior citizen: {senior}",
        bg=THEME_BG
    ).pack(pady=2)

    # Fare calculation details
    tk.Label(
        win,
        text="FARE BREAKDOWN",
        font=("Helvetica", 12, "bold"),
        bg=THEME_BG
    ).pack(pady=(15, 5))

    tk.Label(
        win,
        text=f"Base fare: Rs. {base_fare:.2f}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Discount category: {category}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Discount: {discount}%",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Discount amount: Rs. {discount_amount:.2f}",
        font=("Helvetica", 11),
        bg=THEME_BG
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"TOTAL PAYABLE: Rs. {total_cost:.2f}",
        font=("Helvetica", 16, "bold"),
        bg=THEME_BG,
        fg=THEME_ACCENT
    ).pack(pady=20)

    tk.Button(
        win,
        text="Exit",
        command=win.destroy,
        bg=THEME_ACCENT,
        fg=THEME_ACCENT_FG
    ).pack(pady=5)

    win.mainloop()



if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()

    # this part runs after the first window has closed
    if hasattr(app, "distance"):
        open_result_window(app.start_choice, app.end_choice, app.distance)