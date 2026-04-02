#.................lecture 1
from langchain_openai import OpenAI
from dotenv import load_dotenv
# .env aapke environment file se apke secret keys ko load krta h
load_dotenv() #openai key aa chuka h ab as it is load

llm=OpenAI(model='gpt-3.5-turbo-instruct') #we will make openAI ka object jisko hum llm variable me daal rhe 
#so we trying to communicate with openai model gpt-........-instruct

result=llm.invoke("What is the capital of India")#with the help of invoke method hum openAI model se baat kr rhe h 
#so behind the screen invoke upar model pe hit krega usko prompt dega aur answer leke aayega which will store in result

print(result) #comes the result 
#Terminall=python 1.LLMs/1_llm_demo.py comes The capital of India is New Delhi.
#But dnever use langchain as it is old use ChatModels instead 
#......................lecture 2 in chatmodels/1_chatmodel_openai.py