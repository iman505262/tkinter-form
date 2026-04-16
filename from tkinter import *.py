from tkinter import *
from tkinter import messagebox

# function when button is clicked
def submit_form():
    name = name_entry.get()
    service = service_entry.get()
    phone = phone_entry.get()

    if name == "" or service == "" or phone == "":
        messagebox.showwarning("Error", "Please fill out all fields")
    else:
        messagebox.showinfo("Success", "Appointment Booked!")
        name_entry.delete(0, END)
        service_entry.delete(0, END)
        phone_entry.delete(0, END)

# window
root = Tk()
root.title("Blissful Nails Booking Form")
root.geometry("300x250")

# labels + inputs
Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Service (Nails/Spa)").pack()
service_entry = Entry(root)
service_entry.pack()

Label(root, text="Phone Number").pack()
phone_entry = Entry(root)
phone_entry.pack()

# button
Button(root, text="Book Appointment", command=submit_form).pack(pady=10)

root.mainloop()