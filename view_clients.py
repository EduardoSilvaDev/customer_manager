import customtkinter as ctk
from tkinter import messagebox

class ViewClients(ctk.CTkToplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("View Clients")
        self.geometry("400x300")
        
        self.label = ctk.CTkLabel(self, text="view clients")
        self.label.pack(pady=20)


    def show_error(self, message):
        messagebox.showerror("Error", message)