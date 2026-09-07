import { useState } from 'react'
import { summarizeText, type SummaryLength, type SummarizerType } from '../api/summarizer'
import { ErrorMessage } from '../components/ErrorMessage'
import { LoadingSpinner } from '../components/LoadingSpinner'
import { getErrorMessage } from '../utils/errors'

export function SummarizationPage() {
  const [text, setText] = useState('')
  const [summaryType, setSummaryType] = useState<SummarizerType>('extractive')
  const [summaryLength, setSummaryLength] = useState<SummaryLength>('medium')
  const [summary, setSummary] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  async function copySummary() {
    if (!summary.trim()) {
      setError('There is no summary to copy yet.')
      setSuccess('')
      return
    }

    try {
      if (typeof navigator !== 'undefined' && navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(summary)
        setSuccess('Summary copied to clipboard.')
        setError('')
      } else {
        throw new Error('Clipboard access is not available in this browser.')
      }
    } catch (err) {
      setError(getErrorMessage(err))
      setSuccess('')
    }
  }

  async function handleSummarize() {
    if (!text.trim()) {
      setError('Please enter a few sentences to summarize before continuing.')
      setSuccess('')
      setSummary('')
      return
    }

    setLoading(true)
    setError('')
    setSuccess('')
    setSummary('')

    try {
      const result = await summarizeText(text, summaryType, summaryLength)
      setSummary(result)
      setSuccess('Summary generated successfully.')
    } catch (err) {
      setError(getErrorMessage(err))
      setSummary('')
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card" aria-labelledby="summarization-heading">
      <div className="page-card__header">
        <p className="page-card__eyebrow">AI help</p>
        <h2 id="summarization-heading">Summarization</h2>
        <p>Paste text and generate an extractive or abstractive summary.</p>
      </div>

      <div className="form-group">
        <label htmlFor="summary-text">Input text</label>
        <textarea
          id="summary-text"
          className="form-control"
          rows={8}
          value={text}
          onChange={(event) => {
            setText(event.target.value)
            if (error) {
              setError('')
            }
            if (success) {
              setSuccess('')
            }
          }}
          placeholder="Paste the article, report, or notes you want to condense..."
          aria-describedby="summary-help"
          aria-invalid={Boolean(error)}
        />
        <p id="summary-help" className="input-help">
          Add enough context so the summary feels complete and useful.
        </p>
      </div>

      <div className="form-group">
        <label htmlFor="summary-type">Summary type</label>
        <select
          id="summary-type"
          className="form-control"
          value={summaryType}
          onChange={(event) => setSummaryType(event.target.value as SummarizerType)}
        >
          <option value="extractive">Extractive</option>
          <option value="abstractive">Abstractive</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="summary-length">Summary length</label>
        <select
          id="summary-length"
          className="form-control"
          value={summaryLength}
          onChange={(event) => setSummaryLength(event.target.value as SummaryLength)}
        >
          <option value="short">Short</option>
          <option value="medium">Medium</option>
          <option value="long">Long</option>
        </select>
      </div>

      <div className="btn-row">
        <button type="button" className="btn-primary" onClick={handleSummarize} disabled={loading}>
          {loading ? 'Generating...' : 'Summarize'}
        </button>
      </div>

      {loading && <LoadingSpinner label="Generating summary..." />}
      {error && <ErrorMessage message={error} />}
      {success && (
        <div className="success-message" role="status" aria-live="polite">
          {success}
        </div>
      )}

      {!loading && !summary && !error && (
        <div className="empty-state" role="status" aria-live="polite">
          Ready when you are. Add your source text and generate a concise summary.
        </div>
      )}

      {summary && !loading && (
        <div className="result-box" aria-live="polite">
          <div className="btn-row">
            <h3>Summary</h3>
            <button type="button" className="btn-secondary" onClick={() => void copySummary()}>
              Copy Summary
            </button>
          </div>
          <p className="result-text">{summary}</p>
        </div>
      )}
    </section>
  )
}
