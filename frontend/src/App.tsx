import { useEffect, useState } from 'react'
import { fetchCreateUsers } from './api/createUser'
import keycloak from './keycloak'
import AdminPage from './pages/AdminPage/AdminPage'
import UserPage from './pages/UserPage/UserPage'
import LogoutButton from './components/LogoutButton/LogoutButton'
import './App.css'

type UserData = {
  id: number
  keycloak_id: string
  username: string
  first_name?: string | null
  last_name?: string | null
  email?: string | null
  role: string
}

function App() {
  const [ready, setReady] = useState(false)
  const [userData, setUserData] = useState<UserData | null>(null)
  const [authenticated, setAuthenticated] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    keycloak
      .init({
        onLoad: 'login-required',
        pkceMethod: 'S256',
      })
      .then(async (auth) => {
        setAuthenticated(auth)
        if (auth) {
          try {
            const data = await fetchCreateUsers()
            setUserData(data)
          } catch (fetchError) {
            console.error('Failed to sync user with backend', fetchError)
            setError('Не удалось получить профиль пользователя с сервера.')
          }
        }
        setReady(true)
      })
      .catch((authError) => {
        console.error('Keycloak init failed', authError)
        setError('Ошибка авторизации.')
        setReady(true)
      })
  }, [])

  const username = userData?.username || keycloak.tokenParsed?.preferred_username || keycloak.tokenParsed?.name || 'user'
  const role = userData?.role ?? 'employee'
  const isAdmin = role === 'admin'

  if (!ready) {
    return <div className="loading-state">Проверяем авторизацию...</div>
  }

  if (!authenticated) {
    return <div className="loading-state">Перенаправляем в Keycloak...</div>
  }

  // if (error) {
  //   return <div className="error-state">{error}</div>
  // }

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <p className="app-label">Proctoring Platform</p>
          <h1 className="app-title">Добро пожаловать, {username}</h1>
        </div>
        <LogoutButton onClick={() => keycloak.logout()} />
      </header>

      {isAdmin ? (
        <AdminPage username={username} role={role} />
      ) : (
        <UserPage username={username} role={role} />
      )}
    </div>
  )
}

export default App
