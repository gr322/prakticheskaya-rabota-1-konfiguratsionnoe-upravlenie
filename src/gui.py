import tkinter as tk
from tkinter.scrolledtext import ScrolledText


class Terminal:
    def __init__(self, root, shell, name):
        self.root = root
        self.shell = shell
        root.title(f"UNIX · {name}")
        root.geometry("820x500")
        root.minsize(480, 300)
        root.configure(bg="#101820")
        font = ("TkFixedFont", 14)
        self.log = ScrolledText(
            root, wrap="char", state="disabled", font=font, borderwidth=0,
            bg="#101820", fg="#edf4f8", padx=14, pady=12, height=1,
        )
        self.log.tag_configure("error", foreground="#ff988b")
        self.log.tag_configure("input", foreground="#72dfbe")
        bar = tk.Frame(root, bg="#203040", padx=12, pady=10)
        bar.pack(side="bottom", fill="x")
        self.log.pack(fill="both", expand=True)
        self.prompt = tk.StringVar(value=self.prefix())
        tk.Label(bar, textvariable=self.prompt, fg="#72dfbe",
                 bg=bar["bg"], font=font).pack(side="left")
        self.entry = tk.Entry(
            bar, font=font, bg=bar["bg"], fg="white", insertbackground="white",
            relief="flat", highlightthickness=0,
        )
        self.entry.pack(fill="x", expand=True)
        self.entry.bind("<Return>", self.submit)
        self.entry.focus_set()

    def prefix(self):
        path = self.shell.cwd
        if len(path) > 30:
            path = "…" + path[-27:]
        return f"{path} $ "

    def write(self, text, tag="output"):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n", tag)
        self.log.configure(state="disabled")
        self.log.see("end")

    def submit(self, event=None):
        line = self.entry.get()
        self.entry.delete(0, "end")
        self.write(self.prefix() + line, "input")
        try:
            result = self.shell.execute(line)
            if result:
                self.write(result)
            self.prompt.set(self.prefix())
            if self.shell.closed:
                self.root.destroy()
        except ValueError as error:
            self.write(str(error), "error")
