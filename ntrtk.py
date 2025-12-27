



import tkinter as tk

window = tk.Tk()

window.title("Tkinter Sample Window")

window.geometry("300x300")

greeting = tk.Label(window, text="Hey User", fg="white", bg="black")

greeting.pack()

button = tk.Button(window, text="Click Me", fg="black", bg="white")

button.pack()

entry = tk.Entry(window, fg="yellow", bg="blue", width=30)

entry.pack()

frame = tk.Frame(window, relief=tk.RAISED, borderwidth=5)

frame.pack(pady=10)

label = tk.Label(frame, text="Sample Frame")

label.pack()

textbox = tk.Text(window, fg="green", bg="yellow", height=5, width=30)

textbox.pack()

window.mainloop()