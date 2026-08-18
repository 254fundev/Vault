import axios from 'axios'
import { useState } from 'react'

export default function Register(){
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [message, setMessage] = useState('')

  const submit = async (e) =>{
    e.preventDefault()
    const r = await axios.post('/api/auth/register', {email, password}, {baseURL: 'http://localhost:8000'})
    setMessage('Registered: ' + r.data.email)
  }

  return (
    <div className="p-8">
      <h1>Register</h1>
      <form onSubmit={submit}>
        <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input placeholder="Password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <button type="submit">Register</button>
      </form>
      {message && <div>{message}</div>}
    </div>
  )
}
