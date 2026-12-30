from ingestion import load_pdf
from chunking import chunk_documents
from vector_store import create_vector_store
from retrieval import retrieve_chunks 
from generation import generate_answer
def process_pdf(pdf_path):
  documents = load_pdf(pdf_path)
  chunks = chunk_documents(documents)
  vector_store = create_vector_store(chunks)
  return vector_store
def answer_question(query, vector_store,chat_history):
  results = retrieve_chunks(vector_store, query)
  context = "\n\n".join(
        chunk.page_content for chunk in results
    )

  answer = generate_answer(
        query,
        context,
        chat_history
    )

  return answer, results

  




