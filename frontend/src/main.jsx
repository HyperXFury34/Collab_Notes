import React, { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";

function App(){
  const [text,setText]=useState("");
  const wsRef = useRef(null);

  useEffect(()=>{
    const url = (location.protocol === "https:" ? "wss://" : "ws://") + (import.meta.env.VITE_WS_HOST || "localhost:4005") + "/ws/notes";
    const ws = new WebSocket(url);
    wsRef.current = ws;
    ws.onmessage = (ev)=>{ const msg = JSON.parse(ev.data); if (msg.text!==undefined) setText(msg.text); };
    return ()=>ws.close();
  },[]);

  const send = (next)=>{
    setText(next);
    wsRef.current?.send(JSON.stringify({ text: next }));
  };

  return <div style={{maxWidth:800, margin:"24px auto"}}>
    <h1>Collaborative Notes</h1>
    <textarea value={text} onChange={e=>send(e.target.value)} rows={16} style={{width:"100%"}}/>
  </div>;
}

createRoot(document.getElementById("root")).render(<App/>);
