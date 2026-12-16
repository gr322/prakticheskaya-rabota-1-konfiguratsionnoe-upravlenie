import tkinter as tk

from .gui import Terminal
from .shell import Shell


def main():
    root = tk.Tk()
    Terminal(root, Shell(), "demo.csv")
    root.mainloop()


if __name__ == "__main__":
    main()
