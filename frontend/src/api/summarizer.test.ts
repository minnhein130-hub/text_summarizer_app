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

  it('calls the abstractive summarization endpoint', async () => {
    vi.mocked(apiClient.post).mockResolvedValueOnce({ data: { summary: 'Short summary' } })

    const summary = await summarizeText('Long article text', 'abstractive')

    expect(apiClient.post).toHaveBeenCalledWith('/api/summarize/abstractive', {
      text: 'Long article text',
    })
    expect(summary).toBe('Short summary')
  })

  it('uses document processing for extractive summarization', async () => {
    vi.mocked(processDocument).mockResolvedValueOnce({
      filename: 'input.txt',
      text: 'Long article text',
      summary: 'Extractive summary',
      tags: [],
    })

    const summary = await summarizeText('Long article text', 'extractive')

    expect(processDocument).toHaveBeenCalledWith(
      expect.any(File),
      'extractive',
      'keybert',
    )
    expect(summary).toBe('Extractive summary')
  })
})
