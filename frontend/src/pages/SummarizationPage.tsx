import { useState } from 'react'
import { summarizeText, type SummarizerType } from '../api/summarizer'
import { ErrorMessage } from '../components/ErrorMessage'
import { LoadingSpinner } from '../components/LoadingSpinner'
import { getErrorMessage } from '../utils/errors'

export function SummarizationPage() {
  const [text, setText] = useState('')
  const [summaryType, setSummaryType] = useState<SummarizerType>('extractive')
  const [summary, setSummary] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function handleSummarize() {
    if (!text.trim()) {
      setError('Please enter text to summarize.')
      return
    }

    setLoading(true)
    setError('')
    setSummary('')

    try {
      const result = await summarizeText(text, summaryType)
      setSummary(result)
    } catch (err) {
      setError(getErrorMessage(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card">
      <h2>Summarization</h2>
      <p>Paste text and generate an extractive or abstractive summary.</p>

      <div className="form-group">
        <label htmlFor="summary-text">Input text</label>
        <textarea
          id="summary-text"
          className="form-control"
          rows={8}
          value={text}
          onChange={(event) => setText(event.target.value)}
          placeholder="Enter the text you want to summarize..."
        />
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

      <button type="button" className="btn-primary" onClick={handleSummarize} disabled={loading}>
        Summarize
      </button>

      {loading && <LoadingSpinner label="Generating summary..." />}
      {error && <ErrorMessage message={error} />}

      {summary && !loading && (
        <div className="result-box">
          <h3>Summary</h3>
          <p>{summary}</p>
        </div>
      )}
    </section>
  )
}
