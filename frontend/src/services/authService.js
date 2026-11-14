import api from "./api";

// Login
export const loginUser = (email, password) =>
  api.post("/api/auth/login", { email, password });

// Student registration
export const registerStudent = (formData) =>
  api.post("/api/auth/register", {
    full_name: formData.fullName,
    email: formData.email,
    password: formData.password,
    contact_number: formData.contactNumber,
  });

// Check current session
export const getCurrentUser = () => api.get("/api/auth/me");

// Logout
export const logoutUser = () => api.post("/api/auth/logout", {});
