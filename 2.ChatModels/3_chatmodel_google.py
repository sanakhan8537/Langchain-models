#lecture 3
# same iska bhi api key chahiye hoga on https://ai.google.dev/ aur .env me rkhna hoga 
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-1.5-pro')

result=model.invoke("What is the capital of India")

print(result.content)

#python 2.ChatModels/3_chatmodel_google.py in terminal comes The capital of India is New Delhi
#so all these 3 models where closed source and paid in these types of model jo ai hota h wo company ke 
#server pe pada hota h aur fir iss model se bat krne k liye company ek api key create krti h but the false is
#ki aapko paise dene pdhte h ai se baat krne k liye aur jo ki ye ek server pe h to hum uska control bhi ni hota 
#here comes open source model 

#...........................lecture 5 in copy then in chatmodels 4_chatmodel_hf_api.py