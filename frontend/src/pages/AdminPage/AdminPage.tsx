import './AdminPage.css'
import Card from '../../components/Card/Card'

type AdminPageProps = {
  username: string
  role: string
}

export default function AdminPage({ username, role }: AdminPageProps) {
  return (
    <main className="admin-page">
      <section className="admin-hero">
        <p className="page-label">Администратор</p>
        <h2>Панель администратора</h2>
        <p>Привет, {username}. У тебя есть доступ к административным функциям.</p>
      </section>

      <section className="admin-widgets">
        <Card title="Роль">
          <p>{role || 'Не указана'}</p>
        </Card>

        <Card title="Управление">
          <p>Здесь можно реализовать проверку пользователей, аудит и управление доступом.</p>
        </Card>
      </section>
    </main>
  )
}
