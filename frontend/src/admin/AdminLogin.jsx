import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { errorText, getToken, request, setToken } from '../Api.jsx'
import { useAuth } from '../context/AuthContext.jsx'
import { adm, btnCls, inputCls, Msg } from './ui.jsx'

// /admin/login : sign-in for HEEM staff only. Customers use /login. The backend answers a customer account
// exactly like a wrong password, so this page never reveals which emails are staff.
export default function AdminLogin() {
  const navigate = useNavigate()
  const { setUser } = useAuth()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [keep, setKeep] = useState(false) // off by default: the admin session ends when the browser closes
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    document.title = 'HEEM admin sign in'
    // already signed in as staff in this browser: go straight to the admin
    if (getToken()) adm('me/').then(() => navigate('/admin', { replace: true })).catch(() => {})
  }, [navigate])

  const submit = async (e) => {
    e.preventDefault()
    if (busy) return
    if (!email.trim() || !password) { setError('Enter your admin email and password.'); return }
    setBusy(true); setError('')
    try {
      const data = await request('admin/auth/login/', { method: 'POST', auth: false, body: { email: email.trim(), password } })
      setToken(data.token, keep)
      setUser(data.user)
      navigate('/admin', { replace: true })
    } catch (err) {
      setError(errorText(err) || 'Could not sign in. Please try again.')
      setBusy(false)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-[#F7F4EF] px-4 py-10 text-[#1a1716]">
      <div className="w-full max-w-sm">
        <p className="text-center font-display text-4xl tracking-[0.3em] text-[#1a1716]">HEEM</p>
        <p className="mt-1 text-center text-xs uppercase tracking-[0.25em] text-neutral-500">Admin</p>
        <form onSubmit={submit} noValidate className="mt-8 border border-[#1a1716]/15 bg-white p-6">
          <h1 className="font-display text-2xl">Staff sign in</h1>
          <div className="mt-5 space-y-4">
            <div>
              <label htmlFor="adm-email" className="mb-1 block text-xs uppercase tracking-[0.15em] text-neutral-500">Email</label>
              <input id="adm-email" className={inputCls} type="text" autoComplete="username" autoCapitalize="none" spellCheck="false" value={email} onChange={(e) => setEmail(e.target.value)} />
            </div>
            <div>
              <label htmlFor="adm-pass" className="mb-1 block text-xs uppercase tracking-[0.15em] text-neutral-500">Password</label>
              <input id="adm-pass" className={inputCls} type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} />
            </div>
            <label className="flex items-center gap-2 text-sm text-neutral-600">
              <input type="checkbox" checked={keep} onChange={(e) => setKeep(e.target.checked)} />
              Keep me signed in on this device
            </label>
          </div>
          <div className="mt-5"><Msg error={error} /></div>
          <button type="submit" disabled={busy} className={`${btnCls} w-full`}>{busy ? 'Signing in…' : 'Sign in'}</button>
        </form>
        <p className="mt-6 text-center text-sm"><Link to="/" className="text-neutral-500 underline">Back to the shop</Link></p>
      </div>
    </div>
  )
}