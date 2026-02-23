import React, {useState} from 'react'
import {postJson} from '../api'

export default function Login({onLogin}){
  const [email,setEmail]=useState('')
  const [pw,setPw]=useState('')
  const [err,setErr]=useState('')
  const submit=async e=>{
    e.preventDefault()
    const form = new URLSearchParams({username:email,password:pw})
    const res = await fetch('http://localhost:8000/auth/login', {method:'POST', body: form})
    if(!res.ok){ setErr('Login failed'); return }
    const data = await res.json()
    onLogin(data.access_token)
  }
  return (
    <form onSubmit={submit} style={{maxWidth:400, margin:20}}>
      <h3>Sign in</h3>
      <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
      <br />
      <input placeholder="password" type="password" value={pw} onChange={e=>setPw(e.target.value)} />
      <br />
      <button type="submit">Login</button>
      <div style={{color:'red'}}>{err}</div>
    </form>
  )
}
