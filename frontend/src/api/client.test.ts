import { describe, expect, it, vi } from 'vitest'
import axios from 'axios'
import { apiClient } from './client'

vi.mock('axios', () => ({
  default: {
    create: vi.fn(() => ({
      post: vi.fn(),
      get: vi.fn(),
    })),
  },
}))

describe('apiClient', () => {
  it('creates an axios instance with the backend base URL', () => {
    expect(axios.create).toHaveBeenCalledWith({
      baseURL: 'http://localhost:8000',
    })
    expect(apiClient).toBeDefined()
  })
})
