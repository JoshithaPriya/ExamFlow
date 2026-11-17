<template>
  <DashboardLayout
    role="student"
    title="Student Dashboard"
    description="Your examination activities at a glance."
  >
    <div class="student-dashboard">
      <StudentWelcome />

      <!-- Examination History Export -->
      <div class="d-flex justify-content-end mb-3">
        <button
          type="button"
          class="btn btn-warning"
          :disabled="isExporting"
          @click="handleExportHistory"
        >
          <i class="bi bi-download me-2"></i>
          {{ isExporting ? 'Generating CSV...' : 'Export Examination History' }}
        </button>
      </div>

      <div v-if="exportMessage" class="alert alert-info">
        {{ exportMessage }}
      </div>

      <div v-if="exportError" class="alert alert-danger">
        {{ exportError }}
      </div>

      <StudentStats
        :upcoming-examinations="dashboardStats.upcomingExaminations"
        :active-bookings="dashboardStats.activeBookings"
        :completed-examinations="dashboardStats.completedExaminations"
        :published-results="dashboardStats.publishedResults"
      />

      <div class="dashboard-content">
        <div class="content-main">
          <UpcomingExaminations
            :examinations="upcomingExaminations"
          />
        </div>

        <div class="content-side">
          <RecentBookings
            :bookings="recentBookings"
          />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'

import StudentWelcome from '@/components/student/dashboard/StudentWelcome.vue'
import StudentStats from '@/components/student/dashboard/StudentStats.vue'
import UpcomingExaminations from '@/components/student/dashboard/UpcomingExaminations.vue'
import RecentBookings from '@/components/student/dashboard/RecentBookings.vue'

import {
  getStudentDashboard,
  getStudentBookings,
  exportStudentHistory
} from '@/services/studentService'

export default {
  name: 'StudentDashboardView',

  components: {
    DashboardLayout,
    StudentWelcome,
    StudentStats,
    UpcomingExaminations,
    RecentBookings
  },

  data() {
    return {
      dashboardStats: {
        upcomingExaminations: null,
        activeBookings: null,
        completedExaminations: null,
        publishedResults: null
      },

      upcomingExaminations: [],
      recentBookings: [],

      isExporting: false,
      exportMessage: '',
      exportError: ''
    }
  },

  async mounted() {
    await this.loadDashboard()
  },

  methods: {
    async loadDashboard() {
      try {
        const [dashboardResponse, bookingsResponse] =
          await Promise.all([
            getStudentDashboard(),
            getStudentBookings()
          ])

        const dashboard = dashboardResponse
        const bookings = Array.isArray(bookingsResponse)
          ? bookingsResponse
          : []

        const activeBookings = bookings.filter(
          booking => booking.status === 'Booked'
        )

        this.dashboardStats = {
          upcomingExaminations:
            Number(dashboard.upcoming_examinations) || 0,

          activeBookings: activeBookings.length,

          completedExaminations:
            Number(dashboard.completed_examinations) || 0,

          publishedResults:
            Number(dashboard.published_results) || 0
        }

        this.upcomingExaminations = activeBookings
          .map(booking => ({
            id: booking.booking_id,
            name: booking.exam_name,
            courseName: booking.course_name,
            examDate: booking.exam_date,
            duration: null,
            status: 'Upcoming'
          }))
          .sort((a, b) =>
            new Date(a.examDate) - new Date(b.examDate)
          )

        this.recentBookings = bookings.map(booking => ({
          id: booking.booking_id,
          examinationName: booking.exam_name,
          courseName: booking.course_name,
          date: booking.exam_date,
          startTime: booking.start_time,
          status: booking.status
        }))

      } catch (error) {
        console.error('Failed to load student dashboard:', error)
      }
    },

    async handleExportHistory() {
      this.isExporting = true
      this.exportMessage = ''
      this.exportError = ''

      try {
        const response = await exportStudentHistory()

        this.exportMessage =
          `${response.message} Task ID: ${response.task_id}. ` +
          'Your CSV will be sent to your registered email address after processing.'

      } catch (error) {
        this.exportError =
          error.message || 'Unable to request examination history export.'
      } finally {
        this.isExporting = false
      }
    }
  }
}
</script>

<style scoped>
.student-dashboard {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.dashboard-content {
  display: grid;
  grid-template-columns: minmax(0, 1.5fr) minmax(300px, 1fr);
  gap: 20px;
  align-items: start;
}

.content-main,
.content-side {
  min-width: 0;
}

@media (max-width: 992px) {
  .dashboard-content {
    grid-template-columns: 1fr;
  }
}
</style>
