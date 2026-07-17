import './UI.css'

// BUTTON 
export function Button({ children, variant = 'primary', size = 'md', onClick, disabled, type = 'button', fullWidth }) {
  return (
    <button
      type={type}
      className={`btn btn--${variant} btn--${size} ${fullWidth ? 'btn--full' : ''}`}
      onClick={onClick}
      disabled={disabled}
    >
      {children}
    </button>
  )
}

// INPUT
export function Input({ label, type = 'text', value, onChange, placeholder, error }) {
  return (
    <div className="input-group">
      {label && <label className="input-label">{label}</label>}
      <input
        className={`input ${error ? 'input--error' : ''}`}
        type={type}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
      />
      {error && <span className="input-error">{error}</span>}
    </div>
  )
}

// SELECT
export function Select({ label, value, onChange, children }) {
  return (
    <div className="input-group">
      {label && <label className="input-label">{label}</label>}
      <select className="input select" value={value} onChange={onChange}>
        {children}
      </select>
    </div>
  )
}

// TEXT AREA
export function Textarea({ label, value, onChange, placeholder, rows = 4 }) {
  return (
    <div className="input-group">
      {label && <label className="input-label">{label}</label>}
      <textarea
        className="input textarea"
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        rows={rows}
      />
    </div>
  )
}

// CARD 
export function Card({ children, className = '' }) {
  return <div className={`card ${className}`}>{children}</div>
}

// STAT CARD
export function StatCard({ label, value, color, icon }) {
  return (
    <div className="stat-card">
      {icon && <div className="stat-icon">{icon}</div>}
      <div className="stat-value" style={{ color }}>{value}</div>
      <div className="stat-label">{label}</div>
    </div>
  )
}

// BADGE
export function Badge({ text, color }) {
  const colors = {
    green:  { bg: 'rgba(34,197,94,0.12)',  text: '#22C55E' },
    yellow: { bg: 'rgba(245,158,11,0.12)', text: '#F59E0B' },
    red:    { bg: 'rgba(239,68,68,0.12)',  text: '#EF4444' },
    blue:   { bg: 'rgba(91,110,245,0.12)', text: '#7B8BFF' },
    gray:   { bg: 'rgba(139,146,184,0.12)',text: '#8B92B8' },
  }
  const c = colors[color] || colors.gray
  return (
    <span className="badge" style={{ backgroundColor: c.bg, color: c.text }}>
      {text}
    </span>
  )
}

// MODAL
export function Modal({ title, onClose, children }) {
  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={e => e.stopPropagation()}>
        <div className="modal-header">
          <h3 className="modal-title">{title}</h3>
          <button className="modal-close" onClick={onClose}>✕</button>
        </div>
        <div className="modal-body">{children}</div>
      </div>
    </div>
  )
}

// TABLE ROW
export function TableRow({ children }) {
  return <div className="table-row">{children}</div>
}

// EMPTY STATE
export function EmptyState({ message, icon = '📭' }) {
  return (
    <div className="empty-state">
      <div className="empty-icon">{icon}</div>
      <div className="empty-message">{message}</div>
    </div>
  )
}

// LOADING 
export function Loading() {
  return (
    <div className="loading">
      <div className="spinner" />
    </div>
  )
}

// ALERT 
export function Alert({ message, type = 'error' }) {
  if (!message) return null
  return <div className={`alert alert--${type}`}>{message}</div>
}

// TABS 
export function Tabs({ tabs, active, onChange }) {
  return (
    <div className="tabs">
      {tabs.map(tab => (
        <button
          key={tab.key}
          className={`tab ${active === tab.key ? 'tab--active' : ''}`}
          onClick={() => onChange(tab.key)}
        >
          {tab.icon && <span className="tab-icon">{tab.icon}</span>}
          {tab.label}
        </button>
      ))}
    </div>
  )
}