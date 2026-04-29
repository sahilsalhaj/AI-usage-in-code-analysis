# You can modify global parameters here based on requirements
# Mistral Parameters
LLM_TEMPERATURE = 0.2
LLM_MAX_TOKENS = 768

#Choose Model Parameters
LINE_THRESHOLD = 25
COMPLEXITY_THRESHOLD = 20

# App Parameters
CONCURRENCY = 4
RETRIES = 3
BACKOFF_BASE = 1.0

# Chunking parameters
TOKEN_LIMIT = 80000 
CHUNK_SIZE_TOKENS = 28000
CHUNK_OVERLAP_TOKENS = 2000