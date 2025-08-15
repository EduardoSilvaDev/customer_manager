# from sqlalchemy import Column, Integer, String, DateTime
# from database import Base
# import datetime

# class Client(Base):
#     __tablename__ = "clients"

#     id = Column(Integer, primary_key=True, autoincrement=True, index=True)
#     name = Column(String, index=True)
#     email = Column(String, unique=True, index=True)
#     created_at = Column(DateTime, default=datetime.datetime.now())  # automatic creation time
#     updated_at = Column(DateTime, default=datetime.datetime.now(), onupdate=datetime.datetime.now())  # automatic update time
    
#     def __repr__(self):
#         return f"<Client(name={self.name}, email={self.email}, created_at={self.created_at}, updated_at={self.updated_at})>"

#     def __str__(self):
#         return f"<Client(name={self.name}, email={self.email})>"


import datetime

class Client:
    def __init__(self, id=None, name=None, email=None, created_at=None, updated_at=None):
        self.id = id
        self.name = name
        self.email = email
        self.created_at = created_at or datetime.datetime.now()
        self.updated_at = updated_at or datetime.datetime.now()

    def __repr__(self):
        return f"<Client(name={self.name}, email={self.email}, created_at={self.created_at}, updated_at={self.updated_at})>"
