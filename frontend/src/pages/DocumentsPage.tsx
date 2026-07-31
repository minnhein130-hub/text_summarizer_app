import { useState, type ChangeEvent } from 'react'
import {
  processDocument,
  type DocumentTag,
  type SummarizerType,
  type TaggerType,
} from '../api/document'
import { ErrorMessage } from '../components/ErrorMessage'
import { LoadingSpinner } from '../components/LoadingSpinner'
import { TagList } from '../components/TagList'
import { getErrorMessage } from '../utils/errors'

export function DocumentsPage() {
  const [file, setFile] = useState<File | null>(null)
  const [summarizer, setSummarizer] = useState<SummarizerType>('extractive')
  const [tagger, setTagger] = useState<TaggerType>('keybert')
  const [filename, setFilename] = useState('')
  const [extractedText, setExtractedText] = useState('')
  const [summary, setSummary] = useState('')
  const [tags, setTags] = useState<DocumentTag[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  function handleFileChange(event: ChangeEvent<HTMLInputElement>) {
    const selectedFile = event.target.files?.[0] ?? null
    setFile(selectedFile)
    setFilename('')
    setExtractedText('')
    setSummary('')
    setTags([])
    setError('')
  }

  async function handleProcess() {
    if (!file) {
      setError('Please select a file to upload.')
      return
    }

    setLoading(true)
    setError('')
    setFilename('')
    setExtractedText('')
    setSummary('')
    setTags([])

    try {
      const result = await processDocument(file, summarizer, tagger)
      setFilename(result.filename)
      setExtractedText(result.text)
      setSummary(result.summary)
      setTags(result.tags)
    } catch (err) {
      setError(getErrorMessage(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card">
      <h2>Document processing</h2>
      <p>Upload a PDF, DOCX, or TXT file to extract text, summarize, and generate tags.</p>

      <div className="form-group">
        <label htmlFor="document-file">Upload file</label>
        <input
          id="document-file"
          className="form-control"
          type="file"
          accept=".pdf,.docx,.txt"
          onChange={handleFileChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="document-summarizer">Summarizer</label>
        <select
          id="document-summarizer"
          className="form-control"
          value={summarizer}
          onChange={(event) => setSummarizer(event.target.value as SummarizerType)}
        >
          <option value="extractive">Extractive</option>
          <option value="abstractive">Abstractive</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="document-tagger">Tagger</label>
        <select
          id="document-tagger"
          className="form-control"
          value={tagger}
          onChange={(event) => setTagger(event.target.value as TaggerType)}
        >
          <option value="keybert">KeyBERT</option>
          <option value="yake">YAKE</option>
          <option value="rake">RAKE</option>
        </select>
      </div>

      <button type="button" className="btn-primary" onClick={handleProcess} disabled={loading}>
        Process
      </button>

      {loading && <LoadingSpinner label="Processing document..." />}
      {error && <ErrorMessage message={error} />}

      {!loading && filename && (
        <div className="result-box">
          <h3>Results</h3>
          <p>
            <strong>Filename:</strong> {filename}
          </p>
          <div className="result-section">
            <h4>Extracted text</h4>
            <p className="result-text">{extractedText}</p>
          </div>
          <div className="result-section">
            <h4>Summary</h4>
            <p className="result-text">{summary}</p>
          </div>
          <div className="result-section">
            <h4>Generated tags</h4>
            <TagList tags={tags} />
          </div>
        </div>
      )}
    </section>
  )
}
