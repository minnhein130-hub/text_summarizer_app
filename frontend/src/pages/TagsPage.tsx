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

  async function handleGenerate() {
    if (!text.trim()) {
      setError('Please enter text to generate tags.')
      return
    }

    setLoading(true)
    setError('')
    setTags([])

    try {
      const result = await generateTags(text, tagger)
      setTags(result)
    } catch (err) {
      setError(getErrorMessage(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card">
      <h2>Tags</h2>
      <p>Generate keywords from text using KeyBERT, YAKE, or RAKE.</p>

      <div className="form-group">
        <label htmlFor="tags-text">Input text</label>
        <textarea
          id="tags-text"
          className="form-control"
          rows={8}
          value={text}
          onChange={(event) => setText(event.target.value)}
          placeholder="Enter the text you want to tag..."
        />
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

      <button type="button" className="btn-primary" onClick={handleGenerate} disabled={loading}>
        Generate Tags
      </button>

      {loading && <LoadingSpinner label="Generating tags..." />}
      {error && <ErrorMessage message={error} />}

      {!loading && tags.length > 0 && (
        <div className="result-box">
          <h3>Generated tags</h3>
          <TagList tags={tags} />
        </div>
      )}
    </section>
  )
}
