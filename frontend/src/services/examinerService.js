import api from "./api";

// Dashboard
export const getExaminerDashboard = () => api.get("/api/examiner/dashboard");

// Assigned examinations
export const getAssignedExaminations = () =>
  api.get("/api/examiner/examinations");

// Slots
export const getSlots = () => api.get("/api/examiner/slots");

export const createSlot = (slot) =>
  api.post("/api/examiner/slots", {
    exam_id: slot.examId,
    exam_date: slot.date,
    start_time: slot.startTime,
    end_time: slot.endTime,
    maximum_capacity: slot.capacity,
    meeting_link: slot.meetingLink,
  });

export const updateSlot = (id, slot) =>
  api.put(`/api/examiner/slots/${id}`, {
    exam_date: slot.date,
    start_time: slot.startTime,
    end_time: slot.endTime,
    maximum_capacity: slot.capacity,
    meeting_link: slot.meetingLink,
  });

export const deleteSlot = (id) => api.delete(`/api/examiner/slots/${id}`);

// Booked students
export const getBookedStudents = (slotId) =>
  api.get(`/api/examiner/slots/${slotId}/students`);

// Evaluations
export const getEvaluations = () => api.get("/api/examiner/evaluations");

export const submitEvaluation = (evaluation) =>
  api.post("/api/examiner/evaluations", {
    booking_id: evaluation.bookingId,
    criteria: evaluation.criteria,
    remarks: evaluation.remarks,
  });

  export const getPendingEvaluations = () =>
    api.get("/api/examiner/evaluations/pending");