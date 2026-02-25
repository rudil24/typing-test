import tkinter as tk
from app import App
import theme


def main():
    root = tk.Tk()
    root.title("Typing Speed Trainer")
    root.resizable(False, False)
    theme.apply(root)
    app = App(root)
    app.pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
