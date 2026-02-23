import React, {useState} from 'react'
import {postJson} from '../api'

export default function NewTicket({token}){
  const [title,setTitle]=useState('')
  const [desc,setDesc]=useState('')
  const submit=async e=>{
    e.preventDefault()
    await postJson('/tickets', {title, description: desc}, token)
    setTitle(''); setDesc('')
  }
  return (
    <form onSubmit={submit} style={{marginBottom:20}}>
      <h4>Raise Incident</h4>
      <input placeholder="title" value={title} onChange={e=>setTitle(e.target.value)} />
      <br />
      <textarea placeholder="description" value={desc} onChange={e=>setDesc(e.target.value)} />
      <br />
      <button type="submit">Create</button>
    </form>
  )
}
