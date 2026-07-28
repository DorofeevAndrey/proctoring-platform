import keycloak from '../keycloak'
import API_BASE_URL from './baseURL'

export async function fetchCreateUsers() {
  const token = keycloak.token
  if (!token) {
    throw new Error('No token available')
  }

  const response = await fetch(`${API_BASE_URL}/api/users`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
  })

  if (!response.ok) {
    throw new Error('Failed to fetch users')
  }

  return response.json()
}
