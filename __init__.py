# service.py (no início do arquivo)
from database import Base, engine
from client import Client

# cria a tabela se não existir
Base.metadata.create_all(bind=engine)
