#lecture 9
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')#same copied as in lecture 5
#jaise waha repo id edhar direct model naam de diya 

text = "Delhi is the capital of India"
#2. documents =[....................] teen statements de do andar jaise lecture 8 me diya for multiple document embedding 

vector = embedding.embed_query(text)
#2. vector = embedding.embed_documents(documents)
#comes multiple vector in case of 2. where comes in 2D list sam as lecture 8

print(str(vector))
#now in terminal first install= pip install sentence-transformers then run python 3.EmbeddingModels/3_embedding_hf_local.py
#comes vector in terminal of 384 dimension because this model is trained to give 384 dimension vector 

#in copy let lecture 0 in copy
#then lecture 10 in 4_documeny_similarty....