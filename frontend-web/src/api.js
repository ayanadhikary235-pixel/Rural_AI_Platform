import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000" });

export const getCropAdvice = (data) =>
  api.post("/advisory/crop", data).then(r => r.data);
