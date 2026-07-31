import type { Tag } from '../api/tags'

type TagListProps = {
  tags: Tag[]
}

export function TagList({ tags }: TagListProps) {
  if (tags.length === 0) {
    return <p className="muted-text">No tags generated.</p>
  }

  return (
    <ul className="tag-list" aria-label="Generated tags">
      {tags.map((tag) => (
        <li key={`${tag.keyword}-${tag.score}`} className="tag-item">
          <span className="tag-keyword">{tag.keyword}</span>
          <span className="tag-score">{tag.score.toFixed(3)}</span>
        </li>
      ))}
    </ul>
  )
}
