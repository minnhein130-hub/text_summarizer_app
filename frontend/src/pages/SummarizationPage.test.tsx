import { describe, expect, it, vi, beforeEach } from 'vitest'
import { fireEvent, render, screen, waitFor } from '@testing-library/react'
import { SummarizationPage } from './SummarizationPage'
import { summarizeText } from '../api/summarizer'

vi.mock('../api/summarizer', () => ({
  summarizeText: vi.fn(),
}))

describe('SummarizationPage', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('renders the summarization form', () => {
    render(<SummarizationPage />)

    expect(screen.getByRole('heading', { name: /summarization/i })).toBeInTheDocument()
    expect(screen.getByLabelText(/input text/i)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /summarize/i })).toBeInTheDocument()
  })

  it('shows a loading indicator while summarizing', async () => {
    vi.mocked(summarizeText).mockImplementation(
      () => new Promise((resolve) => setTimeout(() => resolve('Done'), 100)),
    )

    render(<SummarizationPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Sample text' },
    })
    fireEvent.click(screen.getByRole('button', { name: /summarize/i }))

    expect(screen.getByRole('status')).toHaveTextContent(/generating summary/i)

    await waitFor(() => {
      expect(screen.getByText('Done')).toBeInTheDocument()
    })
  })

  it('sends the selected summary length when generating a summary', async () => {
    vi.mocked(summarizeText).mockResolvedValueOnce('A concise summary')

    render(<SummarizationPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Sample text' },
    })
    fireEvent.change(screen.getByLabelText(/summary length/i), {
      target: { value: 'long' },
    })
    fireEvent.click(screen.getByRole('button', { name: /summarize/i }))

    await waitFor(() => {
      expect(summarizeText).toHaveBeenCalledWith('Sample text', 'extractive', 'long')
    })
  })

  it('shows a success message after a successful summary', async () => {
    vi.mocked(summarizeText).mockResolvedValueOnce('A concise summary')

    render(<SummarizationPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Sample text' },
    })
    fireEvent.click(screen.getByRole('button', { name: /summarize/i }))

    expect(await screen.findByText(/summary generated successfully/i)).toBeInTheDocument()
  })

  it('shows an error message when summarization fails', async () => {
    vi.mocked(summarizeText).mockRejectedValueOnce(new Error('Invalid request'))

    render(<SummarizationPage />)

    fireEvent.change(screen.getByLabelText(/input text/i), {
      target: { value: 'Sample text' },
    })
    fireEvent.click(screen.getByRole('button', { name: /summarize/i }))

    expect(await screen.findByRole('alert')).toHaveTextContent('Invalid request')
  })
})
