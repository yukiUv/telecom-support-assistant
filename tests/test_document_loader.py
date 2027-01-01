import pytest

from app.rag.document_loader import load_document

def test_load_knowledge_base_documents():
    documents = load_document()

    assert len(documents) == 4

    sources = {
        document["source"]
        for document in documents
    }

    assert "billing_and_payments.md" in sources
    assert "data_usage.md" in sources
    assert "packages.md" in sources
    assert "troubleshooting.md" in sources

def test_document_structure():
    documents = load_document()

    for document in documents:
        assert "document_id" in document
        assert "source" in document
        assert "content" in document

        assert document ["document_id"]
        assert document ["source"].endswith(".md")
        assert document ["content"]

def test_empty_documents_are_skipped(tmp_path):
    empty_file = tmp_path / "empty.md"
    empty_file.write_text("", encoding="utf-8")

    documents = load_document(tmp_path)

    assert documents == []

def test_missing_knowledge_base_directory(tmp_path):
    missing_dir = tmp_path / "missing"

    with pytest.raises(FileNotFoundError):
        load_document(missing_dir)