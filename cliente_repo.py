# from database import SessionLocal
# from client import Client

# class ClientRepository:
#     def __init__(self):
#         self.db = SessionLocal()

#     def add_client(self, client: Client):
#         self.db.add(client)
#         self.db.commit()
#         self.db.refresh(client)
#         return client

#     def get_client(self, client_id: int):
#         return self.db.query(Client).filter(Client.id == client_id).first()

#     def update_client(self, client: Client):
#         result = self.get_client(client.id)
#         if result:
#             result.name = client.name
#             result.email = client.email
#             result.updated_at = client.updated_at
#             self.db.commit()
#             self.db.refresh(result)
#             return result
#         return None

#     def delete_client(self, client_id: int):
#         client = self.get_client(client_id)
#         if client:
#             self.db.delete(client)
#             self.db.commit()
#             return True
#         return False

#     def close(self):
#         self.db.close()



from database import get_connection
from client import Client
import datetime

class ClientRepository:
    def __init__(self):
        self.conn = get_connection()
    
    def add_client(self, client: Client):
        cursor = self.conn.cursor()
        now = datetime.datetime.now().isoformat()
        cursor.execute("""
            INSERT INTO clients (name, email, created_at, updated_at) 
            VALUES (?, ?, ?, ?)
        """, (client.name, client.email, now, now))
        self.conn.commit()
        client.id = cursor.lastrowid
        client.created_at = now
        client.updated_at = now
        return client
    
    def get_client(self, client_id: int):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clients WHERE id = ?", (client_id,))
        row = cursor.fetchone()
        if row:
            return Client(id=row["id"], name=row["name"], email=row["email"], created_at=row["created_at"], updated_at=row["updated_at"])
        return None
    
    def get_all_clients(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clients")
        rows = cursor.fetchall()
        return [Client(id=row["id"], name=row["name"], email=row["email"], created_at=row["created_at"], updated_at=row["updated_at"]) for row in rows]
    
    def update_client(self, client: Client):
        cursor = self.conn.cursor()
        now = datetime.datetime.now().isoformat()
        cursor.execute("""
            UPDATE clients
            SET name = ?, email = ?, updated_at = ?
            WHERE id = ?
        """, (client.name, client.email, now, client.id))
        self.conn.commit()
        client.updated_at = now
        return client
    
    def delete_client(self, client_id: int):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM clients WHERE id = ?", (client_id,))
        self.conn.commit()
        return cursor.rowcount > 0  # True se deletou algo
    
    def close(self):
        self.conn.close()
