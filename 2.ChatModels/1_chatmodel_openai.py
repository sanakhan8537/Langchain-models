#lecture 2
from langchain_openai import ChatOpenAI
#openai inheriet from base openai whereas chatopenai inheriet from base chatopenai(mother class) it is advanced and updated version of openai
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4',temperature=1.5,max_completion_tokens=10)
#there are many models can see also in openai platform here we are using gpt-4 model
#temperature parameter is a creativity parameter it is between 0 to 2 means kitna creative answer chahiye like 0 means less creative 2 means more creative 
#max_completion tokens means kitna lamba answer chahiye uska limit set krta h is we have given 10 means only comes 10 tokens(words)

result=model.invoke("Write a 5 line poem on cricket")

print(result.content)
#python 2.ChatModels/1_chatmodel_openai.py in terminal comes content(key) me answer also and also there are 
#many other things that is advance and updated 
#if you only want answer go for print(result.content)

#.........................lecture 3 next chatmodel that is claud in chatmodels/2_chatmodel_anthropic.py