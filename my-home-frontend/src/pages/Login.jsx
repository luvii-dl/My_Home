import { useState } from 'react'
import { useAuth } from '../auth/Auth'
import { Button, Input, Alert } from '../components/UI'
import './Login.css'

export default function Login() {
  const { login, register } = useAuth()
  const [mode,    setMode]    = useState('login')
  const [form,    setForm]    = useState({ name: '', email: '', phone: '', password: '' })
  const [error,   setError]   = useState('')
  const [loading, setLoading] = useState(false)

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value })

  const submit = async () => {
    setError('')
    setLoading(true)
    try {
      if (mode === 'login') await login(form.email, form.password)
      else                  await register(form)
    } catch (e) {
      setError(e.message)
    }
    setLoading(false)
  }

  const handleKey = (e) => { if (e.key === 'Enter') submit() }

  return (
    <div className="login-page">

      {/* Left panel — branding */}
      <div className="login-left">
        <div className="login-brand">
          <div className="brand-logo">My Home</div>
          <p className="brand-tagline">
            The modern platform for property owners, landlords and tenants.
          </p>
        </div>
      
        <div className="login-dots">
          {[...Array(6)].map((_, i) => <div key={i} className="dot" />)}
        </div>
      </div>

      {/* Right panel — form */}
      <div className="login-right">
        <div className="login-form-wrap">

          <div className="login-header">
            <h1 className="login-title">
              {mode === 'login' ? 'Welcome back' : 'Get started'}
            </h1>
            <p className="login-desc">
              {mode === 'login'
                ? 'Sign in to your My Home account account'
                : 'Create a Property Owner account'}
            </p>
          </div>

          <div className="login-toggle">
            <button
              className={`toggle-btn ${mode === 'login' ? 'toggle-btn--active' : ''}`}
              onClick={() => { setMode('login'); setError('') }}
            >
              Sign In
            </button>
            <button
              className={`toggle-btn ${mode === 'register' ? 'toggle-btn--active' : ''}`}
              onClick={() => { setMode('register'); setError('') }}
            >
              Register
            </button>
          </div>

          <Alert message={error} type="error" />

          {mode === 'register' && (
            <>
              <Input label="Full Name"     value={form.name}  onChange={update('name')}  placeholder="John Kamau" />
              <Input label="Phone Number"  value={form.phone} onChange={update('phone')} placeholder="0712 345 678" />
            </>
          )}

          <Input label="Email Address" type="email"    value={form.email}    onChange={update('email')}    placeholder="you@example.com" />
          <Input label="Password"      type="password" value={form.password} onChange={update('password')} placeholder="••••••••" onKeyDown={handleKey} />

          <Button onClick={submit} disabled={loading} size="lg">
            {loading ? 'Please wait...' : mode === 'login' ? 'Sign In' : 'Create Account'}
          </Button>

          {mode === 'login' && (
            <p className="login-hint">
              Landlords and tenants are added by their respective managers.
            </p>
          )}

        </div>
      </div>
    </div>
  )
}