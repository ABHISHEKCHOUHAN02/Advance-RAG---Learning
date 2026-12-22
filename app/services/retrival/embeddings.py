import time
import logfire
from langchain_google_genai import GoogleGenAIEmbeddings
from app.config import settings

BATHC_SIZE = 20 # the number of documents to embed in a single batch
_GEMINI_DIM = 3072 # the dimensionality of the embeddings returned by Google Gemini embedding models(gemini-embedding-001)
FALLBACK_DIM = 768 # the dimensionality of the embeddings returned by the fallback embedding model (all-mpnet-base-v2)

# the dimension in a model is the number of features in the vector representation of the data. In the context of embeddings, it refers to the size of the vector that represents each piece of text or data point. A higher dimension can capture more information about the data, but it also requires more computational resources and can lead to overfitting if not managed properly.
_active_model = None    # it will be set to the model name of the embedding model that is currently being used and "_" is used to indicate that the model is not yet set
_model_type : str | None = None

def _probe_gemini():
    return

def _load_feedback():
    return

def __init__():
    return

def get_embedding_dim() -> int:
    """
    Returns the dimensionality of the embeddings returned by the currently active embedding model.
    """
    return

def _embed_batch(batch: list[str]) -> list[list[float]]:
    """
    Returns the embeddings for a batch of texts using the currently active embedding model.
    """
    return

def embed_query(query: str) -> list[float]:
    """
    Returns the embedding for a single query string using the currently active embedding model.
    """
    return

def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Returns the embeddings for a list of texts using the currently active embedding model.
    """
    return