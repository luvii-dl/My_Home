import { useState, useEffect } from 'react'
import { useAuth } from '../auth/Auth'
import { Card, StatCard, Button, Input, Textarea, Modal, Badge, TableRow, EmptyState, Loading, Alert, Tabs } from '../components/UI'
import './Dashboard.css'

export default function TenantDashboard() {
  const { apiFetch, user } = useAuth()
  const [data,    setData]    = useState(null)
  const [tab,     setTab]     = useState('overview')
  const [modal,   setModal]   = useState(false)
  const [form,    setForm]    = useState({})
  const [error,   setError]   = useState('')
  const [success, setSuccess] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => { load() }, [])

  const load = async () => {
    try {
      setLoading(true)
      setData(await apiFetch('/tenants/me'))
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const submitIssue = async () => {
    setError('')
    try {
      await apiFetch('/issues/', { method: 'POST', body: JSON.stringify(form) })
      setModal(false)
      setForm({})
      setSuccess('Issue reported successfully!')
      setTimeout(() => setSuccess(''), 3000)
      load()
    } catch (e) { setError(e.message) }
  }

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value })

  const TABS = [
    { key: 'overview', label: 'Overview',        icon: '📊' },
    { key: 'payments', label: 'Payment History', icon: '💳' },
    { key: 'issues',   label: 'My Issues',       icon: '🔧' },
  ]

  if (loading) return <Loading />

  const { tenant, payments = [], issues = [] } = data || {}
  const totalPaid   = payments.filter(p => p.status === 'paid').reduce((s, p) => s + Number(p.amount_paid), 0)
  const openIssues  = issues.filter(i => i.status === 'open').length

  return (
    <div className="dashboard">

      {/* Page header with unit info */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Hello, {user?.name?.split(' ')[0]} 👋</h1>
          <p className="page-subtitle">
            {tenant?.building_name} · Unit {tenant?.unit_number}
          </p>
        </div>
        <Button onClick={() => setModal(true)}>+ Report Issue</Button>
      </div>

      <Alert message={success} type="success" />
      <Alert message={error}   type="error" />

      {/* Stats */}
      <div className="stats-grid stats-grid--3">
        <StatCard icon="💳" label="Total Payments"   value={payments.length}                             color="var(--accent-light)" />
        <StatCard icon="💰" label="Total Paid (KES)" value={`${totalPaid.toLocaleString()}`}            color="var(--success)" />
        <StatCard icon="⚠️" label="Open Issues"      value={openIssues}                                  color="var(--warning)" />
      </div>

      <Tabs tabs={TABS} active={tab} onChange={setTab} />

      {/* Overview */}
      {tab === 'overview' && (
        <div className="grid-2">
          <Card>
            <h3 className="section-title">Recent Payments</h3>
            {!payments.length
              ? <EmptyState message="No payments yet" icon="💳" />
              : payments.slice(0, 5).map(p => (
                <TableRow key={p.id}>
                  <div>
                    <div className="row-name">KES {Number(p.amount_paid).toLocaleString()}</div>
                    <div className="row-sub">{new Date(p.payment_date).toLocaleDateString()}</div>
                  </div>
                  <Badge text={p.status} color={p.status === 'paid' ? 'green' : 'yellow'} />
                </TableRow>
              ))
            }
          </Card>
          <Card>
            <div className="card-header">
              <h3 className="section-title">My Issues</h3>
              <Button size="sm" onClick={() => setModal(true)}>+ Report</Button>
            </div>
            {!issues.length
              ? <EmptyState message="No issues reported" icon="✅" />
              : issues.slice(0, 5).map(i => (
                <TableRow key={i.id}>
                  <div>
                    <div className="row-name">{i.title}</div>
                    <div className="row-sub">{new Date(i.created_at).toLocaleDateString()}</div>
                  </div>
                  <Badge text={i.status} color={i.status === 'open' ? 'yellow' : 'green'} />
                </TableRow>
              ))
            }
          </Card>
        </div>
      )}

      {/* Payment history */}
      {tab === 'payments' && (
        <Card>
          <h3 className="section-title">Payment History</h3>
          {!payments.length
            ? <EmptyState message="No payments yet" icon="💳" />
            : payments.map(p => (
              <TableRow key={p.id}>
                <div>
                  <div className="row-name">{p.receipt_number}</div>
                  <div className="row-sub">{new Date(p.payment_date).toLocaleDateString()}</div>
                </div>
                <div className="row-right">
                  <span className="amount-text">KES {Number(p.amount_paid).toLocaleString()}</span>
                  <Badge text={p.status} color={p.status === 'paid' ? 'green' : 'yellow'} />
                </div>
              </TableRow>
            ))
          }
        </Card>
      )}

      {/* Issues */}
      {tab === 'issues' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">My Reported Issues</h3>
            <Button size="sm" onClick={() => setModal(true)}>+ Report Issue</Button>
          </div>
          {!issues.length
            ? <EmptyState message="No issues reported yet" icon="✅" />
            : issues.map(i => (
              <TableRow key={i.id}>
                <div>
                  <div className="row-name">{i.title}</div>
                  <div className="row-sub">{i.description}</div>
                  <div className="row-sub" style={{ marginTop: 4 }}>
                    {new Date(i.created_at).toLocaleDateString()}
                  </div>
                </div>
                <Badge text={i.status} color={i.status === 'open' ? 'yellow' : 'green'} />
              </TableRow>
            ))
          }
        </Card>
      )}

      {/* Report Issue Modal */}
      {modal && (
        <Modal title="Report an Issue" onClose={() => { setModal(false); setForm({}); setError('') }}>
          <Input
            label="Issue Title"
            value={form.title || ''}
            onChange={update('title')}
            placeholder="e.g. Leaking pipe in bathroom"
          />
          <Textarea
            label="Description"
            value={form.description || ''}
            onChange={update('description')}
            placeholder="Describe the problem in detail..."
            rows={4}
          />
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(false)}>Cancel</Button>
            <Button onClick={submitIssue}>Submit Issue</Button>
          </div>
        </Modal>
      )}
    </div>
  )
}