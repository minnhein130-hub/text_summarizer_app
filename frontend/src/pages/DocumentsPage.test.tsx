import { describe, expect, it, vi, beforeEach } from 'vitest'
import { fireEvent, render, screen, waitFor } from '@testing-library/react'
import { DocumentsPage } from './DocumentsPage'
import { processDocument } from '../api/document'

vi.mock('../api/document', () => ({
  processDocument: vi.fn(),
}))

describe('DocumentsPage', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('renders the document processing form', () => {
    render(<DocumentsPage />)

    expect(screen.getByRole('heading', { name: /document processing/i })).toBeInTheDocument()
    expect(screen.getByLabelText(/upload file/i)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /process/i })).toBeInTheDocument()
  })

  it('shows a loading indicator while processing a document', async () => {
    vi.mocked(processDocument).mockImplementation(
      () =>
        new Promise((resolve) =>
          setTimeout(
            () =>
              resolve({
                filename: 'report.txt',
                text: 'Extracted content',
                summary: 'Short summary',
                tags: [{ keyword: 'report', score: 0.88 }],
              }),
            100,
          ),
        ),
    )

    render(<DocumentsPage />)

    const fileInput = screen.getByLabelText(/upload file/i)
    const file = new File(['Extracted content'], 'report.txt', { type: 'text/plain' })
    fireEvent.change(fileInput, { target: { files: [file] } })
    fireEvent.click(screen.getByRole('button', { name: /process/i }))

    expect(screen.getByRole('status')).toHaveTextContent(/processing document/i)

    await waitFor(() => {
      expect(screen.getByText('report.txt')).toBeInTheDocument()
      expect(screen.getByText('Extracted content')).toBeInTheDocument()
      expect(screen.getByText('Short summary')).toBeInTheDocument()
      expect(screen.getByText('report')).toBeInTheDocument()
    })
  })

  it('shows a success message after a successful document upload', async () => {
    vi.mocked(processDocument).mockResolvedValueOnce({
      filename: 'report.txt',
      text: 'Extracted content',
      summary: 'Short summary',
      tags: [{ keyword: 'report', score: 0.88 }],
    })

    render(<DocumentsPage />)

    const fileInput = screen.getByLabelText(/upload file/i)
    const file = new File(['Extracted content'], 'report.txt', { type: 'text/plain' })
    fireEvent.change(fileInput, { target: { files: [file] } })
    fireEvent.click(screen.getByRole('button', { name: /process/i }))

    expect(await screen.findByText(/document processed successfully/i)).toBeInTheDocument()
  })

  it('shows an error message when document processing fails', async () => {
    vi.mocked(processDocument).mockRejectedValueOnce(new Error('Unsupported file type'))

    render(<DocumentsPage />)

    const fileInput = screen.getByLabelText(/upload file/i)
    const file = new File(['content'], 'report.txt', { type: 'text/plain' })
    fireEvent.change(fileInput, { target: { files: [file] } })
    fireEvent.click(screen.getByRole('button', { name: /process/i }))

    expect(await screen.findByRole('alert')).toHaveTextContent('Unsupported file type')
  })
})
