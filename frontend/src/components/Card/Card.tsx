import './Card.css'

type CardProps = {
  title: string
  children: React.ReactNode
}

export default function Card({ title, children }: CardProps) {
  return (
    <section className="card">
      <div className="card-title">{title}</div>
      <div className="card-content">{children}</div>
    </section>
  )
}
