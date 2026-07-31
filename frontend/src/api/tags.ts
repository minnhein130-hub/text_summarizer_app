import { apiClient } from './client'

export type TaggerBackend = 'keybert' | 'yake' | 'rake'

export interface Tag {
  keyword: string
  score: number
}

interface GenerateTagsResponse {
  tags: [string, number][]
}

export async function generateTags(
  text: string,
  backend: TaggerBackend,
  topN = 5,
): Promise<Tag[]> {
  const { data } = await apiClient.post<GenerateTagsResponse>('/api/tags/generate', {
    text,
    backend,
    top_n: topN,
  })

  return data.tags.map(([keyword, score]) => ({ keyword, score }))
}
