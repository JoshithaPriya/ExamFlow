import api from "./api";

// Dashboard
export const getStudentDashboard = () => api.get("/api/student/dashboard");

// Examinations
export const getAvailableExaminations = () =>
  api.get("/api/student/examinations");

// Available slots
export const getAvailableSlots = (examId) =>
  api.get(`/api/student/examinations/${examId}/slots`);

// Bookings
export const getStudentBookings = () => api.get("/api/student/bookings");

export const bookSlot = (slotId) =>
  api.post("/api/student/bookings", { slot_id: slotId });

export const cancelBooking = (bookingId) =>
  api.patch(`/api/student/bookings/${bookingId}/cancel`, {});

// Examination history and results
export const getStudentHistory = () => api.get("/api/student/bookings");

export const getStudentResults = () => api.get("/api/student/results");

// Export history
export const exportStudentHistory = () =>
  api.post("/api/student/export-history", {});
