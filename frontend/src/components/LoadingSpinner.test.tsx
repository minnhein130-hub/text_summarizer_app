import { describe, expect, it } from 'vitest'
import { render, screen } from '@testing-library/react'
import { LoadingSpinner } from './LoadingSpinner'

describe('LoadingSpinner', () => {
  it('renders the loading label', () => {
    render(<LoadingSpinner label="Generating summary..." />)

    expect(screen.getByRole('status')).toHaveTextContent('Generating summary...')
  })
})
