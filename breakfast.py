from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
prompt = (
    "Give me 5 healthy breakfast ideas. "
    "Format as a numbered list, one idea per line, with no intro or extra text."
)

reply = llm.invoke(prompt)
print(reply.content)