import { apiClient } from './client'

export type SummarizerType = 'extractive' | 'abstractive'
export type SummaryLength = 'short' | 'medium' | 'long'
export type TaggerType = 'keybert' | 'yake' | 'rake'

export interface ParseDocumentResponse {
  filename: string
  content: string
}

export interface DocumentTag {
  keyword: string
  score: number
}

export interface ProcessDocumentResponse {
  filename: string
  text: string
  summary: string
  tags: DocumentTag[]
}

export async function parseDocument(file: File): Promise<ParseDocumentResponse> {
  const formData = new FormData()
  formData.append('file', file)

  const { data } = await apiClient.post<ParseDocumentResponse>('/api/document/parse', formData)
  return data
}

export async function processDocument(
  file: File,
  summarizerType: SummarizerType,
  taggerType: TaggerType,
  summaryLength: SummaryLength = 'medium',
): Promise<ProcessDocumentResponse> {
  const formData = new FormData()
  formData.append('file', file)
  formData.append('summarizer_type', summarizerType)
  formData.append('tagger_type', taggerType)
  formData.append('summary_length', summaryLength)

  const { data } = await apiClient.post<ProcessDocumentResponse>('/api/process-document', formData)
  return data
}
