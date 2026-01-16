import { useParams } from "react-router-dom";
import { useEffect, useState } from "react";
import api from "../api/axios";

export default function PatientRecords() {
  const { id } = useParams();
  const [records, setRecords] = useState([]);

  useEffect(() => {
    api.get(`records/patient/${id}/`).then(res => setRecords(res.data));
  }, [id]);

  return (
    <div>
      <h2>Patient records</h2>
      <ul>
        {records.map(r => (
          <li key={r.id}>{r.diagnosis}</li>
        ))}
      </ul>
    </div>
  );
}
