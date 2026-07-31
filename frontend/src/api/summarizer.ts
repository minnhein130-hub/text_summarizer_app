import { apiClient } from './client'
import { processDocument, type SummarizerType } from './document'

export type { SummarizerType }

interface AbstractiveSummarizeResponse {
  summary: string
}

export async function summarizeText(text: string, type: SummarizerType): Promise<string> {
  if (type === 'abstractive') {
    const { data } = await apiClient.post<AbstractiveSummarizeResponse>(
      '/api/summarize/abstractive',
      { text },
    )
    return data.summary
  }

  const file = new File([text], 'input.txt', { type: 'text/plain' })
  const result = await processDocument(file, 'extractive', 'keybert')
  return result.summary
}
