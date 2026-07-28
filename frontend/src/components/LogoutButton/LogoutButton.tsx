import './LogoutButton.css'

type LogoutButtonProps = {
  onClick: () => void
}

export default function LogoutButton({ onClick }: LogoutButtonProps) {
  return (
    <button className="logout-button" onClick={onClick}>
      Выйти
    </button>
  )
}
