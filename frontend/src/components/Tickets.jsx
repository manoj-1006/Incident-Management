import React, {useEffect, useState} from 'react'
import {getJson} from '../api'

export default function Tickets({token}){
  const [tickets,setTickets]=useState([])
  useEffect(()=>{ getJson('/tickets', token).then(r=>setTickets(r)).catch(()=>{}) },[token])
  return (
    <div>
      <h4>Tickets</h4>
      <ul>
        {tickets.map(t=> (
          <li key={t.id}>{t.title} — {t.status}</li>
        ))}
      </ul>
    </div>
  )
}
