import './UserPage.css'
import Card from '../../components/Card/Card'

type UserPageProps = {
  username: string
  role: string
}

export default function UserPage({ username, role }: UserPageProps) {
  return (
    <main className="user-page">
      <section className="user-hero">
        <p className="page-label">Пользователь</p>
        <h2>Панель пользователя</h2>
        <p>Привет, {username}. Здесь отображается твоя роль и пользовательские функции.</p>
      </section>

      <section className="user-widgets">
        <Card title="Информация">
          <p>Вы вошли как обычный пользователь.</p>
        </Card>

        <Card title="Роль">
          <p>{role || 'Не указана'}</p>
        </Card>
      </section>
    </main>
  )
}
