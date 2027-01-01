from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DEFAULT_KNOWLEDGE_BASE = (
    PROJECT_ROOT / "data"/ "knowledge_base"
)

def load_document(
        knowledge_base_dir: Path = DEFAULT_KNOWLEDGE_BASE,
) -> list[dict[str,str]]:
    """
    Load markdown document from the knowledge-base directory.

    returns a list of dictionaries containing:
    -document_id
    -source
    - content
    """

    if not knowledge_base_dir.exists():
        raise FileNotFoundError(
            f"The knowledge-base directory {knowledge_base_dir} does not exist."
        )
    if not knowledge_base_dir.is_dir():
        raise NotADirectoryError(
            f"Expected a directory: {knowledge_base_dir}. "
        )

    documents = []

    markdown_files = sorted(
        knowledge_base_dir.glob("*.md")
    )

    for file_path in markdown_files:

        content = file_path.read_text(
            encoding= "utf-8-sig"
        ).strip() # remove unnecessary surrounding whitespace

        # skip empty Markdown documents.
        if not content:
            continue

        document = {
            "document_id": file_path.stem,
            "source": file_path.name,
            "content": content,
        }
        documents.append(document)

    return documents
