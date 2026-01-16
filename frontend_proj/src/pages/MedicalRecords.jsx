import { useEffect, useState } from "react";
import api from "../api/axios";


export default function MedicalRecords() {
 const [records, setRecords] = useState([]);
 const [diagnosis, setDiagnosis] = useState("");


 useEffect(() => {
   api.get("records/").then(res => setRecords(res.data));
 }, []);


 const createRecord = async () => {
   await api.post("records/", { diagnosis });
   const res = await api.get("records/");
   setRecords(res.data);
 };


 return (
   <div>
     <h2>Medical Records</h2>


     <input onChange={e => setDiagnosis(e.target.value)} />
     <button onClick={createRecord}>Create</button>


     <ul>
       {records.map(r => (
         <li key={r.id}>{r.diagnosis}</li>
       ))}
     </ul>
   </div>
 );
}
