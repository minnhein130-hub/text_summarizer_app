import { useState } from 'react'
import { generateTags, type Tag, type TaggerBackend } from '../api/tags'
import { ErrorMessage } from '../components/ErrorMessage'
import { LoadingSpinner } from '../components/LoadingSpinner'
import { TagList } from '../components/TagList'
import { getErrorMessage } from '../utils/errors'

export function TagsPage() {
  const [text, setText] = useState('')
  const [tagger, setTagger] = useState<TaggerBackend>('keybert')
  const [tags, setTags] = useState<Tag[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  async function handleGenerate() {
    if (!text.trim()) {
      setError('Please enter a few sentences to generate meaningful tags.')
      setSuccess('')
      setTags([])
      return
    }

    setLoading(true)
    setError('')
    setSuccess('')
    setTags([])

    try {
      const result = await generateTags(text, tagger)
      setTags(result)
      setSuccess('Tags generated successfully.')
    } catch (err) {
      setError(getErrorMessage(err))
      setTags([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card" aria-labelledby="tags-heading">
      <div className="page-card__header">
        <p className="page-card__eyebrow">Keyword extraction</p>
        <h2 id="tags-heading">Tags</h2>
        <p>Generate keywords from text using KeyBERT, YAKE, or RAKE.</p>
      </div>

      <div className="form-group">
        <label htmlFor="tags-text">Input text</label>
        <textarea
          id="tags-text"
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
          placeholder="Paste a paragraph or article to extract core keywords..."
          aria-describedby="tags-help"
          aria-invalid={Boolean(error)}
        />
        <p id="tags-help" className="input-help">
          A longer passage usually produces stronger and more relevant tags.
        </p>
      </div>

      <div className="form-group">
        <label htmlFor="tagger-type">Tagger</label>
        <select
          id="tagger-type"
          className="form-control"
          value={tagger}
          onChange={(event) => setTagger(event.target.value as TaggerBackend)}
        >
          <option value="keybert">KeyBERT</option>
          <option value="yake">YAKE</option>
          <option value="rake">RAKE</option>
        </select>
      </div>

      <div className="btn-row">
        <button type="button" className="btn-primary" onClick={handleGenerate} disabled={loading}>
          {loading ? 'Generating...' : 'Generate Tags'}
        </button>
      </div>

      {loading && <LoadingSpinner label="Generating tags..." />}
      {error && <ErrorMessage message={error} />}
      {success && (
        <div className="success-message" role="status" aria-live="polite">
          {success}
        </div>
      )}

      {!loading && tags.length === 0 && !error && (
        <div className="empty-state" role="status" aria-live="polite">
          Your tags will appear here once the generator finishes.
        </div>
      )}

      {!loading && tags.length > 0 && (
        <div className="result-box" aria-live="polite">
          <h3>Generated tags</h3>
          <TagList tags={tags} />
        </div>
      )}
    </section>
  )
}
