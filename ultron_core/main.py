"""ULTRON Windows desktop and command-line entry point."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

from .assistant import respond
from .indexer import search_files


def launch_gui() -> None:
    root = tk.Tk()
    root.title("ULTRON — Offline Assistant")
    root.geometry("760x560")
    root.minsize(560, 420)

    header = tk.Label(root, text="ULTRON", font=("Segoe UI", 22, "bold"))
    header.pack(pady=(14, 2))
    tk.Label(root, text="Offline-first local assistant", fg="#555").pack()

    output = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=18, font=("Segoe UI", 10))
    output.pack(fill=tk.BOTH, expand=True, padx=14, pady=12)
    output.insert(tk.END, "ULTRON is ready. Type help to see available commands.\n")
    output.configure(state=tk.DISABLED)

    def write(text: str) -> None:
        output.configure(state=tk.NORMAL)
        output.insert(tk.END, text + "\n\n")
        output.see(tk.END)
        output.configure(state=tk.DISABLED)

    entry = tk.Entry(root, font=("Segoe UI", 11))
    entry.pack(fill=tk.X, padx=14, pady=(0, 8))

    def send(_event=None) -> None:
        value = entry.get().strip()
        if not value:
            return
        entry.delete(0, tk.END)
        write("You: " + value)
        write("ULTRON: " + respond(value))

    entry.bind("<Return>", send)
    tk.Button(root, text="Send", command=send).pack(pady=(0, 10))

    selected = {"folder": os.path.expanduser("~")}

    def choose_folder() -> None:
        folder = filedialog.askdirectory(title="Choose a folder to search")
        if folder:
            selected["folder"] = folder
            folder_label.configure(text=folder)

    controls = tk.Frame(root)
    controls.pack(fill=tk.X, padx=14, pady=8)
    tk.Button(controls, text="Choose search folder", command=choose_folder).pack(side=tk.LEFT)
    folder_label = tk.Label(controls, text=selected["folder"], anchor="w")
    folder_label.pack(side=tk.LEFT, padx=8, fill=tk.X, expand=True)

    def search() -> None:
        query = search_entry.get().strip()
        if not query:
            messagebox.showinfo("ULTRON", "Enter a word or phrase to search for.")
            return
        matches = search_files(selected["folder"], query)
        if not matches:
            write(f"No matches for {query!r}.")
        else:
            write("\n".join(f"{m['path']}:{m['line']} — {m['text']}" for m in matches))

    search_entry = tk.Entry(root, font=("Segoe UI", 10))
    search_entry.pack(fill=tk.X, padx=14, pady=(0, 6))
    tk.Button(root, text="Search local files", command=search).pack(pady=(0, 12))
    root.mainloop()


def main() -> None:
    parser = argparse.ArgumentParser(description="ULTRON offline assistant")
    parser.add_argument("--cli", action="store_true", help="run in command-line mode")
    args = parser.parse_args()
    if args.cli:
        print("ULTRON CLI — type 'exit' to quit")
        while True:
            try:
                line = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if line.casefold() in {"exit", "quit"}:
                break
            print(respond(line))
    else:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            raise SystemExit("A desktop display is required. Run with --cli for terminal mode.")
        launch_gui()


if __name__ == "__main__":
    main()
