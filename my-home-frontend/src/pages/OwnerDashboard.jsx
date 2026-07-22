import { useState, useEffect } from 'react'
import { useAuth } from '../auth/Auth'
import { Card, StatCard, Button, Input, Modal, Badge, TableRow, EmptyState, Loading, Alert, Tabs } from '../components/UI'

export default function OwnerDashboard() {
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
      setData(await apiFetch('/owners/dashboard'))
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const addLandlord = async () => {
    setError('')
    try {
      await apiFetch('/owners/landlords', { method: 'POST', headers: {
        'Content-type' : 'application/json'
      },
      body :  JSON.stringify(form)
     })
      setModal(false)
      setForm({})
      setSuccess('Landlord added successfully!')
      setTimeout(() => setSuccess(''), 3000)
      load()
    } catch (e) { setError(e.message) }
  }

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value })

  const TABS = [
    { key: 'overview',  label: 'Overview',  icon: '📊' },
    { key: 'landlords', label: 'Landlords', icon: '👔' },
    { key: 'buildings', label: 'Buildings', icon: '🏢' },
  ]

  if (loading) return <Loading />

  return (
    <div className="dashboard">

      {/* Page header */}
      <div className="page-header">
        <div>
          <h1 className="page-title">Good morning, {user?.name?.split(' ')[0]} 👋</h1>
          <p className="page-subtitle">Here's what's happening across your properties</p>
        </div>
        <Button onClick={() => setModal(true)}>+ Add Landlord</Button>
      </div>

      <Alert message={success} type="success" />
      <Alert message={error}   type="error" />

      {/* Stats */}
      <div className="stats-grid">
        <StatCard icon="👔" label="Total Landlords" value={data?.stats?.total_landlords ?? 0} color="var(--accent-light)" />
        <StatCard icon="🏢" label="Buildings"       value={data?.stats?.total_buildings  ?? 0} color="var(--success)" />
        <StatCard icon="🚪" label="Total Units"     value={data?.stats?.total_units       ?? 0} color="var(--warning)" />
        <StatCard icon="👥" label="Total Tenants"   value={data?.stats?.total_tenants     ?? 0} color="#A78BFA" />
      </div>

      {/* Tabs */}
      <Tabs tabs={TABS} active={tab} onChange={setTab} />

      {/* Overview */}
      {tab === 'overview' && (
        <div className="grid-2">
          <Card>
            <h3 className="section-title">My Landlords</h3>
            {!data?.landlords?.length
              ? <EmptyState message="No landlords yet. Add one to get started." icon="👔" />
              : data.landlords.map(l => (
                <TableRow key={l.id}>
                  <div className="row-left">
                    <div className="row-avatar">{l.name?.charAt(0)}</div>
                    <div>
                      <div className="row-name">{l.name}</div>
                      <div className="row-sub">{l.email}</div>
                    </div>
                  </div>
                  <Badge text={l.phone} color="blue" />
                </TableRow>
              ))
            }
          </Card>
          <Card>
            <h3 className="section-title">My Buildings</h3>
            {!data?.buildings?.length
              ? <EmptyState message="No buildings yet." icon="🏢" />
              : data.buildings.map(b => (
                <TableRow key={b.id}>
                  <div>
                    <div className="row-name">{b.name}</div>
                    <div className="row-sub">{b.address}</div>
                  </div>
                  <Badge text={`${b.unit_count} units`} color="green" />
                </TableRow>
              ))
            }
          </Card>
        </div>
      )}

      {/* Landlords tab */}
      {tab === 'landlords' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">All Landlords</h3>
            <Button size="sm" onClick={() => setModal(true)}>+ Add</Button>
          </div>
          {!data?.landlords?.length
            ? <EmptyState message="No landlords yet." icon="👔" />
            : data.landlords.map(l => (
              <TableRow key={l.id}>
                <div className="row-left">
                  <div className="row-avatar">{l.name?.charAt(0)}</div>
                  <div>
                    <div className="row-name">{l.name}</div>
                    <div className="row-sub">{l.email} · {l.phone}</div>
                  </div>
                </div>
                <Badge text="Active" color="green" />
              </TableRow>
            ))
          }
        </Card>
      )}

      {/* Buildings tab */}
      {tab === 'buildings' && (
        <Card>
          <h3 className="section-title">All Buildings</h3>
          {!data?.buildings?.length
            ? <EmptyState message="No buildings yet." icon="🏢" />
            : data.buildings.map(b => (
              <TableRow key={b.id}>
                <div>
                  <div className="row-name">{b.name}</div>
                  <div className="row-sub">{b.address}</div>
                </div>
                <Badge text={`${b.unit_count} units`} color="green" />
              </TableRow>
            ))
          }
        </Card>
      )}

      {/* Add Landlord Modal */}
      {modal && (
        <Modal title="Add New Landlord" onClose={() => { setModal(false); setForm({}); setError('') }}>
          <Input label="Full Name"    value={form.name     || ''} onChange={update('name')}     placeholder="Grace Wanjiku" />
          <Input label="Email"        type="email" value={form.email    || ''} onChange={update('email')}    placeholder="grace@example.com" />
          <Input label="Phone"        value={form.phone    || ''} onChange={update('phone')}    placeholder="0712 000 001" />
          <Input label="Password"     type="password" value={form.password || ''} onChange={update('password')} placeholder="Set a password" />
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(false)}>Cancel</Button>
            <Button onClick={addLandlord}>Add Landlord</Button>
          </div>
        </Modal>
      )}
    </div>
  )
}