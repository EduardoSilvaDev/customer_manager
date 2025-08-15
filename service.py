# from cliente_repo import ClientRepository
# from client import Client

# class Service:
#     def __init__(self):
#         self.cliente_repo = ClientRepository()

#     def add_client(self, name: str, email: str):
#         client = Client(name=name, email=email)
#         return self.cliente_repo.add_client(client)
    
#     def getById(self, client_id: int):
#         return self.cliente_repo.get_client(client_id)
#     def getAll(self):
#         return self.cliente_repo.db.query(Client).all()
    
#     def update_client(self, client_id: int, name: str, email: str):
#         client = self.cliente_repo.get_client(client_id)
#         if client:
#             client.name = name
#             client.email = email
#             return self.cliente_repo.update_client(client)
#         return None

#     def delete_client(self, client_id: int):
#         return self.cliente_repo.delete_client(client_id)



from cliente_repo import ClientRepository
from client import Client

class Service:
    def __init__(self):
        self.cliente_repo = ClientRepository()

    def add_client(self, name: str, email: str):
        client = Client(name=name, email=email)
        return self.cliente_repo.add_client(client)
    
    def getById(self, client_id: int):
        return self.cliente_repo.get_client(client_id)
    
    def getAll(self):
        return self.cliente_repo.get_all_clients()
    
    def update_client(self, client_id: int, name: str, email: str):
        client = self.cliente_repo.get_client(client_id)
        if client:
            client.name = name
            client.email = email
            return self.cliente_repo.update_client(client)
        return None

    def delete_client(self, client_id: int):
        return self.cliente_repo.delete_client(client_id)

