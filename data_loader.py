print("Importing data_loader imports")

from openai import OpenAI
from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

print("data_loader imports successfully imported")

load_dotenv()

# client = OpenAI()
# EMBED_MODEL = "text-embedding-3-large"
# EMBED_DIM=3072
model = SentenceTransformer("google/embeddinggemma-300m")

splitter = SentenceSplitter(chunk_size=1000, chunk_overlap=200)

def load_and_chunk_pdf(path:str):
    docs = PDFReader().load_data(file=path)
    texts = [d.text for d in docs if getattr(d, "text", None)]
    chunks = []
    for t in texts:
        chunks.extend(splitter.split_text(t))
    return chunks

def embed_texts(texts: list[str]) -> list[list[float]]:
    # response = client.embeddings.create(
    #     model=EMBED_MODEL,
    #     input=texts
    # ) 
    embeddings = model.encode(texts, prompt_name="Retrieval-document", prompt="")
    return embeddings

