import { createContext, useState } from "react";
import { jwtDecode } from "jwt-decode";
import api from "../api/axios";


export const AuthContext = createContext();


export const AuthProvider = ({ children }) => {
 const getUserFromToken = () => {
  try {
    const token = localStorage.getItem("access");
    return token ? jwtDecode(token) : null;
  } catch {
    localStorage.clear();
    return null;
  }
};

const [user, setUser] = useState(getUserFromToken());


 const login = async (username, password) => {
   const res = await api.post("token/", { username, password });
   localStorage.setItem("access", res.data.access);
   localStorage.setItem("refresh", res.data.refresh);
   setUser(jwtDecode(res.data.access));
 };


 const logout = () => {
   localStorage.clear();
   setUser(null);
 };


 return (
   <AuthContext.Provider value={{ user, login, logout }}>
     {children}
   </AuthContext.Provider>
 );
};
