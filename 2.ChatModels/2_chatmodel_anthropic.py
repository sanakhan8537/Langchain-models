#lecture 3
#.........anthropic is also a paid service like openai by going to console.anthropic.com recharge for 5 dollars 
#same like openai create a secrey key copy it and save it in .env but anyways as we have openai rechrged so simply understand this only
#same code as openai
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model=ChatAnthropic(model='claude-3-5-sonnet-20241022')

result=model.invoke("What is the capital of India")

print(result.content)
#python 2.ChatModels/2_chatmodel_anthropic.py in terminal comes The capital of India is New Delhi.
#as we have not recharge anthropic bas simply understand it 

#..........................lecture 4 in chatmodels/3_chatmodel_google.py