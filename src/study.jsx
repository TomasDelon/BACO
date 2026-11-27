import React, {useState,useLayoutEffect} from 'react';
import {createRoot} from 'react-dom/client';
import {createPortal} from 'react-dom';
const items = [...document.querySelectorAll('.td-correction')].map(box=>({id:box.id,content:box.querySelector('.td-solution'),slot:box.querySelector('.td-correction-control')}));
function Chevron({open}) {return <svg className={'td-chevron'+(open?' td-open':'')} width="15" height="15" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M7 4.5 12.5 10 7 15.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"/></svg>}
function Controls(){
 const [open,setOpen]=useState(()=>items.map(()=>false));
 useLayoutEffect(()=>{items.forEach((item,i)=>{item.content.hidden=!open[i];item.content.closest('.td-correction').dataset.open=String(open[i])});document.documentElement.dataset.tdReady='true'},[open]);
 const all=open.every(Boolean);
 return <><div className="td-toolbar"><span aria-live="polite">{open.filter(Boolean).length} / {items.length} corrections affichées</span><button type="button" className="td-all" onClick={()=>setOpen(items.map(()=>!all))}>{all?'Tout masquer':'Tout afficher'}</button></div>{items.map((item,i)=>createPortal(<button type="button" className="td-toggle" aria-expanded={open[i]} aria-controls={item.content.id} onClick={()=>setOpen(old=>old.map((v,j)=>j===i?!v:v))}><Chevron open={open[i]}/><span>Correction</span><span className="td-toggle-hint">{open[i]?'Masquer':'Afficher'}</span></button>,item.slot,item.id))}</>;
}
createRoot(document.getElementById('td-study-controls')).render(<Controls/>);
