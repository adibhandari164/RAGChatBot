from socket import timeout
from turtle import distance
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

class QdrantStorage:
    def __init__(self, url="http://localhost:6333", collection="docs", dim=768) -> None:
        self.client = QdrantClient(url=url, timeout=30)
        self.collection = collection

        #Create a new collection inside the vector db folder incase there's no collection.
        if not self.client.collection_exists(self.collection):
            self.client.create_collection(
                collection_name = self.collection,
                vectors_config=VectorParams(size=dim, distance=Distance.COSINE)
            )

    """
    Insert and update
    The below function will add the vectorised information(vectors, dim=3072) and 
    their associated payload(texts: human readable)
    """
    def upsert(self, ids, vectors, payloads):
        #Convert all 3 in point strcutures for qdrant
        points = [PointStruct(id=ids[i], vector=vectors[i], payload=payloads[i]) for i in range(len(ids))]
        #Insert in vector database
        self.client.upsert(self.collection, points=points)
    
    #Search based on quert vector(vectorised format)
    def search(self, query_vector, top_k:int=5):
        results = self.client.query_points(
            collection_name=self.collection,
            query=query_vector,
            with_payload=True,
            limit=top_k
        )

        contexts=[]
        sources=set()

        for r in results.points:
            payload = getattr(r, "payload", None) or {}
            text = payload.get("text", "")
            source = payload.get("source", "")
            if text:
                contexts.append(text)
                sources.add(source)
        
        return {"contexts": contexts, "sources": list(sources)}