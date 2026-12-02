import chromadb
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(name="mediflow_docs")

def add_chunks(doc_id, user_id, doc_name, chunk_index, text, embedding):
    collection.add(
        ids=[f"{doc_id}_{chunk_index}"],
        embeddings=[embedding],
        documents=[text],
        metadatas=[{"user_id": str(user_id), "doc_id": str(doc_id), "doc_name": doc_name, "chunk": chunk_index}]
    )

def search_chunks(query_embedding, user_id, n_results=5):
    res = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"user_id": str(user_id)}
    )
    out = []
    for i in range(len(res["documents"][0])):
        out.append({"text": res["documents"][0][i], "metadata": res["metadatas"][0][i]})
    return out