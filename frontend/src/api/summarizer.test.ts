import { beforeEach, describe, expect, it, vi } from 'vitest'
import { summarizeText } from './summarizer'
import { apiClient } from './client'
import { processDocument } from './document'

vi.mock('./client', () => ({
  apiClient: {
    post: vi.fn(),
  },
}))

vi.mock('./document', () => ({
  processDocument: vi.fn(),
}))

describe('summarizer api', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('calls the abstractive summarization endpoint for a short summary', async () => {
    vi.mocked(apiClient.post).mockResolvedValueOnce({ data: { summary: 'Short summary' } })

    const summary = await summarizeText('Long article text', 'abstractive', 'short')

    expect(apiClient.post).toHaveBeenCalledWith('/api/summarize/abstractive', {
      text: 'Long article text',
      summary_length: 'short',
    })
    expect(summary).toBe('Short summary')
  })

  it('calls the abstractive summarization endpoint for a medium summary', async () => {
    vi.mocked(apiClient.post).mockResolvedValueOnce({ data: { summary: 'Medium summary' } })

    const summary = await summarizeText('Long article text', 'abstractive', 'medium')

    expect(apiClient.post).toHaveBeenCalledWith('/api/summarize/abstractive', {
      text: 'Long article text',
      summary_length: 'medium',
    })
    expect(summary).toBe('Medium summary')
  })

  it('calls the abstractive summarization endpoint for a long summary', async () => {
    vi.mocked(apiClient.post).mockResolvedValueOnce({ data: { summary: 'Long summary' } })

    const summary = await summarizeText('Long article text', 'abstractive', 'long')

    expect(apiClient.post).toHaveBeenCalledWith('/api/summarize/abstractive', {
      text: 'Long article text',
      summary_length: 'long',
    })
    expect(summary).toBe('Long summary')
  })

  it('uses document processing for extractive summarization', async () => {
    vi.mocked(processDocument).mockResolvedValueOnce({
      filename: 'input.txt',
      text: 'Long article text',
      summary: 'Extractive summary',
      tags: [],
    })

    const summary = await summarizeText('Long article text', 'extractive', 'short')

    expect(processDocument).toHaveBeenCalledWith(
      expect.any(File),
      'extractive',
      'keybert',
      'short',
    )
    expect(summary).toBe('Extractive summary')
  })
})
