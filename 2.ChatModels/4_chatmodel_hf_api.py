#lecture 5
#https://huggingface.co/settings/tokens HF pe sign up krke iss link pe token generate krke .env m paste 
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint 
#we use this to use api of HF
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", #in repo id you have to tell which model you want to use 
    #from https://huggingface.co/models we have search for model text-genration TinyLlama..... for task text genration
    task="text-generation" , 
    provider="hf-inference"
)

model = ChatHuggingFace(llm=llm)

result=model.invoke("What is the capital of India")

print(result.content)

#python 2.ChatModels/4_chatmodel_hf_api.py in terminal comes New Delhi..............so on 
#remember this model is on huggingface server and we talking to the model with the api we didn't installed hf 

#..................................lecture 6 in 5_chatmodel_hf_local.py