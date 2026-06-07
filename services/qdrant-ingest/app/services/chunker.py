import re
from typing import List


def simple_chunk_text(text: str, max_chars: int = 1000, overlap: int = 200) -> List[str]:
    """Chunk by characters with overlap, tries to break on sentence boundaries."""
    text = text.strip()
    if not text:
        return []
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    cur = ""
    for s in sentences:
        if len(cur) + len(s) + 1 <= max_chars:
            cur = (cur + " " + s).strip()
        else:
            if cur:
                chunks.append(cur)
            cur = s
    if cur:
        chunks.append(cur)

    # add overlap merging if necessary
    out = []
    for c in chunks:
        if not out:
            out.append(c)
        else:
            if len(out[-1]) + len(c) <= max_chars:
                out[-1] = (out[-1] + " " + c).strip()
            else:
                out.append(c)

    # ensure overlap
    if overlap > 0 and len(out) > 1:
        merged = []
        for i, c in enumerate(out):
            if i == 0:
                merged.append(c)
            else:
                prev = merged[-1]
                # take last overlap chars from prev and prefix to current
                prefix = prev[-overlap:]
                merged.append((prefix + " " + c).strip())
        out = merged
    return out
