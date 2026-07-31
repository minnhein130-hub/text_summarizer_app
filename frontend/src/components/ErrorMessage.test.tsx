import { describe, expect, it } from 'vitest'
import { render, screen } from '@testing-library/react'
import { ErrorMessage } from './ErrorMessage'

describe('ErrorMessage', () => {
  it('renders the error text', () => {
    render(<ErrorMessage message="Request failed" />)

    expect(screen.getByRole('alert')).toHaveTextContent('Request failed')
  })
})
