from langchain_core.documents import Document
import io
from pypdf import PdfReader


def Pdf_reader(contents: bytes) -> list[str]:
  pdf_stream = io.BytesIO(contents)
  reader = PdfReader(pdf_stream)
  pages_text = [page.extract_text() or "" for page in reader.pages]
  return pages_text