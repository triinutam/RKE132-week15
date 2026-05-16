import tkinter as tk

#Akna loomine
root = tk.Tk()
root.title("Greeting")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)

#Tervituse funktsioon
def say_hello():
    greeting_lable.config(text="Hello, world!")

#Nime saamise funktsioon
def greet_user():
    name = name_input.get()

    greeting_lable.config(text=f"Hello, {name}!")

#Tekstirea loomine
greeting_lable = tk.Label(root, text="nothing to see here yet...")
greeting_lable.grid(row=0, column=0)

#Nupu loomine
hello_button = tk.Button(root, text="Click me!", command=say_hello)
hello_button.grid(row=1, column=0, pady=10)

#Tekstikasti loomine
name_input = tk.Entry(root, width=30)
name_input.grid(row=2, column=0, pady=10)

#Nupp, millega tekstivälja sisestus muudab tervitust
greet_button = tk.Button(root, text="Enter", command=greet_user)
greet_button.grid(row=3, column=0, pady=10)

root.mainloop()