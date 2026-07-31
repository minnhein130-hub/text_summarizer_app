import { beforeEach, describe, expect, it, vi } from 'vitest'
import { parseDocument, processDocument } from './document'
import { apiClient } from './client'

vi.mock('./client', () => ({
  apiClient: {
    post: vi.fn(),
  },
}))

describe('document api', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('uploads a file to the parse endpoint', async () => {
    const file = new File(['hello'], 'sample.txt', { type: 'text/plain' })
    vi.mocked(apiClient.post).mockResolvedValueOnce({
      data: { filename: 'sample.txt', content: 'hello' },
    })

    const result = await parseDocument(file)

    expect(apiClient.post).toHaveBeenCalledWith('/api/document/parse', expect.any(FormData))
    expect(result).toEqual({ filename: 'sample.txt', content: 'hello' })
  })

  it('uploads a file to the process-document endpoint', async () => {
    const file = new File(['hello'], 'sample.txt', { type: 'text/plain' })
    vi.mocked(apiClient.post).mockResolvedValueOnce({
      data: {
        filename: 'sample.txt',
        text: 'hello',
        summary: 'hi',
        tags: [{ keyword: 'hello', score: 0.9 }],
      },
    })

    const result = await processDocument(file, 'extractive', 'yake')

    expect(apiClient.post).toHaveBeenCalledWith('/api/process-document', expect.any(FormData))
    expect(result.summary).toBe('hi')
    expect(result.tags).toEqual([{ keyword: 'hello', score: 0.9 }])
  })
})
