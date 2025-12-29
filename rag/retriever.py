import os
from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer

class Retriever:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.db_path = os.path.join(self.base_dir, "embeddings", "milvus_quran.db")
        
        print("Connecting to Milvus (Docker) at http://localhost:19530...")
        self.client = MilvusClient(uri="http://localhost:19530")
        self.collection_name = "quran_verses"
        
        # Load Model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def retrieve(self, query, k=3):
        """
        Retrieve top k relevant verses using Milvus.
        """
        query_vector = self.model.encode([query])
        # flatten if needed, but pymilvus usually expects list of lists for search
        # or single list for single vector?
        # search() expects `data=[[...]]`
        
        results = self.client.search(
            collection_name=self.collection_name,
            data=query_vector,
            limit=k,
            output_fields=["text", "citation", "surah", "ayah"]
        )
        
        # Parse results
        # Milvus returns a list of result lists (one per query vector)
        search_hits = results[0]
        
        parsed_results = []
        for hit in search_hits:
            entity = hit['entity']
            parsed_results.append({
                "text": entity.get('text'),
                "citation": entity.get('citation'),
                "surah": entity.get('surah'),
                "ayah": entity.get('ayah'),
                "score": hit['distance']
            })
                
        return parsed_results
