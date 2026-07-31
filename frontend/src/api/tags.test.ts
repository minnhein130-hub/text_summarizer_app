import { beforeEach, describe, expect, it, vi } from 'vitest'
import { generateTags } from './tags'
import { apiClient } from './client'

vi.mock('./client', () => ({
  apiClient: {
    post: vi.fn(),
  },
}))

describe('tags api', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('calls the tag generation endpoint and maps the response', async () => {
    vi.mocked(apiClient.post).mockResolvedValueOnce({
      data: {
        tags: [
          ['machine learning', 0.91],
          ['nlp', 0.82],
        ],
      },
    })

    const tags = await generateTags('Machine learning powers modern NLP.', 'keybert', 2)

    expect(apiClient.post).toHaveBeenCalledWith('/api/tags/generate', {
      text: 'Machine learning powers modern NLP.',
      backend: 'keybert',
      top_n: 2,
    })
    expect(tags).toEqual([
      { keyword: 'machine learning', score: 0.91 },
      { keyword: 'nlp', score: 0.82 },
    ])
  })
})
