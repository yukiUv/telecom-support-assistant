import pytest

from app.rag.text_chunker import chunk_documents

def sample_documents():
    return {
        "document_id": "billing",
        "source": "billing.md",
        "content": "hvfifvvfehvikfffibikbhf",
}

def test_documents_are_split_into_chunks():
    chunks = chunk_documents(
        [sample_documents()],
        chunk_size=10,
        overlap=2,
    )

    assert len(chunks) == 3
    assert len(chunks[0]["content"]) == 10

def test_chunks_preserves_overlap():
    chunks = chunk_documents(
        [sample_documents()],
        chunk_size=10,
        overlap=2,
    )

    assert  chunks[0]["content"][-2:] == (
        chunks[1]["content"][:2]
    )

def test_chunk_metadata_is_preserved():
    chunks = chunk_documents(
        [sample_documents()],
        chunk_size=10,
        overlap=2,
    )

    assert chunks[0]["document_id"] == "billing"
    assert chunks[0]["source"] == "billing.md"
    assert chunks[0]["chunk_index"] == 0
    assert chunks[0]["chunk_id"] == "billing_0"

def test_empty_documents_are_skipped():
    document = {
        "document_id": "empty",
        "source": "empty.md",
        "content": "",
    }

    chunks = chunk_documents([document])

    assert chunks == []

def test_invalid_chunk_size_raises_error():
    with pytest.raises(ValueError):
        chunk_documents(
            [sample_documents()],
            chunk_size=-0,
        )

def test_overlap_must_be_smaller_than_chunk_size():
    with pytest.raises(ValueError):
        chunk_documents(
            [sample_documents()],
        chunk_size=10,
        overlap=10,
        )
def test_negative_overlap_raise_error():
    with pytest.raises(ValueError):
        chunk_documents(
            [sample_documents()],
            chunk_size=-10,
            overlap=-1,
        )