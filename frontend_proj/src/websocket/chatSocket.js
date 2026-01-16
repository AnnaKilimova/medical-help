export const createChatSocket = () => {
 const token = localStorage.getItem("access");
 return new WebSocket(`ws://localhost:8000/ws/chat/?token=${token}`);
};
