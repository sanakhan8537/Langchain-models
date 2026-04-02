#lecture 7
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding=OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)#from https://developers.openai.com/api/docs/guides/embeddings copied one of the model
#jitna vector o/p chah re usme kitna dimension chahiye usko set krta h dimension chota vector less cost

result=embedding.embed_query("Delhi is the capital of India")#ye query jaegi embedding model k pass waha processing hogi
#ek vector generate hoga of 32 dimension aur wapas aaega in result 

print(str(result)) #result in string format 
#comes vector at python 3.EmbeddingModels/1_embedding_openai_query.py

#............................lecture 8 in embedding_openai_docs.py