def chunk_documents(
        documents: list[dict[str,str]],
        chunk_size: int = 500,
        overlap: int = 50,
) -> list[dict[str,str]]:
    """
    Split loaded documents into smaller overlapping chunks.
    Each chunk preserves its original document metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0:
        raise ValueError("overlap cannot be negative.")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk size.")

    chunks = []

    for document in documents:
        content = document["content"]

        if not content:
            continue

        start = 0
        chunk_index = 0

        while start < len(content):
            end = min(start + chunk_size, len(content))

            chunk_content = content[start:end]

            chunk = {
                "chunk_id": (
                    f"{document['document_id']}_{chunk_index}"
                ),
                "document_id": document["document_id"],
                "source": document["source"],
                "chunk_index": chunk_index,
                "content": chunk_content,
                "start_char": start,
                "end_char": end,
            }

            chunks.append(chunk)

            if end == len(content):
                break

            start = end - overlap
            chunk_index += 1

    return chunks
