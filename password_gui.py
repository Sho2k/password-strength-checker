"""Tkinter GUI for the Password Strength Checker.

Features: live strength bar, show/hide toggle, tips, entropy,
random password and passphrase generators, copy to clipboard.
The password is only kept in memory and is never saved or sent anywhere.

Run:
    python password_gui.py
"""

import tkinter as tk
from tkinter import messagebox, ttk

from passphrase_generator import generate_passphrase
from password_checker import check_password, load_common_passwords
from password_generator import generate_password

RATING_COLORS = {
    "Very Weak": "#d9534f",
    "Weak": "#f0803c",
    "Fair": "#e6b800",
    "Strong": "#5cb85c",
    "Very Strong": "#2e8b57",
}


def bar_value(score: int) -> int:
    """Keep the progress bar value between 0 and 100."""
    return max(0, min(100, score))


def style_name(rating: str) -> str:
    """Name of the ttk progress bar style used for a rating."""
    return rating.replace(" ", "") + ".Horizontal.TProgressbar"


class PasswordApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Password Strength Checker")
        root.resizable(False, False)

        self.common = load_common_passwords()
        self.password = tk.StringVar()
        self.show = tk.BooleanVar(value=False)
        self.length = tk.IntVar(value=16)

        self._setup_styles()
        self._build_widgets()

        self.password.trace_add("write", self.update_result)
        self.update_result()

    def _setup_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")  # "clam" lets us colour the progress bar
        for rating, color in RATING_COLORS.items():
            style.configure(style_name(rating), background=color, troughcolor="#e5e5e5")

    def _build_widgets(self) -> None:
        frame = ttk.Frame(self.root, padding=16)
        frame.grid()

        ttk.Label(frame, text="Enter a password to test:", font=("Segoe UI", 11, "bold")).grid(
            row=0, column=0, columnspan=3, sticky="w")

        self.entry = ttk.Entry(frame, textvariable=self.password, show="•", width=42)
        self.entry.grid(row=1, column=0, columnspan=3, pady=(6, 2), sticky="we")
        self.entry.focus()

        ttk.Checkbutton(frame, text="Show password", variable=self.show,
                        command=self.toggle_show).grid(row=2, column=0, sticky="w")
        ttk.Button(frame, text="Copy", command=self.copy_password).grid(row=2, column=2, sticky="e")

        self.bar = ttk.Progressbar(frame, length=380, maximum=100)
        self.bar.grid(row=3, column=0, columnspan=3, pady=(12, 4))

        self.rating_label = ttk.Label(frame, font=("Segoe UI", 12, "bold"))
        self.rating_label.grid(row=4, column=0, columnspan=3, sticky="w")

        self.entropy_label = ttk.Label(frame)
        self.entropy_label.grid(row=5, column=0, columnspan=3, sticky="w")

        self.tips_label = ttk.Label(frame, wraplength=380, justify="left")
        self.tips_label.grid(row=6, column=0, columnspan=3, sticky="w", pady=(8, 8))

        ttk.Separator(frame).grid(row=7, column=0, columnspan=3, sticky="we", pady=6)

        ttk.Label(frame, text="Generate:", font=("Segoe UI", 10, "bold")).grid(row=8, column=0, sticky="w")
        ttk.Label(frame, text="Length").grid(row=9, column=0, sticky="w")
        ttk.Spinbox(frame, from_=8, to=64, textvariable=self.length, width=5).grid(
            row=9, column=0, padx=(55, 0), sticky="w")
        ttk.Button(frame, text="Random password", command=self.make_password).grid(
            row=9, column=1, padx=6)
        ttk.Button(frame, text="Passphrase", command=self.make_passphrase).grid(row=9, column=2)

        self.status = ttk.Label(frame, foreground="#2e8b57")
        self.status.grid(row=10, column=0, columnspan=3, sticky="w", pady=(8, 0))

    # ---------- actions ----------
    def toggle_show(self) -> None:
        self.entry.config(show="" if self.show.get() else "•")

    def update_result(self, *_args) -> None:
        pw = self.password.get()
        if not pw:
            self.bar["value"] = 0
            self.rating_label.config(text="Type a password to see its strength")
            self.entropy_label.config(text="")
            self.tips_label.config(text="")
            return
        result = check_password(pw, self.common)
        self.bar.config(style=style_name(result["rating"]))
        self.bar["value"] = bar_value(result["score"])
        self.rating_label.config(text=f"{result['rating']}  ({result['score']}/100)")
        self.entropy_label.config(text=f"Entropy: ~{result['entropy_bits']} bits")
        self.tips_label.config(text="\n".join(f"• {tip}" for tip in result["feedback"]))

    def _fill(self, text: str) -> None:
        self.password.set(text)
        self.show.set(True)  # show generated text so the user can read it
        self.toggle_show()

    def make_password(self) -> None:
        try:
            length = self.length.get()
            self._fill(generate_password(length))
            self.status.config(text="")
        except (tk.TclError, ValueError):
            messagebox.showerror("Invalid length", "Enter a length between 8 and 64.")

    def make_passphrase(self) -> None:
        try:
            self._fill(generate_passphrase(5))
            self.status.config(text="")
        except (ValueError, FileNotFoundError) as err:
            messagebox.showerror("Passphrase error", str(err))

    def copy_password(self) -> None:
        pw = self.password.get()
        if not pw:
            self.status.config(text="Nothing to copy.", foreground="#d9534f")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        self.status.config(text="Copied to clipboard.", foreground="#2e8b57")
        self.root.after(3000, lambda: self.status.config(text=""))


def main() -> None:
    root = tk.Tk()
    PasswordApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
