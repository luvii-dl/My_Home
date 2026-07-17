import { createContext, useContext, useState, useEffect } from "react"

const API = "http://127.0.0.1:5000/api"
const AuthContext = createContext(null)

export const useAuth = () => useContext(AuthContext)

export function AuthProvider({ children }) {
  const [user,  setUser]  = useState(null)
  const [token, setToken] = useState(localStorage.getItem("MyHome_token"))
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const saved = localStorage.getItem("MyHome_user")
    if (saved && token) setUser(JSON.parse(saved))
    setLoading(false)
  }, [])

  const login = async (email, password) => {
    const res  = await fetch(`${API}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    })
    const data = await res.json()
    if (!res.ok) throw new Error(data.error)
    localStorage.setItem("MyHome_token", data.token)
    localStorage.setItem("MyHome_user",  JSON.stringify(data.user))
    setToken(data.token)
    setUser(data.user)
    return data.user
  }

  const register = async (form) => {
    const res  = await fetch(`${API}/auth/register/owner`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    })
    const data = await res.json()
    if (!res.ok) throw new Error(data.error)
    localStorage.setItem("MyHome_token", data.token)
    localStorage.setItem("MyHome_user",  JSON.stringify(data.user))
    setToken(data.token)
    setUser(data.user)
  }

  const logout = () => {
    localStorage.removeItem("MyHome_token")
    localStorage.removeItem("MyHome_user")
    setToken(null)
    setUser(null)
  }

  const apiFetch = async (path, options = {}) => {
    const res = await fetch(`${API}${path}`, {
      ...options,
      headers: {
        "Content-Type":  "application/json",
        "Authorization": `Bearer ${token}`,
        ...options.headers,
      },
    })
    const data = await res.json()
    if (!res.ok) throw new Error(data.error || "Request failed")
    return data
  }

  return (
    <AuthContext.Provider value={{ user, token, loading, login, logout, register, apiFetch }}>
      {children}
    </AuthContext.Provider>
  )
}