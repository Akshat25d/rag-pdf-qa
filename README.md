# PDF Q&A Bot (RAG)

Ask questions about a PDF. The app retrieves the most relevant chunks with
FAISS, asks a local model to answer using only that text, and shows the
source text and pages. Runs locally with Ollama.

![Screenshot](screenshot.png)

## How it works
1. `ingest.py`: load PDF, split into chunks (500 chars, 100 overlap), embed, save FAISS index
2. `app.py`: question, top 3 chunks, grounded prompt, answer plus sources

## Retrieval results (19 test questions)
| Chunk size / overlap | Chunks | Top-1 | Top-2 | Top-3 |
|---|---|---|---|---|
| 300 / 50 | 33 | 68% | 79% | 79% |
| 500 / 100 | 19 | 89% | 100% | 100% |
| 1500 / 200 | 7 | 74% | 95% | 100% |

500/100 and k=3 were chosen. One question is about 5 points, so small
differences are noise. The test set is small and was used for tuning.

## Run it
1. Install Ollama, then:
   `ollama pull granite3.3:2b` and `ollama pull nomic-embed-text`
2. `pip install -r requirements.txt`
3. Put a text-based PDF in `data/` and set `PDF_PATH` in `ingest.py`
4. `python ingest.py`, then `python app.py`

## Limitations
- Tested on one fictional 4-page PDF
- Tables are flattened; scanned PDFs are not supported
- No chat memory; small local models can still answer wrongly
- FAISS index files use pickle: only load ones you created

## What I learned
(write this yourself)