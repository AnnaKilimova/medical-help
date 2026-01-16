import { useEffect, useState } from "react";
import { createChatSocket } from "../websocket/chatSocket";


export default function Chat() {
 const [socket, setSocket] = useState(null);
 const [text, setText] = useState("");
 const [messages, setMessages] = useState([]);


 useEffect(() => {
   const ws = createChatSocket();
   ws.onmessage = (e) => {
     const data = JSON.parse(e.data);
     setMessages(prev => [...prev, data.message]);
   };
   setSocket(ws);
 }, []);


 const send = () => {
   socket.send(JSON.stringify({
     receiver_id: 1,
     message: text
   }));
 };


 return (
   <div>
     <h2>Chat</h2>
     <input onChange={e => setText(e.target.value)} />
     <button onClick={send}>Send</button>


     {messages.map((m, i) => <p key={i}>{m}</p>)}
   </div>
 );
}
