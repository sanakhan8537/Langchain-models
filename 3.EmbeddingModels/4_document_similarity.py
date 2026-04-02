#lecture 10
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding=OpenAIEmbeddings(model='text-embedding-3-large',dimensions=300)

documents= [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God  of Cricket, holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = 'Tell me about virat kohli' #user's query

docs_embeddings = embedding.embed_documents(documents)#comes vector of documents in 2d list
query_embedding = embedding.embed_query(query) #comes vector of query

scores=cosine_similarity([query_embedding], docs_embeddings)[0] #both should be in 2d list for CS
#now we are using cosine similarity function to find similairty between query and documents

index,score=(sorted(list(enumerate(scores)),key=lambda x:x[1])[-1])

print(query)
print(documents[index])
print("similairty score is:", score)
#comes Tell me about virat kohli
#Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.
#similairty score is: 0.6712318751766926 