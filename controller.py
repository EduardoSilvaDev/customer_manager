from service import Service
from view_main import ViewMain
from view_clients import ViewClients

class Controller:
    def __init__(self):
        self.service = Service()
        self.view_main = ViewMain(self)
        # self.viewclients = ViewClients(self)
        
    def add_client(self, name: str, email: str):
        return self.service.add_client(name, email)

    def get_client_by_id(self, client_id: int):
        return self.service.getById(client_id)

    def get_all_clients(self):
        return self.service.getAll()

    def update_client(self, client_id: int, name: str, email: str):
        return self.service.update_client(client_id, name, email)

    def delete_client(self, client_id: int):
        return self.service.delete_client(client_id)
    
    def run(self):
        self.view_main.mainloop()

    def update_treeview(self, clients):
        self.view_main.update_treeview(clients)