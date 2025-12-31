from llama_index import SimpleWebPageReader, VectorStoreIndex, SimpleDirectoryReader ,download_loader
from django.contrib.auth.models import User
from singleton_decorator import singleton
from . import models
from llama_index import SimpleDirectoryReader
from llama_index.node_parser import SimpleNodeParser
import psycopg2
from llama_index.indices.vector_store import VectorStoreIndex
from llama_index.vector_stores import PGVectorStore
from sqlalchemy import make_url
@singleton
class EngineSessionHandler:
  def __init__(self):
   
    self.engineSession ={}
    users = User.objects.all()
    
    connection_string = "postgresql://postgres:aziz@localhost:5432"
    db_name = "vector_db"
    conn = psycopg2.connect(connection_string)
    conn.autocommit = True
    
    url = make_url(connection_string)

    vector_store = PGVectorStore.from_params(
      database=db_name,
      host=url.host,
      password=url.password,
      port=url.port,
      user=url.username,
      table_name="product",
      embed_dim=384, 
)
    index = VectorStoreIndex.from_vector_store(vector_store=vector_store)
    query_engine = index.as_query_engine()
    for user in users : 
      self.engineSession[user.pk]=query_engine
     
  def query(self,pk, Prompt):
    return  self.engineSession[pk].query(Prompt)  
      
