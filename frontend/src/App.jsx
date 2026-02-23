import React, { useState } from 'react'
import Login from './components/Login'
import Tickets from './components/Tickets'
import NewTicket from './components/NewTicket'
import Dashboard from './components/Dashboard'

export default function App(){
  const [token, setToken] = useState(localStorage.getItem('token'))
  if(!token) return <Login onLogin={t=>{localStorage.setItem('token', t); setToken(t)}} />
  return (
    <div style={{padding:20}}>
      <h2>Incident Management</h2>
      <div style={{display:'flex', gap:20}}>
        <div style={{flex:1}}>
          <NewTicket token={token} />
          <Tickets token={token} />
        </div>
        <div style={{width:400}}>
          <Dashboard token={token} />
        </div>
      </div>
    </div>
  )
}
