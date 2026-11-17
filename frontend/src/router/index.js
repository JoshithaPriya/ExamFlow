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

  // Authentication
  { path: "/login", component: LoginView },
  { path: "/register", component: RegisterView },

  // Admin
  {
    path: "/admin/dashboard",
    component: AdminDashboardView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/courses",
    component: CoursesView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/examinations",
    component: ExaminationsView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/examiners",
    component: ExaminersView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/rubrics",
    component: RubricsView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/bookings",
    component: AdminBookingsView,
    meta: { role: "admin" },
  },
  {
    path: "/admin/results",
    component: AdminResultsView,
    meta: { role: "admin" },
  },

  // Examiner
  {
    path: "/examiner/dashboard",
    component: ExaminerDashboardView,
    meta: { role: "examiner" },
  },
  {
    path: "/examiner/examinations",
    component: ExaminerExaminationsView,
    meta: { role: "examiner" },
  },
  {
    path: "/examiner/slots",
    component: SlotsView,
    meta: { role: "examiner" },
  },
  {
    path: "/examiner/students",
    component: StudentsView,
    meta: { role: "examiner" },
  },
  {
    path: "/examiner/evaluations",
    component: EvaluationsView,
    meta: { role: "examiner" },
  },

  // Student
  {
    path: "/student/dashboard",
    component: StudentDashboardView,
    meta: { role: "student" },
  },
  {
    path: "/student/examinations",
    component: StudentExaminationsView,
    meta: { role: "student" },
  },
  {
    path: "/student/book-slot",
    component: SlotBookingView,
    meta: { role: "student" },
  },
  {
    path: "/student/bookings",
    component: StudentBookingsView,
    meta: { role: "student" },
  },
  {
    path: "/student/history",
    component: HistoryView,
    meta: { role: "student" },
  },
  {
    path: "/student/results",
    component: StudentResultsView,
    meta: { role: "student" },
  },

  // Unknown routes
  { path: "/:pathMatch(.*)*", redirect: "/login" },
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
