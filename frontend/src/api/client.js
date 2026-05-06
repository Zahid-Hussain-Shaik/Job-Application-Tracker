import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000/api/v1",
});

export function setAuthToken(token) {
  api.defaults.headers.common.Authorization = token ? `Bearer ${token}` : undefined;
}

export async function login(payload) {
  const { data } = await api.post("/auth/login", payload);
  return data;
}

export async function signup(payload) {
  const { data } = await api.post("/auth/signup", payload);
  return data;
}

export async function listApplications(params) {
  const { data } = await api.get("/applications", { params });
  return data;
}

export async function createApplication(payload) {
  const { data } = await api.post("/applications", payload);
  return data;
}

export async function updateApplication(id, payload) {
  const { data } = await api.patch(`/applications/${id}`, payload);
  return data;
}

export async function deleteApplication(id) {
  await api.delete(`/applications/${id}`);
}

export async function getAnalytics() {
  const { data } = await api.get("/analytics/summary");
  return data;
}

