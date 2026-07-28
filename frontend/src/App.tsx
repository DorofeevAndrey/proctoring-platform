import { useEffect, useState } from 'react'
import { fetchCreateUsers } from './api/createUser'
import keycloak from './keycloak'
import './App.css'

function App() {
  const [ready, setReady] = useState(false)
  const [authenticated, setAuthenticated] = useState(false)
  const [username, setUsername] = useState('')

  useEffect(() => {
    keycloak
      .init({
        onLoad: 'login-required',
        pkceMethod: 'S256',
      })
      .then(async (auth) => {
        setAuthenticated(auth)
        if (auth) {
          setUsername(keycloak.tokenParsed?.preferred_username || 'user')
          console.log(keycloak.token)
          localStorage
          try {
            const data = await fetchCreateUsers()
            console.log(data)
          } catch (error) {
            console.error('Failed to fetch protected data', error)
          }
        }
        setReady(true)
      })
      .catch((error) => {
        console.error('Keycloak init failed', error)
        setReady(true)
      })
  }, [])

  if (!ready) {
    return <div>Проверяем авторизацию...</div>
  }

  if (!authenticated) {
    return <div>Перенаправляем в Keycloak...</div>
  }

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif' }}>
      <h1>Proctoring Platform</h1>
      <p>Пользователь авторизован.</p>
      <p>Добро пожаловать, {username}</p>
      <button onClick={() => keycloak.logout()}>Выйти</button>

    </div>
  )
}

export default App
