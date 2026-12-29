"""Reads the PDF and finds the lines most relevant to a question (BM25)."""
import math
import re
from collections import Counter

from pypdf import PdfReader

STOPWORDS = set("a an the is are was do does of for to in on and or what when how "
                "which who much many i my me you your we our there can it at be with".split())


def words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    # crude plural handling: "fees" and "fee" should match
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w
            for w in found if w not in STOPWORDS]


def load_chunks(path, lines_per_chunk=4, overlap=1):
    """Return [{'page': n, 'text': ...}] from a text-based PDF."""
    chunks = []
    for page_no, page in enumerate(PdfReader(path).pages, start=1):
        lines = [l.strip() for l in (page.extract_text() or "").splitlines() if l.strip()]
        if not lines:
            continue
        heading = lines[0]
        for start in range(0, len(lines), lines_per_chunk - overlap):
            part = lines[start:start + lines_per_chunk]
            text = "\n".join(part if start == 0 else [heading] + part)
            chunks.append({"page": page_no, "text": text})
            if start + lines_per_chunk >= len(lines):
                break
    return chunks


def search(question, chunks, top_k=4, k1=1.5, b=0.75):
    query = set(words(question))
    docs = [Counter(words(c["text"])) for c in chunks]
    if not docs or not query:
        return []
    avg_len = sum(sum(d.values()) for d in docs) / len(docs)
    scored = []
    for chunk, doc in zip(chunks, docs):
        score = 0.0
        for term in query:
            if term not in doc:
                continue
            having = sum(1 for d in docs if term in d)
            idf = math.log(1 + (len(docs) - having + 0.5) / (having + 0.5))
            tf = doc[term]
            score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * sum(doc.values()) / avg_len))
        if score > 0:
            scored.append((score, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [chunk for _, chunk in scored[:top_k]]
