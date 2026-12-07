from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")
prompt = "Give me 5 healthy breakfast ideas. Format as a numbered list, one idea per line, with no intro or extra text."

# First, test printing the raw reply object once to see what invoke() returns:
reply = llm.invoke(prompt)
# print(reply)

# Then print only the text content:
print(reply.content)