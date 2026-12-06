"""Convert PDF files or bytes to Markdown and JSON-serializable page records."""

from pathlib import Path
from typing import Literal, TypedDict

import pymupdf
import pymupdf4llm


class MarkdownPage(TypedDict):
    page: int
    markdown: str
    source: Literal["text", "ocr", "empty"]


class MarkdownDocument(TypedDict):
    markdown: str
    pages: list[MarkdownPage]


def convert_pdf(
    source: str | Path | bytes, *, ocr_language: str | None = None
) -> MarkdownDocument:
    """Extract Markdown in reading order. Page numbers start at one.

    Set ocr_language (e.g. "deu+chi_sim") to recognize pages with no
    extractable text. Tesseract language data must be installed locally.
    """
    document = (
        pymupdf.open(stream=source, filetype="pdf")
        if isinstance(source, bytes)
        else pymupdf.open(source)
    )
    with document:
        if not document.is_pdf:
            raise ValueError("Expected a PDF document")
        if document.needs_pass:
            raise ValueError("Unlock the PDF before converting it")

        chunks = pymupdf4llm.to_markdown(
            document, page_chunks=True, ignore_images=True, show_progress=False
        )
        pages: list[MarkdownPage] = []
        for page, chunk in zip(document, chunks, strict=True):
            markdown = chunk["text"].strip()
            if not markdown:
                markdown = page.get_text("text", sort=True).strip()
            origin: Literal["text", "ocr", "empty"] = "text"
            if not markdown and ocr_language:
                textpage = page.get_textpage_ocr(language=ocr_language, dpi=300, full=True)
                markdown = page.get_text("text", textpage=textpage, sort=True).strip()
                origin = "ocr"
            pages.append({
                "page": page.number + 1,
                "markdown": markdown,
                "source": origin if markdown else "empty",
            })

    return {
        "markdown": "\n\n".join(page["markdown"] for page in pages if page["markdown"]),
        "pages": pages,
    }
