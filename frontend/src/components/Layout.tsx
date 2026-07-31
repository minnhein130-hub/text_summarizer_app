import { NavLink } from 'react-router-dom'
import type { ReactNode } from 'react'

type LayoutProps = {
  children: ReactNode
}

const links = [
  { to: '/', label: 'Home' },
  { to: '/summarize', label: 'Summarization' },
  { to: '/tags', label: 'Tags' },
  { to: '/documents', label: 'Documents' },
  { to: '/about', label: 'About' },
]

export function Layout({ children }: LayoutProps) {
  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">AI-powered workspace</p>
          <h1>Text Summarizer</h1>
          <p className="header-copy">
            A polished interface shell for summarizing text, generating tags, and
            processing documents.
          </p>
        </div>
        <nav className="top-nav" aria-label="Primary navigation">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              className={({ isActive }) =>
                `nav-link${isActive ? ' nav-link-active' : ''}`
              }
            >
              {link.label}
            </NavLink>
          ))}
        </nav>
      </header>

      <main className="app-main">{children}</main>

      <footer className="app-footer">
        <p>Frontend foundation ready for backend integration.</p>
      </footer>
    </div>
  )
}
