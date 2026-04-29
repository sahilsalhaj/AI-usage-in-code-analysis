import os
from tokenizers import Tokenizer

LOCAL_TOKENIZER_MAP = {
    "mistral-small-latest": "tokenizers/mistral-small/tokenizer.json",
    "mistral-large-latest": "tokenizers/mistral-large/tokenizer.json"
}

def get_tokenizer(model_name: str):
    """Loads the tokenizer from a local file using the 'tokenizers' library."""
    tokenizer_path = LOCAL_TOKENIZER_MAP.get(model_name)
    if not tokenizer_path:
        raise ValueError(f"No local tokenizer path found for model: {model_name}")

    if not os.path.exists(tokenizer_path):
        raise FileNotFoundError(
            f"Tokenizer file not found. Please ensure it is located at: {tokenizer_path}"
        )

    return Tokenizer.from_file(tokenizer_path)

def create_overlapping_chunks(text: str, tokenizer, chunk_size: int, overlap_size: int):
    """Creates overlapping chunks of text based on token count."""
    if overlap_size >= chunk_size:
        raise ValueError("Overlap size must be smaller than chunk size.")

    tokens = tokenizer.encode(text).ids
    
    chunks = []
    start_index = 0
    while start_index < len(tokens):
        end_index = start_index + chunk_size
        chunk_tokens = tokens[start_index:end_index]
        
        chunk_text = tokenizer.decode(chunk_tokens)
        chunks.append(chunk_text)
        
        start_index += (chunk_size - overlap_size)
        
    return chunks
