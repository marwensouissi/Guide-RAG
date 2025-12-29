import json
import os
from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

def build_index():
    data_path = os.path.join("data", "quran_en.json")
    db_path = os.path.join("embeddings", "milvus_quran.db")
    
    # Connect to Milvus Sandbox (Docker)
    print("Connecting to Milvus (Docker) at http://localhost:19530...")
    client = MilvusClient(uri="http://localhost:19530")
    
    collection_name = "quran_verses"
    
    # Drop collection if exists to rebuild
    if client.has_collection(collection_name):
        client.drop_collection(collection_name)
    
    # Create collection
    # For Milvus Lite/Client, we often just insert data and it infers schema or we create explicitly.
    # To keep it simple and optimized, we let it auto-create or define dim.
    # We will use 'auto_id=True' for primary key if we don't supply one, or supply an integer ID.
    # Let's use a simple setup where we provide the vector and fields.
    
    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embedding_dim = 384
    
    print(f"Creating collection '{collection_name}' with dim={embedding_dim}...")
    client.create_collection(
        collection_name=collection_name,
        dimension=embedding_dim,
        metric_type="L2",  # Euclidean distance
        consistency_level="Strong"
    )
    
    print("Loading Quran data...")
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    print("Processing and indexing verses...")
    
    batch_size = 100
    print("Processing verses...")
    
    documents = []
    for surah in data:
        surah_number = surah.get('id')
        surah_name = surah.get('transliteration', 'Unknown')
        
        # Each surah has a 'verses' array
        verses = surah.get('verses', [])
        
        for verse in verses:
            ayah_number = verse.get('id')
            # Use the English translation, not the Arabic text
            text = verse.get('translation')
            
            if text and surah_number and ayah_number:
                documents.append({
                    "text": text,
                    "surah": surah_number,
                    "surah_name": surah_name,
                    "ayah": ayah_number,
                    "citation": f"Surah {surah_number} ({surah_name}), Ayah {ayah_number}"
                })

    batch_data = []
    
    # We need to assign IDs manually or let Milvus do it. Milvus Client handles it well.
    # We'll stick to a list of dicts.
    
    for i, item in tqdm(enumerate(documents)):
        text = item.get('text')
        surah = item.get('surah')
        surah_name = item.get('surah_name')
        ayah = item.get('ayah')
        citation = item.get('citation')
        
        if text:
            vector = model.encode(text).tolist()
            
            entry = {
                "id": i,
                "vector": vector,
                "text": text,
                "surah": surah,
                "surah_name": surah_name,
                "ayah": ayah,
                "citation": citation
            }
            batch_data.append(entry)
            
            if len(batch_data) >= batch_size:
                client.insert(collection_name=collection_name, data=batch_data)
                batch_data = []

    # Insert remaining
    if batch_data:
        client.insert(collection_name=collection_name, data=batch_data)
        
    print(f"Successfully indexed {len(data)} verses into Milvus.")

if __name__ == "__main__":
    build_index()
