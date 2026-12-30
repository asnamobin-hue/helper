
from llm import llm

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


# 1. Create the prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a helpful PDF study assistant.

    Answer the user's question using the provided PDF context.
    If the answer is not available in the context,
    say that you don't know.

    PDF Context:
    {context}
    """),

    MessagesPlaceholder(variable_name="chat_history"),

    ("human", "{query}")
])


# 2. Create the chain
chain = prompt | llm | StrOutputParser()


# 3. Generate the answer
def generate_answer(query, context, chat_history):

    response = chain.invoke({
        "query": query,
        "context": context,
        "chat_history": chat_history
    })

    return response
