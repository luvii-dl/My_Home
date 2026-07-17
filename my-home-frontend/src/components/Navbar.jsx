import { useAuth } from '../auth/Auth'
import './Navbar.css'

const ROLE_LABELS = {
  property_owner: 'Property Owner',
  landlord:       'Landlord',
  tenant:         'Tenant',
}

const ROLE_COLORS = {
  property_owner: '#7B8BFF',
  landlord:       '#22C55E',
  tenant:         '#F59E0B',
}

export default function Navbar() {
  const { user, logout } = useAuth()

  return (
    <nav className="navbar">
      <div className="navbar-left">
        <div className="navbar-logo">
          <span className="logo-k">K</span>ABUO
        </div>
        <div className="navbar-divider" />
        <span className="navbar-subtitle">Property Management</span>
      </div>

      <div className="navbar-right">
        {user && (
          <>
            <div className="navbar-user">
              <div
                className="user-role-badge"
                style={{ color: ROLE_COLORS[user.role], borderColor: ROLE_COLORS[user.role] + '33' }}
              >
                {ROLE_LABELS[user.role]}
              </div>
              <div className="user-avatar">
                {user.name?.charAt(0).toUpperCase()}
              </div>
              <span className="user-name">{user.name}</span>
            </div>
            <button className="logout-btn" onClick={logout}>
              Sign Out
            </button>
          </>
        )}
      </div>
    </nav>
  )
}

