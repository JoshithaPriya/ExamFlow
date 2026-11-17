import api from "./api";

// Dashboard
export const getAdminDashboard = () => api.get("/api/admin/dashboard");

// Courses
export const getCourses = () => api.get("/api/admin/courses");

export const createCourse = (course) =>
  api.post("/api/admin/courses", {
    course_code: course.courseCode,
    course_name: course.courseName,
    description: course.description,
  });

// Examiners
export const getExaminers = () => api.get("/api/admin/examiners");

export const createExaminer = (examiner) =>
  api.post("/api/admin/examiners", {
    full_name: examiner.fullName,
    email: examiner.email,
    password: examiner.password,
    department: examiner.department,
    contact_number: examiner.contactNumber,
  });

// Examinations
export const getExaminations = () => api.get("/api/admin/examinations");

export const createExamination = (exam) =>
  api.post("/api/admin/examinations", {
    course_id: exam.courseId,
    exam_name: exam.examName,
    exam_type: exam.examType,
    duration: exam.duration,
    maximum_marks: exam.maximumMarks,
    instructions: exam.instructions,
    slot_creation_start: exam.slotCreationStart,
    slot_creation_end: exam.slotCreationEnd,
    slot_booking_start: exam.slotBookingStart,
    slot_booking_end: exam.slotBookingEnd,
  });

export const updateExaminationStatus = (id, status) =>
  api.patch(`/api/admin/examinations/${id}/status`, { status });

// Rubrics
export const getRubrics = (examId) =>
  api.get(`/api/admin/examinations/${examId}/rubrics`);

export const createRubric = (examId, rubric) =>
  api.post(`/api/admin/examinations/${examId}/rubrics`, {
    criterion_name: rubric.criterionName,
    description: rubric.description,
    maximum_marks: rubric.maximumMarks,
    weightage: rubric.weightage,
  });

// Slots and bookings
export const getAllSlots = () => api.get("/api/admin/slots");

export const getAllBookings = () => api.get("/api/admin/bookings");

export const rescheduleBooking = (bookingId, newSlotId) =>
  api.patch(`/api/admin/bookings/${bookingId}/reschedule`, {
    new_slot_id: newSlotId,
  });

export const reassignExaminer = (bookingId, examinerId) =>
  api.patch(`/api/admin/bookings/${bookingId}/reassign`, {
    examiner_id: examinerId,
  });

// Search
export const searchRecords = (keyword) =>
  api.get(`/api/admin/search?q=${encodeURIComponent(keyword)}`);

// Publish results
export const publishResults = (examId) =>
  api.patch(`/api/admin/examinations/${examId}/publish-results`, {});

export const sendDailyRemindersNow = (examDate) =>
  api.post("/api/admin/reminders/send-now", {
    exam_date: examDate,
  });

export const generateMonthlyReportNow = () =>
  api.post("/api/admin/reports/monthly/send-now", {});