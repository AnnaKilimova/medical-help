import { useState, useContext } from "react";
import { AuthContext } from "../auth/AuthContext";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const { login } = useContext(AuthContext);
  const navigate = useNavigate();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    try {
      await login(username, password);
      navigate("/users");
    } catch {
      alert("Неверный логин или пароль");
    }
  };

  return (
    <div className="container mt-5 d-flex justify-content-center">
      <div style={{ maxWidth: 400, width: "100%" }}>
        <h2 className="text-center mb-4">Login</h2>

        <form onSubmit={submit} className="card p-4 shadow">
          <input
            className="form-control mb-3"
            placeholder="Username"
            value={username}
            onChange={e => setUsername(e.target.value)}
          />

          <input
            type="password"
            className="form-control mb-3"
            placeholder="Password"
            value={password}
            onChange={e => setPassword(e.target.value)}
          />

          <button className="btn btn-primary w-100">
            Login
          </button>
        </form>
      </div>
    </div>
  );
}
