#lecture 8
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding=OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)

documents=[
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France"
    #now inn teeno statement ke upar sath me processing krni h aur teeno ka vector generate krna h 
]

result=embedding.embed_documents(documents)#used embed_documents it has capibility to process multiple documents at a time
#and generate vector for all 

print(str(result))
#comes in kind of 2D list hai jisme 3 list h har list ek document ka EV hai 

#...................................lecture 9 in 3_embedding_hf_local.py