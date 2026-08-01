# Demo Guide

## Start the backend
```bash
cd /home/hein-minn-thant/text_summarizer_app
source .venv/bin/activate
uvicorn backend.app.main:app --reload
```

## Start the frontend
```bash
cd /home/hein-minn-thant/text_summarizer_app/frontend
npm install
npm run dev
```

## Demo flow
1. Open the frontend in the browser.
2. Navigate to the Summarization page.
3. Paste sample text and generate an extractive summary.
4. Switch to an abstractive summary and compare the output.
5. Open the Tags page and extract keywords using KeyBERT, YAKE, or RAKE.
6. Open the Document Processing page and upload a TXT, PDF, or DOCX file.
7. Review the extracted text, generated summary, and tags.

## Sample text
```text
Artificial intelligence is transforming the way modern organizations operate. By automating repetitive tasks and uncovering patterns in massive datasets, AI systems can help teams make better decisions and improve productivity. In education, healthcare, and business, these tools are becoming increasingly important for analyzing information quickly and accurately.
```

## Sample document
Use a simple TXT, PDF, or DOCX file containing a short article or report.

## Expected outputs
- A concise extractive summary
- An abstractive summary with a different phrasing style
- A list of relevant keywords
- Extracted document text and processed summary
