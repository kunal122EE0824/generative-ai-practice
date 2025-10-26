from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenAI(model='gpt-4', temperature=1.1)
#temperature controls the randomness of the output we get creative output if temp is high we have 2 as max and 0 as min

result=model.invoke("what is the capital of india?.")
print(result.content)