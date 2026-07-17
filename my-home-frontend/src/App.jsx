import { AuthProvider, useAuth } from './auth/Auth'
import Navbar from './components/Navbar'
import Login from './pages/Login'
import OwnerDashboard from './pages/OwnerDashboard'
import LandlordDashboard from './pages/LandlordDashboard'
import TenantDashboard from './pages/TenantDashboard'
import { Loading } from './components/UI'
import './styles/global.css'

function AppShell() {
  const { user, loading } = useAuth()

  if (loading) return <Loading />
  if (!user)   return <Login />

  return (
    <>
      <Navbar />
      {user.role === 'property_owner' && <OwnerDashboard />}
      {user.role === 'landlord'       && <LandlordDashboard />}
      {user.role === 'tenant'         && <TenantDashboard />}
    </>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <AppShell />
    </AuthProvider>
  )
}
