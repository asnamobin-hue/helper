
import streamlit as st
from main import process_pdf, answer_question
from langchain_core.messages import HumanMessage, AIMessage
st.title("PDF Study Assistant")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

# Process PDF
if uploaded_file:
    if st.button("Process PDF"):

        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.getbuffer())

        vector_store = process_pdf("temp.pdf")

        st.session_state.vector_store = vector_store
        st.session_state.chat_history = []

        st.success("PDF processed successfully!")

# Question answering
if "vector_store" in st.session_state:

    # Display previous conversation
    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            role = "user"
        else:
            role = "assistant"

        with st.chat_message(role):
            st.write(message.content)

    # Accept user's question
    query = st.chat_input("Ask a question about your PDF")

    if query:

        # Generate answer
        answer, results = answer_question(
            query,
            st.session_state.vector_store,
            st.session_state.chat_history
        )

        # Display new messages
        with st.chat_message("user"):
            st.write(query)

        with st.chat_message("assistant"):
            st.write(answer)

        # Update chat history
        st.session_state.chat_history.append(
            HumanMessage(content=query)
        )

        st.session_state.chat_history.append(
            AIMessage(content=answer)
        )
        
        

        
        
        
