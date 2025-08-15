import customtkinter as ctk
from tkinter import messagebox as msgbox, ttk, filedialog
import pandas as pd
import sys
import datetime

class ViewMain(ctk.CTk):
    def __init__(self,controller=None):
        super().__init__()
        
        self.controller = controller
        
        
        
    def _layoutConfig(self):
        self.protocol("WM_DELETE_WINDOW", lambda: sys.exit(0))
        
        self.title("Gerenciamento de Clientes")
        self.resizable(False, False)
        self.center()
        
        self.bind("<F1>", lambda event: self.new_user())
        self.bind("<F2>", lambda event: self.edit_user())
        self.bind("<F3>", lambda event: self.delete_user())
        
    def center(self):
        self.update_idletasks()
        width = 800
        height = 600
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def close(self):
        if msgbox.askokcancel("Sair", "Você tem certeza que deseja sair?"):
            self.destroy()
            sys.exit(0)
    
    def mainloop(self):
        self._layoutConfig()
        self.layout()
        super().mainloop()
    
    def layout(self):
        self._layoutConfig()
        self.tv_list()
        self.side_right()
        self.update_treeview(self.controller.get_all_clients())
    
    def side_right(self):
        self.frame_right = ctk.CTkFrame(self,fg_color="transparent",corner_radius=0)
        self.frame_right.pack(pady=5, padx=(0,5), fill="both", side='right')
        
        # self.inputs()
        self.buttons()
        self.show_details()
    
    def inputs(self):
        frame_entries = ctk.CTkFrame(self.frame_right, fg_color="transparent", corner_radius=0)
        frame_entries.pack(pady=10, padx=10, fill='x')
        
        self.name_entry = ctk.CTkEntry(frame_entries, placeholder_text="Nome")
        self.name_entry.pack(pady=5, padx=10, side='left')
        
        self.email_entry = ctk.CTkEntry(frame_entries, placeholder_text="Email")
        self.email_entry.pack(pady=5, padx=10, side='left')
        
    def buttons(self):
        frame_buttons = ctk.CTkFrame(self.frame_right, fg_color="transparent", corner_radius=0)
        frame_buttons.pack(pady=10, padx=5, fill='x')
        
        self.add_button = ctk.CTkButton(frame_buttons, text="Adicionar", command= self.new_user, width=80)
        self.add_button.grid(row=0, column=0, padx=5, pady=5)
        
        self.add_button = ctk.CTkButton(frame_buttons, text="Editar", command= self.edit_user, width=80)
        self.add_button.grid(row=0, column=1, padx=5, pady=5)
        
        self.add_button = ctk.CTkButton(frame_buttons, text="Deletar", command= self.delete_user, width=80)
        self.add_button.grid(row=0, column=2, padx=5, pady=5)
        
        self.add_button = ctk.CTkButton(frame_buttons, text="Importar", command= self.import_datas , width=80)
        self.add_button.grid(row=1, column=1, padx=5, pady=5)
    
    def show_details(self, client=None):
        if client is None:
            client = dict()
            
        self.frame_details = ctk.CTkFrame(self.frame_right, fg_color="transparent", border_color="#ccc",border_width=1,corner_radius=5)
        self.frame_details.pack(pady=5, padx=5, fill="both", expand=True)
        
        ctk.CTkLabel(self.frame_details, text="Detalhes do Cliente", font=("Arial", 16,'bold')).pack(pady=10, padx=10)
        
        f_name= ctk.CTkFrame(self.frame_details, fg_color="transparent", corner_radius=0)
        f_name.pack(pady=5, padx=10, fill='x')
        ctk.CTkLabel(f_name, text='Nome:',font=('Courier',12,'bold')).pack(pady=3, padx=5,side='left')
        self.lb_name = ctk.CTkLabel(f_name, text="", font=("Arial", 12))
        self.lb_name.pack(pady=5, padx=10,side='left')
        
        f_email = ctk.CTkFrame(self.frame_details, fg_color="transparent", corner_radius=0)
        f_email.pack(pady=5, padx=10, fill='x')
        ctk.CTkLabel(f_email, text='Email:',font=('Courier',12,'bold')).pack(pady=3, padx=5,side='left')
        self.lb_email = ctk.CTkLabel(f_email, text="", font=("Arial", 12))
        self.lb_email.pack(pady=5, padx=10,side='left')
        
        f_created_at = ctk.CTkFrame(self.frame_details, fg_color="transparent", corner_radius=0)
        f_created_at.pack(pady=5, padx=10, fill='x')
        ctk.CTkLabel(f_created_at, text='Criado em:',font=('Courier',12,'bold')).pack(pady=3, padx=5,side='left')
        self.lb_created_at = ctk.CTkLabel(f_created_at, text="", font=("Arial", 12))
        self.lb_created_at.pack(pady=5, padx=10,side='left')
        
        f_updated_at = ctk.CTkFrame(self.frame_details, fg_color="transparent", corner_radius=0)
        f_updated_at.pack(pady=5, padx=10, fill='x')
        ctk.CTkLabel(f_updated_at, text='Ult. Atuali.:',font=('Courier',12,'bold')).pack(pady=3, padx=5,side='left')
        self.lb_updated_at = ctk.CTkLabel(f_updated_at, text="", font=("Arial", 12))
        self.lb_updated_at.pack(pady=5, padx=10,side='left')
        
        # f_bottom = ctk.CTkFrame(self.frame_details, fg_color="transparent", corner_radius=0)
        # f_bottom.pack(pady=10, padx=10, side='bottom', fill='x')
        # ctk.CTkButton(f_bottom, text="Editar", command=lambda: self.show_message("Info", "Detalhes Salvos!"),width=100).pack(pady=10, padx=10)

    def tv_list(self):
        frame_list = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        frame_list.pack(pady=5, padx=5, side='left')
        
        self.tv = ttk.Treeview(frame_list, columns=("ID", "Nome", "Email"), show="headings", height=30)
        self.tv.heading("ID", text="ID")
        self.tv.heading("Nome", text="Nome")
        self.tv.heading("Email", text="Email")
        
        self.tv.column("ID", width=50, anchor="center")
        self.tv.column("Nome", width=200, anchor="center")
        self.tv.column("Email", width=200, anchor="center")
        
        self.tv.pack(pady=10, padx=10, fill="both", expand=True)
        # self.tv.bind("<Double-1>", self.get_to_details)
        self.tv.bind("<<TreeviewSelect>>", self.get_to_details)
    
    def get_to_details(self,event=None):
        client_id = self.get_selected_client()
        if client_id:
            client = self.controller.get_client_by_id(client_id)
            if client:
                self.update_details(client=client)
            else:
                msgbox.showerror("Erro", "Cliente não encontrado.")
        # else:
        #     self.show_message("Erro", "Nenhum cliente selecionado.")
    
    # def update_details(self, client):
    #     if client:
    #         self.lb_name.configure(text=client.name)
    #         self.lb_email.configure(text=client.email)
    #         # self.lb_created_at.configure(text=client.created_at.strftime("%H:%M:%S %d/%m/%Y"))
    #         # self.lb_updated_at.configure(text=client.updated_at.strftime("%H:%M:%S %d/%m/%Y"))
    #         self.lb_created_at.configure(text=client.created_at.strftime("%H:%M:%S %d/%m/%Y"))
    #         self.lb_updated_at.configure(text=client.updated_at.strftime("%H:%M:%S %d/%m/%Y"))
    #     else:
    #         self.show_message("Erro", "Detalhes não estão disponíveis.")        
    
    def update_details(self, client):
        if client:
            # converte as strings para datetime
            created_at_dt = datetime.datetime.fromisoformat(client.created_at) if isinstance(client.created_at, str) else client.created_at
            updated_at_dt = datetime.datetime.fromisoformat(client.updated_at) if isinstance(client.updated_at, str) else client.updated_at

            self.lb_name.configure(text=client.name)
            self.lb_email.configure(text=client.email)
            self.lb_created_at.configure(text=created_at_dt.strftime("%H:%M:%S %d/%m/%Y"))
            self.lb_updated_at.configure(text=updated_at_dt.strftime("%H:%M:%S %d/%m/%Y"))
        else:
            self.show_message("Erro", "Detalhes não estão disponíveis.")
    
    def update_treeview(self, data):
        for item in self.tv.get_children():
            self.tv.delete(item)
        for client in data:
            self.tv.insert("", "end", values=(client.id, client.name, client.email))
    
    def get_selected_client(self):
        selected_item = self.tv.selection()
        if selected_item:
            client_id = self.tv.item(selected_item, "values")[0]
            return int(client_id)
        return None
    
    def new_user(self):
        new_user_window = TL_NewUser(self, self.controller)
        new_user_window.grab_set()
        new_user_window.focus_set()
        new_user_window.wait_window()

    def delete_user(self,event=None):
        client_id = self.get_selected_client()
        if client_id:
            if msgbox.askyesno("Confirmar", "Você tem certeza que deseja deletar este cliente?"):
                if self.controller.delete_client(client_id):
                    self.update_treeview(self.controller.get_all_clients())
                    msgbox.showinfo("Sucesso", "Cliente deletado com sucesso!")
                else:
                    msgbox.showerror("Erro", "Erro ao deletar cliente.")
        else:
            msgbox.showwarning("Erro", "Nenhum cliente selecionado.")
    
    def edit_user(self, event=None):
        client = self.controller.get_client_by_id(self.get_selected_client())
        if not client:
            msgbox.showerror("Erro", "Nenhum cliente selecionado ou encontrado.")
            return
        edit_user_window = TL_EditUser(self, self.controller, client)
        edit_user_window.grab_set()
        edit_user_window.focus_set()
        edit_user_window.wait_window()
    
    def import_datas(self):
        import_data_window = TL_ImportData(self, self.controller)
        import_data_window.grab_set()
        import_data_window.focus_set()
        import_data_window.wait_window()
        
    
class TL_NewUser(ctk.CTkToplevel):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.title("Novo Cliente")
        self.geometry("400x300")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.center()
        
        self.label_name = ctk.CTkLabel(self, text="Nome:")
        self.label_name.pack(pady=10, padx=10)
        
        self.entry_name = ctk.CTkEntry(self)
        self.entry_name.pack(pady=5, padx=10)
        self.entry_name.bind("<Return>", self.add_client)
        
        self.label_email = ctk.CTkLabel(self, text="Email:")
        self.label_email.pack(pady=10, padx=10)
        
        self.entry_email = ctk.CTkEntry(self)
        self.entry_email.pack(pady=5, padx=10)
        self.entry_email.bind("<Return>", self.add_client)
        
        
        self.button_add = ctk.CTkButton(self, text="Adicionar", command=self.add_client)
        self.button_add.pack(pady=20, padx=10)
        self.button_add.bind("<Return>", self.add_client)
    
    def add_client(self,event=None):
        name = self.entry_name.get()
        email = self.entry_email.get()
        
        if name and email:
            client = self.controller.add_client(name, email)
            if client:
                self.controller.update_treeview(self.controller.get_all_clients())
                msgbox.showinfo("Sucesso", "Cliente adicionado com sucesso!")
                self.destroy()
            else:
                msgbox.showerror("Erro", "Erro ao adicionar cliente.")
        else:
            msgbox.showwarning("Erro", "Por favor, preencha todos os campos.")
    
    def close(self):
        self.destroy()
        self.controller.view_main.focus_set()
        
    def center(self):
        self.update_idletasks()
        width = 400
        height = 300
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
        
class TL_EditUser(ctk.CTkToplevel):
    def __init__(self, parent, controller, client):
        super().__init__(parent)
        self.controller = controller
        self.client = client
        self.title("Editar Cliente")
        self.geometry("400x300")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.center()
        
        self.label_name = ctk.CTkLabel(self, text="Nome:")
        self.label_name.pack(pady=10, padx=10)
        
        self.entry_name = ctk.CTkEntry(self, textvariable=ctk.StringVar(value=self.client.name))
        self.entry_name.pack(pady=5, padx=10)
        
        self.label_email = ctk.CTkLabel(self, text="Email:")
        self.label_email.pack(pady=10, padx=10)
        
        self.entry_email = ctk.CTkEntry(self, textvariable=ctk.StringVar(value=self.client.email))
        self.entry_email.pack(pady=5, padx=10)
        
        self.button_save = ctk.CTkButton(self, text="Salvar", command=self.save_client)
        self.button_save.pack(pady=20, padx=10)
    
    def save_client(self):
        name = self.entry_name.get()
        email = self.entry_email.get()
        
        if name and email:
            updated_client = self.controller.update_client(self.client.id, name, email)
            if updated_client:
                self.controller.update_treeview(self.controller.get_all_clients())
                msgbox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
                self.destroy()
            else:
                msgbox.showerror("Erro", "Erro ao atualizar cliente.")
        else:
            msgbox.showwarning("Erro", "Por favor, preencha todos os campos.")
    
    def close(self):
        self.destroy()
        self.controller.view_main.focus_set()
    
    def center(self):
        self.update_idletasks()
        width = 400
        height = 300
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

class TL_ImportData(ctk.CTkToplevel):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.title("Importar Dados")
        # self.geometry("400x300")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.center()
        
        self.grid_columnconfigure((0, 1), weight=1)  # Colunas 0 e 1 vão expandir igualmente
        # self.grid_rowconfigure(0, weight=1)
        # self.grid_rowconfigure(1, weight=1)

        
        # ctk.CTkLabel(self, text="Importar dados de clientes").grid(row=0, column=0, padx=10, pady=10,columnspan=2)
        url_dir = ctk.StringVar()
        self.entry_url = ctk.CTkEntry(self, textvariable=url_dir, placeholder_text="URL ou caminho do arquivo",width=250)
        self.entry_url.grid(row=0, column=0, padx=10, pady=10)
        self.button_import = ctk.CTkButton(self, text="Selecionar", command=self.select_file,width=100)
        self.button_import.grid(row=0, column=1, padx=10, pady=10)
        
        
        ctk.CTkButton(self, text="Importar", command=self.import_data, width=100).grid(row=1, column=0, padx=10, pady=10,columnspan=2)
        
    def close(self):
        self.destroy()
        self.controller.view_main.focus_set()
        
    def center(self):
        self.update_idletasks()
        width = 400
        height = 100
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def select_file(self,event=None):
        file_path = filedialog.askopenfilename(
            title="Selecione um arquivo",
            filetypes=[("Planilhas e CSV", "*.csv *.xls *.xlsx"), ("Todos os arquivos", "*.*")]
        )

        if file_path:
            self.entry_url.delete(0, 'end')
            self.entry_url.insert(0, file_path)


    def import_data(self, event=None):
        file_path = self.entry_url.get()
        if not file_path:
            msgbox.showwarning("Aviso", "Por favor, selecione um arquivo para importar.")
            return
    
        try:
            # Detecta o tipo do arquivo
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith(('.xls', '.xlsx')):
                df = pd.read_excel(file_path)
            else:
                msgbox.showerror("Erro", "Formato de arquivo não suportado. Use .csv, .xls ou .xlsx.")
                return

            # Normaliza os nomes das colunas para minúsculas
            df.columns = [col.lower().strip() for col in df.columns]

            # Verifica se as colunas necessárias existem
            if 'name' not in df.columns or 'email' not in df.columns:
                msgbox.showerror("Erro", "O arquivo deve conter as colunas 'name' e 'email'.")
                return

            # Remove registros com nome ou e-mail vazios
            df = df.dropna(subset=['name', 'email'])

            # Exibe os dados importados no terminal (opcional)
            # print(df[['name', 'email']].head())

            # Loop para processar os dados (ajuste conforme necessário)
            for _, row in df.iterrows():
                name = row['name']
                email = row['email']
                print(name, email)
                if name and email:
                    self.controller.add_client(name, email)

            # Atualiza a interface se necessário
            self.controller.update_treeview(self.controller.get_all_clients())

            msgbox.showinfo("Sucesso", "Dados importados com sucesso!")
            self.destroy()

        except Exception as e:
            msgbox.showerror("Erro", f"Erro ao importar dados: {e}")


