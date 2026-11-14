import { createRouter, createWebHistory } from "vue-router";

// Authentication
import LoginView from "@/views/auth/LoginView.vue";
import RegisterView from "@/views/auth/RegisterView.vue";

// Admin
import AdminDashboardView from "@/views/admin/AdminDashboardView.vue";
import CoursesView from "@/views/admin/CoursesView.vue";
import ExaminationsView from "@/views/admin/ExaminationsView.vue";
import ExaminersView from "@/views/admin/ExaminersView.vue";
import RubricsView from "@/views/admin/RubricsView.vue";
import AdminBookingsView from "@/views/admin/BookingsView.vue";
import AdminResultsView from "@/views/admin/ResultsView.vue";

// Examiner
import ExaminerDashboardView from "@/views/examiner/ExaminerDashboardView.vue";
import ExaminerExaminationsView from "@/views/examiner/ExaminationsView.vue";
import SlotsView from "@/views/examiner/SlotsView.vue";
import StudentsView from "@/views/examiner/StudentsView.vue";
import EvaluationsView from "@/views/examiner/EvaluationsView.vue";

// Student
import StudentDashboardView from "@/views/student/StudentDashboardView.vue";
import StudentExaminationsView from "@/views/student/ExaminationsView.vue";
import StudentBookingsView from "@/views/student/BookingsView.vue";
import SlotBookingView from "@/views/student/SlotBookingView.vue";
import HistoryView from "@/views/student/HistoryView.vue";
import StudentResultsView from "@/views/student/ResultsView.vue";


import { authStore } from "@/services/authStore";

const routes = [
  { path: "/", redirect: "/login" },

  { path: "/login", component: LoginView },
  { path: "/register", component: RegisterView },

  // Admin
  { path: "/admin/courses", component: CoursesView },
  { path: "/admin/examinations", component: ExaminationsView },
  { path: "/admin/examiners", component: ExaminersView },
  { path: "/admin/rubrics", component: RubricsView },
  { path: "/admin/bookings", component: AdminBookingsView },
  { path: "/admin/results", component: AdminResultsView },

  // Examiner
  { path: "/examiner/examinations", component: ExaminerExaminationsView },
  { path: "/examiner/slots", component: SlotsView },
  { path: "/examiner/students", component: StudentsView },
  { path: "/examiner/evaluations", component: EvaluationsView },

  // Student
  { path: "/student/examinations", component: StudentExaminationsView },
  { path: "/student/book-slot", component: SlotBookingView },
  { path: "/student/bookings", component: StudentBookingsView },
  { path: "/student/history", component: HistoryView },
  { path: "/student/results", component: StudentResultsView },

  { path: "/:pathMatch(.*)*", redirect: "/login" },

  {
    path: "/admin/dashboard",
    component: AdminDashboardView,
    meta: { role: "admin" },
  },
  {
    path: "/examiner/dashboard",
    component: ExaminerDashboardView,
    meta: { role: "examiner" },
  },
  {
    path: "/student/dashboard",
    component: StudentDashboardView,
    meta: { role: "student" },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});


router.beforeEach(async (to) => {
  await authStore.checkSession();

  const isPublic = ["/login", "/register"].includes(to.path);

  if (isPublic && authStore.isLoggedIn) {
    return `/${authStore.role}/dashboard`;
  }

  if (to.meta.role && !authStore.isLoggedIn) {
    return "/login";
  }

  if (to.meta.role && authStore.role !== to.meta.role) {
    return authStore.isLoggedIn ? `/${authStore.role}/dashboard` : "/login";
  }

  return true;
});

export default router;
