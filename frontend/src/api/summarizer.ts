import { apiClient } from './client'
import { processDocument, type SummaryLength, type SummarizerType } from './document'

export type { SummarizerType, SummaryLength }

interface AbstractiveSummarizeResponse {
  summary: string
}

export async function summarizeText(
  text: string,
  type: SummarizerType,
  summaryLength: SummaryLength = 'medium',
): Promise<string> {
  if (type === 'abstractive') {
    const { data } = await apiClient.post<AbstractiveSummarizeResponse>(
      '/api/summarize/abstractive',
      { text, summary_length: summaryLength },
    )
    return data.summary
  }

  const file = new File([text], 'input.txt', { type: 'text/plain' })
  const result = await processDocument(file, 'extractive', 'keybert', summaryLength)
  return result.summary
}
