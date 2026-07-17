import { useState, useEffect } from 'react'
import { useAuth } from '../auth/Auth'
import { Card, StatCard, Button, Input, Select, Modal, Badge, TableRow, EmptyState, Loading, Alert, Tabs } from '../components/UI'
import './Dashboard.css'

export default function LandlordDashboard() {
  const { apiFetch, user } = useAuth()
  const [data,    setData]    = useState(null)
  const [tab,     setTab]     = useState('overview')
  const [modal,   setModal]   = useState(null)
  const [form,    setForm]    = useState({})
  const [error,   setError]   = useState('')
  const [success, setSuccess] = useState('')
  const [loading, setLoading] = useState(true)
  const [units,   setUnits]   = useState([])
  const [tenants, setTenants] = useState([])

  useEffect(() => { load() }, [])

  const load = async () => {
    try {
      setLoading(true)
      setData(await apiFetch('/landlords/dashboard'))
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const openTenantModal = async () => {
    setModal('tenant')
    const buildings = await apiFetch('/buildings/')
    let allUnits = []
    for (const b of buildings) {
      const u = await apiFetch(`/buildings/${b.id}/units`)
      allUnits = [...allUnits, ...u.filter(x => x.status === 'vacant')]
    }
    setUnits(allUnits)
  }

  const openPaymentModal = async () => {
    setModal('payment')
    const list = await apiFetch('/tenants/')
    setTenants(list)
  }

  const addBuilding = async () => {
    setError('')
    try {
      await apiFetch('/landlords/buildings', { method: 'POST', body: JSON.stringify(form) })
      done('Building added!')
    } catch (e) { setError(e.message) }
  }

  const addUnit = async () => {
    setError('')
    try {
      await apiFetch('/units/', { method: 'POST', body: JSON.stringify(form) })
      done('Unit added!')
    } catch (e) { setError(e.message) }
  }

  const addTenant = async () => {
    setError('')
    try {
      await apiFetch('/landlords/tenants', { method: 'POST', body: JSON.stringify(form) })
      done('Tenant added!')
    } catch (e) { setError(e.message) }
  }

  const recordPayment = async () => {
    setError('')
    try {
      await apiFetch('/payments/', { method: 'POST', body: JSON.stringify(form) })
      done('Payment recorded!')
    } catch (e) { setError(e.message) }
  }

  const resolveIssue = async (id) => {
    await apiFetch(`/landlords/issues/${id}`, { method: 'PATCH', body: JSON.stringify({ status: 'resolved' }) })
    load()
  }

  const done = (msg) => {
    setModal(null); setForm({}); setError('')
    setSuccess(msg); setTimeout(() => setSuccess(''), 3000)
    load()
  }

  const pickTenant = (id) => {
    const t = tenants.find(x => x.id === parseInt(id))
    if (t) setForm({ ...form, tenant_id: t.id, unit_id: t.unit_id, landlord_id: user.id })
  }

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value })

  const TABS = [
    { key: 'overview',  label: 'Overview',  icon: '📊' },
    { key: 'buildings', label: 'Buildings', icon: '🏢' },
    { key: 'units',     label: 'Units',     icon: '🚪' },
    { key: 'tenants',   label: 'Tenants',   icon: '👥' },
    { key: 'payments',  label: 'Payments',  icon: '💳' },
    { key: 'issues',    label: 'Issues',    icon: '🔧' },
  ]

  if (loading) return <Loading />

  return (
    <div className="dashboard">
      <div className="page-header">
        <div>
          <h1 className="page-title">Hello, {user?.name?.split(' ')[0]} 👋</h1>
          <p className="page-subtitle">Manage your properties and tenants</p>
        </div>
        <div className="header-actions">
          <Button variant="ghost" size="sm" onClick={() => setModal('building')}>+ Building</Button>
          <Button variant="ghost" size="sm" onClick={() => setModal('unit')}>+ Unit</Button>
          <Button size="sm" onClick={openTenantModal}>+ Tenant</Button>
        </div>
      </div>

      <Alert message={success} type="success" />
      <Alert message={error}   type="error" />

      {/* Stats */}
      <div className="stats-grid">
        <StatCard icon="🏢" label="Buildings"   value={data?.stats?.total_buildings ?? 0} color="var(--accent-light)" />
        <StatCard icon="🚪" label="Units"       value={data?.stats?.total_units     ?? 0} color="var(--success)" />
        <StatCard icon="👥" label="Tenants"     value={data?.stats?.total_tenants   ?? 0} color="var(--warning)" />
        <StatCard icon="⚠️" label="Open Issues" value={data?.stats?.open_issues     ?? 0} color="var(--danger)" />
      </div>

      <Tabs tabs={TABS} active={tab} onChange={setTab} />

      {/* Overview */}
      {tab === 'overview' && (
        <div className="grid-2">
          <Card>
            <h3 className="section-title">Recent Payments</h3>
            {!data?.recent_payments?.length
              ? <EmptyState message="No payments yet" icon="💳" />
              : data.recent_payments.map(p => (
                <TableRow key={p.id}>
                  <div>
                    <div className="row-name">{p.tenant_name}</div>
                    <div className="row-sub">{p.receipt_number}</div>
                  </div>
                  <div className="row-right">
                    <div className="amount-text">KES {Number(p.amount_paid).toLocaleString()}</div>
                    <Badge text={p.status} color={p.status === 'paid' ? 'green' : 'yellow'} />
                  </div>
                </TableRow>
              ))
            }
          </Card>
          <Card>
            <h3 className="section-title">Open Issues</h3>
            {!data?.open_issues?.length
              ? <EmptyState message="No open issues 🎉" icon="✅" />
              : data.open_issues.map(i => (
                <TableRow key={i.id}>
                  <div>
                    <div className="row-name">{i.title}</div>
                    <div className="row-sub">{i.tenant_name} · {i.building_name}</div>
                  </div>
                  <Button size="sm" variant="ghost" onClick={() => resolveIssue(i.id)}>Resolve</Button>
                </TableRow>
              ))
            }
          </Card>
        </div>
      )}

      {/* Buildings */}
      {tab === 'buildings' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">Buildings</h3>
            <Button size="sm" onClick={() => setModal('building')}>+ Add Building</Button>
          </div>
          {!data?.buildings?.length
            ? <EmptyState message="No buildings yet" icon="🏢" />
            : data.buildings.map(b => (
              <TableRow key={b.id}>
                <div className="row-left">
                  <div className="row-icon">🏢</div>
                  <div>
                    <div className="row-name">{b.name}</div>
                    <div className="row-sub">{b.address}</div>
                  </div>
                </div>
                <Badge text={`${b.unit_count} units`} color="blue" />
              </TableRow>
            ))
          }
        </Card>
      )}

      {/* Units */}
      {tab === 'units' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">Units</h3>
            <Button size="sm" onClick={() => setModal('unit')}>+ Add Unit</Button>
          </div>
          <UnitsList apiFetch={apiFetch} buildings={data?.buildings || []} />
        </Card>
      )}

      {/* Tenants */}
      {tab === 'tenants' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">Tenants</h3>
            <Button size="sm" onClick={openTenantModal}>+ Add Tenant</Button>
          </div>
          <TenantsList apiFetch={apiFetch} />
        </Card>
      )}

      {/* Payments */}
      {tab === 'payments' && (
        <Card>
          <div className="card-header">
            <h3 className="section-title">Rent Payments</h3>
            <Button size="sm" onClick={openPaymentModal}>+ Record</Button>
          </div>
          <PaymentsList apiFetch={apiFetch} />
        </Card>
      )}

      {/* Issues */}
      {tab === 'issues' && (
        <Card>
          <h3 className="section-title">All Issues</h3>
          <IssuesList apiFetch={apiFetch} onResolve={resolveIssue} />
        </Card>
      )}

      {/* MODAL */}

      {modal === 'building' && (
        <Modal title="Add New Building" onClose={() => { setModal(null); setForm({}); setError('') }}>
          <Input label="Building Name" value={form.name    || ''} onChange={update('name')}    placeholder="Sunset Apartments" />
          <Input label="Address"       value={form.address || ''} onChange={update('address')} placeholder="Ngong Road, Nairobi" />
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(null)}>Cancel</Button>
            <Button onClick={addBuilding}>Add Building</Button>
          </div>
        </Modal>
      )}

      {modal === 'unit' && (
        <Modal title="Add New Unit" onClose={() => { setModal(null); setForm({}); setError('') }}>
          <Select label="Building" value={form.building_id || ''} onChange={update('building_id')}>
            <option value="">Select building...</option>
            {data?.buildings?.map(b => <option key={b.id} value={b.id}>{b.name}</option>)}
          </Select>
          <Input label="Unit Number" value={form.unit_number || ''} onChange={update('unit_number')} placeholder="A1, B2, 101..." />
          <Select label="Status" value={form.status || 'vacant'} onChange={update('status')}>
            <option value="vacant">Vacant</option>
            <option value="occupied">Occupied</option>
          </Select>
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(null)}>Cancel</Button>
            <Button onClick={addUnit}>Add Unit</Button>
          </div>
        </Modal>
      )}

      {modal === 'tenant' && (
        <Modal title="Add New Tenant" onClose={() => { setModal(null); setForm({}); setError('') }}>
          <Input label="Full Name" value={form.name     || ''} onChange={update('name')}     placeholder="Alice Njeri" />
          <Input label="Email"     type="email" value={form.email    || ''} onChange={update('email')}    placeholder="alice@example.com" />
          <Input label="Phone"     value={form.phone    || ''} onChange={update('phone')}    placeholder="0712 000 002" />
          <Input label="Password"  type="password" value={form.password || ''} onChange={update('password')} placeholder="Set a password" />
          <Select label="Assign to Unit" value={form.unit_id || ''} onChange={update('unit_id')}>
            <option value="">Pick a vacant unit...</option>
            {units.map(u => <option key={u.id} value={u.id}>{u.building_name} — Unit {u.unit_number}</option>)}
          </Select>
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(null)}>Cancel</Button>
            <Button onClick={addTenant}>Add Tenant</Button>
          </div>
        </Modal>
      )}

      {modal === 'payment' && (
        <Modal title="Record Rent Payment" onClose={() => { setModal(null); setForm({}); setError('') }}>
          <Select label="Tenant" onChange={e => pickTenant(e.target.value)}>
            <option value="">Select tenant...</option>
            {tenants.map(t => <option key={t.id} value={t.id}>{t.name} — Unit {t.unit_number}</option>)}
          </Select>
          <Input label="Amount (KES)" type="number" value={form.amount_paid || ''} onChange={update('amount_paid')} placeholder="15000" />
          <Select label="Status" value={form.status || 'paid'} onChange={update('status')}>
            <option value="paid">Paid</option>
            <option value="pending">Pending</option>
            <option value="partial">Partial</option>
          </Select>
          <Alert message={error} type="error" />
          <div className="modal-actions">
            <Button variant="ghost" onClick={() => setModal(null)}>Cancel</Button>
            <Button onClick={recordPayment}>Record Payment</Button>
          </div>
        </Modal>
      )}
    </div>
  )
}

function UnitsList({ apiFetch, buildings }) {
  const [units, setUnits] = useState([])
  useEffect(() => {
    const load = async () => {
      let all = []
      for (const b of buildings) {
        const u = await apiFetch(`/buildings/${b.id}/units`)
        all = [...all, ...u]
      }
      setUnits(all)
    }
    if (buildings.length) load()
  }, [buildings])

  return units.length
    ? units.map(u => (
      <TableRow key={u.id}>
        <div>
          <div className="row-name">Unit {u.unit_number}</div>
          <div className="row-sub">{u.building_name}</div>
        </div>
        <Badge text={u.status} color={u.status === 'vacant' ? 'yellow' : 'green'} />
      </TableRow>
    ))
    : <EmptyState message="No units yet" icon="🚪" />
}

function TenantsList({ apiFetch }) {
  const [tenants, setTenants] = useState([])
  useEffect(() => { apiFetch('/tenants/').then(setTenants).catch(() => {}) }, [])
  return tenants.length
    ? tenants.map(t => (
      <TableRow key={t.id}>
        <div className="row-left">
          <div className="row-avatar">{t.name?.charAt(0)}</div>
          <div>
            <div className="row-name">{t.name}</div>
            <div className="row-sub">{t.email} · {t.building_name}, Unit {t.unit_number}</div>
          </div>
        </div>
        <Badge text="Active" color="green" />
      </TableRow>
    ))
    : <EmptyState message="No tenants yet" icon="👥" />
}

function PaymentsList({ apiFetch }) {
  const [payments, setPayments] = useState([])
  useEffect(() => { apiFetch('/payments/').then(setPayments).catch(() => {}) }, [])
  return payments.length
    ? payments.map(p => (
      <TableRow key={p.id}>
        <div>
          <div className="row-name">{p.tenant_name} — Unit {p.unit_number}</div>
          <div className="row-sub">{p.receipt_number} · {new Date(p.payment_date).toLocaleDateString()}</div>
        </div>
        <div className="row-right">
          <span className="amount-text">KES {Number(p.amount_paid).toLocaleString()}</span>
          <Badge text={p.status} color={p.status === 'paid' ? 'green' : 'yellow'} />
        </div>
      </TableRow>
    ))
    : <EmptyState message="No payments yet" icon="💳" />
}

function IssuesList({ apiFetch, onResolve }) {
  const [issues, setIssues] = useState([])
  useEffect(() => { apiFetch('/issues/').then(setIssues).catch(() => {}) }, [])
  return issues.length
    ? issues.map(i => (
      <TableRow key={i.id}>
        <div>
          <div className="row-name">{i.title}</div>
          <div className="row-sub">{i.tenant_name} · {i.building_name}</div>
        </div>
        <div className="row-right">
          <Badge text={i.status} color={i.status === 'open' ? 'yellow' : 'green'} />
          {i.status === 'open' && <Button size="sm" variant="ghost" onClick={() => onResolve(i.id)}>Resolve</Button>}
        </div>
      </TableRow>
    ))
    : <EmptyState message="No issues reported" icon="✅" />
}