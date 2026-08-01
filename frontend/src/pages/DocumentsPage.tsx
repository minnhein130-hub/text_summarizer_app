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
  const [success, setSuccess] = useState('')

  function handleFileChange(event: ChangeEvent<HTMLInputElement>) {
    const selectedFile = event.target.files?.[0] ?? null
    setFile(selectedFile)
    setFilename('')
    setExtractedText('')
    setSummary('')
    setTags([])
    setError('')
    setSuccess('')
  }

  async function copyText(text: string, label: string) {
    if (!text.trim()) {
      setError(`There is no ${label.toLowerCase()} to copy yet.`)
      setSuccess('')
      return
    }

    try {
      if (typeof navigator !== 'undefined' && navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text)
        setSuccess(`${label} copied to clipboard.`)
        setError('')
      } else {
        throw new Error('Clipboard access is not available in this browser.')
      }
    } catch (err) {
      setError(getErrorMessage(err))
      setSuccess('')
    }
  }

  async function handleProcess() {
    if (!file) {
      setError('Please select a file to upload before processing.')
      setSuccess('')
      return
    }

    setLoading(true)
    setError('')
    setSuccess('')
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
      setSuccess('Document processed successfully.')
    } catch (err) {
      setError(getErrorMessage(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card" aria-labelledby="documents-heading">
      <div className="page-card__header">
        <p className="page-card__eyebrow">Document workflow</p>
        <h2 id="documents-heading">Document processing</h2>
        <p>Upload a PDF, DOCX, or TXT file to extract text, summarize, and generate tags.</p>
      </div>

      <div className="form-group">
        <label htmlFor="document-file">Upload file</label>
        <input
          id="document-file"
          className="form-control"
          type="file"
          accept=".pdf,.docx,.txt"
          onChange={handleFileChange}
          aria-describedby="document-help"
        />
        <p id="document-help" className="input-help">
          Selected file: {file ? file.name : 'No file selected yet.'}
        </p>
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

      <div className="btn-row">
        <button type="button" className="btn-primary" onClick={() => void handleProcess()} disabled={loading}>
          {loading ? 'Processing...' : 'Process'}
        </button>
      </div>

      {loading && <LoadingSpinner label="Processing document..." />}
      {error && <ErrorMessage message={error} />}
      {success && (
        <div className="success-message" role="status" aria-live="polite">
          {success}
        </div>
      )}

      {!loading && !filename && !error && (
        <div className="empty-state" role="status" aria-live="polite">
          Upload a document to see the extracted text, generated summary, and tags here.
        </div>
      )}

      {!loading && filename && (
        <div className="result-box" aria-live="polite">
          <div className="result-section">
            <h3>Results</h3>
            <p>
              <strong>Filename:</strong> {filename}
            </p>
          </div>
          <div className="result-section">
            <div className="btn-row">
              <h4>Extracted text</h4>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => void copyText(extractedText, 'Extracted text')}
              >
                Copy Extracted Text
              </button>
            </div>
            <div className="result-text-block" tabIndex={0}>
              <p className="result-text">{extractedText}</p>
            </div>
          </div>
          <div className="result-section">
            <div className="btn-row">
              <h4>Summary</h4>
              <button type="button" className="btn-secondary" onClick={() => void copyText(summary, 'Summary')}>
                Copy Summary
              </button>
            </div>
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
