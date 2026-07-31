import { describe, expect, it } from 'vitest'
import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { Layout } from './components/Layout'

describe('Layout', () => {
  it('renders the navigation and headline', () => {
    render(
      <MemoryRouter>
        <Layout>
          <div>Content</div>
        </Layout>
      </MemoryRouter>,
    )

    expect(screen.getByRole('heading', { name: /text summarizer/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /summarization/i })).toBeInTheDocument()
    expect(screen.getByText(/frontend foundation ready/i)).toBeInTheDocument()
  })
})
