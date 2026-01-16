// auth.js
import axios from './axios'; // твой файл axios.js

export const login = async (email, password) => {
  try {
    const response = await axios.post('/login/', { email, password });
    // если у тебя токен приходит в response.data.token
    localStorage.setItem('token', response.data.token);
    return response.data;
  } catch (error) {
    throw error;
  }
};
