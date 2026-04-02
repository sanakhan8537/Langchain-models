#lecture 6
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    #can use any model like here we used tinyllama.
    task= 'text-generation' ,
    pipeline_kwargs=dict(
    #here we can send alag alag parameters
    temperature=0.5,
    max_new_tokens=100
)
)
#ye sab load hoga apke local pe mtlb aapke system pe aur fir aap usse bat kr skte ho bina kisi api key ke 
model = ChatHuggingFace(llm=llm)

result=model.invoke("What is the capital of India")

print(result.content)

#...........................lecture 7 in embedding_openai_query

