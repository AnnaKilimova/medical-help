import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/axios";

export default function PatientDetail() {
  const { id } = useParams();
  const [patient, setPatient] = useState(null);

  useEffect(() => {
    api.get(`users/${id}/`).then(res => setPatient(res.data));
  }, [id]);

  if (!patient) return <p className="text-center mt-5">Loading...</p>;

  return (
    <div className="container mt-5">
      <h2 className="mb-4">
        {patient.username} ({patient.role})
      </h2>

      <div className="card p-4 shadow">
        <p><strong>Email:</strong> {patient.email}</p>

        <h5 className="mt-4">Medical Records</h5>
        <ul>
          {patient.records?.map(r => (
            <li key={r.id}>{r.diagnosis}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
