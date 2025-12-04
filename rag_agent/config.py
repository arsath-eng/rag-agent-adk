import os
from dotenv import load_dotenv

load_dotenv() # Loads variables from .env file in the same directory or parent

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION")

DEFAULT_CHUNK_SIZE = 512
DEFAULT_CHUNK_OVERLAP = 10 # Note: Video mentioned 20% overlap, code has 100 tokens. Sticking to code.
DEFAULT_TOP_K = 3
DEFAULT_DISTANCE_THRESHOLD = 0.5
DEFAULT_EMBEDDING_MODEL = "publishers/google/models/text-embedding-005"
DEFAULT_EMBEDDING_REQUESTS_PER_MIN = 1000
