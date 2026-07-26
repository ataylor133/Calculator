import tkinter as tk
from calculator_logic import perform_calculation


# =========================
# COLORS
# =========================

BACKGROUND_COLOR = "#1B263D"

INPUT_BG = "#1B263D"
INPUT_BORDER = "#46526A"

INPUT_TEXT_COLOR = "#FFFFFF"
PLACEHOLDER_COLOR = "#D9DFEA"

BUTTON_BLUE = "#5F8EF7"
BUTTON_BLUE_HOVER = "#4E7CE5"

BUTTON_GRAY = "#7A859B"
BUTTON_GRAY_HOVER = "#68748A"

BUTTON_RED = "#F05B57"
BUTTON_RED_HOVER = "#DF4A46"

RESULT_BG = "#E9EBF1"
RESULT_TEXT = "#293040"


# =========================
# BUTTON CLASS
# =========================

class ColorButton(tk.Frame):

    def __init__(
        self,
        parent,
        text,
        bg_color,
        hover_color,
        command,
        width=110,
        height=45,
        font=("Segoe UI", 16)
    ):
        super().__init__(
            parent,
            bg=bg_color,
            width=width,
            height=height,
            cursor="hand2"
        )

        self.bg_color = bg_color
        self.hover_color = hover_color
        self.command = command

        self.pack_propagate(False)
        self.grid_propagate(False)

        self.label = tk.Label(
            self,
            text=text,
            bg=bg_color,
            fg="white",
            font=font
        )
        self.label.pack(fill="both", expand=True)

        for widget in (self, self.label):
            widget.bind("<Enter>", self.on_enter)
            widget.bind("<Leave>", self.on_leave)
            widget.bind("<Button-1>", self.on_click)

    def on_enter(self, e):
        self.config(bg=self.hover_color)
        self.label.config(bg=self.hover_color)

    def on_leave(self, e):
        self.config(bg=self.bg_color)
        self.label.config(bg=self.bg_color)

    def on_click(self, e):
        self.command()


# =========================
# GUI
# =========================

class CalculatorGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("340x540")
        self.root.resizable(False, False)
        self.root.configure(bg="#0F172A")

        self.build_ui()

    # =========================
    # PLACEHOLDERS
    # =========================

    def setup_placeholder(self, entry, placeholder):
        entry.placeholder = placeholder
        entry.is_placeholder = True

        def set_placeholder():
            entry.delete(0, tk.END)
            entry.insert(0, placeholder)
            entry.config(fg=PLACEHOLDER_COLOR)
            entry.is_placeholder = True

        def clear_placeholder():
            entry.delete(0, tk.END)
            entry.config(fg=INPUT_TEXT_COLOR)
            entry.is_placeholder = False

        def focus_in(e):
            if entry.is_placeholder:
                clear_placeholder()

        def focus_out(e):
            if not entry.get().strip():
                set_placeholder()

        entry.bind("<FocusIn>", focus_in)
        entry.bind("<FocusOut>", focus_out)

        set_placeholder()

    def restore_placeholder(self, entry):
        entry.delete(0, tk.END)
        entry.insert(0, entry.placeholder)
        entry.config(fg=PLACEHOLDER_COLOR)
        entry.is_placeholder = True

    def get_entry_value(self, entry):
        if entry.is_placeholder:
            return ""
        return entry.get()

    # =========================
    # NUMBER FORMATTING
    # =========================

    def format_number(self, value):
        # Show whole numbers without .0
        if isinstance(value, float) and value.is_integer():
            return str(int(value))
        return str(value)

    # =========================
    # UI
    # =========================

    def build_ui(self):

        PAD = 20

        card = tk.Frame(
            self.root,
            bg=BACKGROUND_COLOR,
            width=300,
            height=540
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        # TITLE
        tk.Label(
            card,
            text="Calculator",
            bg=BACKGROUND_COLOR,
            fg="white",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(14, 10))

        # ENTRY BUILDER
        def make_entry(text):

            frame = tk.Frame(
                card,
                bg=INPUT_BORDER,
                height=42
            )
            frame.pack_propagate(False)

            entry = tk.Entry(
                frame,
                justify="center",
                font=("Segoe UI", 16),
                bg=INPUT_BG,
                fg=INPUT_TEXT_COLOR,
                relief="flat",
                bd=0
            )

            entry.pack(fill="both", expand=True, padx=2, pady=2)
            self.setup_placeholder(entry, text)

            return frame, entry

        # INPUTS
        f_frame, self.first_entry = make_entry("Enter first number")
        f_frame.pack(fill="x", padx=PAD, pady=(6, 8))

        s_frame, self.second_entry = make_entry("Enter second number")
        s_frame.pack(fill="x", padx=PAD, pady=(0, 10))

        # ROW BUILDER
        def row():
            r = tk.Frame(card, bg=BACKGROUND_COLOR)
            r.pack(fill="x", padx=PAD)
            r.grid_columnconfigure(0, weight=1)
            r.grid_columnconfigure(1, weight=1)
            return r

        # ROW 1
        r1 = row()

        ColorButton(r1, "Add", BUTTON_BLUE, BUTTON_BLUE_HOVER,
                    lambda: self.calculate("add")).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ColorButton(r1, "Subtract", BUTTON_BLUE, BUTTON_BLUE_HOVER,
                    lambda: self.calculate("subtract")).grid(row=0, column=1, sticky="ew", padx=(6, 0))

        r1.pack_configure(pady=(0, 8))

        # ROW 2
        r2 = row()

        ColorButton(r2, "Multiply", BUTTON_BLUE, BUTTON_BLUE_HOVER,
                    lambda: self.calculate("multiply")).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ColorButton(r2, "Divide", BUTTON_BLUE, BUTTON_BLUE_HOVER,
                    lambda: self.calculate("divide")).grid(row=0, column=1, sticky="ew", padx=(6, 0))

        r2.pack_configure(pady=(0, 10))

        # RESULT
        result = tk.Frame(card, bg=RESULT_BG, height=42)
        result.pack(fill="x", padx=PAD, pady=(0, 10))
        result.pack_propagate(False)

        self.result_label = tk.Label(
            result,
            text="Result will appear here",
            bg=RESULT_BG,
            fg=RESULT_TEXT,
            font=("Segoe UI", 16)
        )
        self.result_label.pack(fill="both", expand=True)

        # ROW 3
        r3 = row()

        ColorButton(r3, "Clear", BUTTON_GRAY, BUTTON_GRAY_HOVER,
                    self.clear_result).grid(row=0, column=0, sticky="ew", padx=(0, 6))

        ColorButton(r3, "Clear Entry", BUTTON_GRAY, BUTTON_GRAY_HOVER,
                    self.clear_entries).grid(row=0, column=1, sticky="ew", padx=(6, 0))

        r3.pack_configure(pady=(0, 10))

        # FOOTER
        footer = tk.Frame(card, bg=BACKGROUND_COLOR)
        footer.pack(fill="x", pady=(6, 6))

        ColorButton(
            footer,
            "Reset",
            BUTTON_RED,
            BUTTON_RED_HOVER,
            self.reset,
            width=140,
            height=45,
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(6, 6))

    # =========================
    # LOGIC
    # =========================

    def calculate(self, op):
        a = self.get_entry_value(self.first_entry)
        b = self.get_entry_value(self.second_entry)

        result = perform_calculation(a, b, op)

        if result.success:
            self.result_label.config(text=self.format_number(result.value))
        else:
            self.result_label.config(text=result.error_message)

    def clear_result(self):
        self.result_label.config(text="Result will appear here")

    def clear_entries(self):
        self.restore_placeholder(self.first_entry)
        self.restore_placeholder(self.second_entry)

    def reset(self):
        self.clear_entries()
        self.result_label.config(text="Result will appear here")


# =========================
# MAIN
# =========================

if __name__ == "__main__":
    root = tk.Tk()
    CalculatorGUI(root)
    root.mainloop()