import { describe, expect, it, vi, beforeEach } from 'vitest'
import { fireEvent, render, screen, waitFor } from '@testing-library/react'
import { TagsPage } from './TagsPage'
import { generateTags } from '../api/tags'

vi.mock('../api/tags', () => ({
  generateTags: vi.fn(),
}))

describe('TagsPage', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('renders the tags form', () => {
    render(<TagsPage />)

    expect(screen.getByRole('heading', { name: /^tags$/i })).toBeInTheDocument()
    expect(screen.getByLabelText(/input text/i)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /generate tags/i })).toBeInTheDocument()
  })

  it('shows a loading indicator while generating tags', async () => {
    vi.mocked(generateTags).mockImplementation(
      () =>
        new Promise((resolve) =>
          setTimeout(
            () => resolve([{ keyword: 'nlp', score: 0.9 }]),
            100,
          ),
        ),
    )

    render(<TagsPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Natural language processing' },
    })
    fireEvent.click(screen.getByRole('button', { name: /generate tags/i }))

    expect(screen.getByRole('status')).toHaveTextContent(/generating tags/i)

    await waitFor(() => {
      expect(screen.getByText('nlp')).toBeInTheDocument()
      expect(screen.getByText('0.900')).toBeInTheDocument()
    })
  })

  it('shows generated tags after a successful response', async () => {
    vi.mocked(generateTags).mockResolvedValueOnce([
      { keyword: 'machine learning', score: 0.91 },
      { keyword: 'nlp', score: 0.84 },
    ])

    render(<TagsPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Machine learning is transforming NLP.' },
    })
    fireEvent.click(screen.getByRole('button', { name: /generate tags/i }))

    expect(await screen.findByText('machine learning')).toBeInTheDocument()
    expect(screen.getByText('0.910')).toBeInTheDocument()
    expect(screen.getByText('nlp')).toBeInTheDocument()
    expect(screen.getByText('0.840')).toBeInTheDocument()
  })

  it('shows an error message when tag generation fails', async () => {
    vi.mocked(generateTags).mockRejectedValueOnce(new Error('Tag generation failed'))

    render(<TagsPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Sample text' },
    })
    fireEvent.click(screen.getByRole('button', { name: /generate tags/i }))

    expect(await screen.findByRole('alert')).toHaveTextContent('Tag generation failed')
  })
})
