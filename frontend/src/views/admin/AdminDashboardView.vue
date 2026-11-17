
<template>
  <DashboardLayout page-title="Admin Dashboard" role="admin">
    <div class="admin-dashboard">
      <DashboardWelcome />

      <div v-if="loading" class="text-center py-4">
        Loading dashboard...
      </div>

      <div v-else-if="error" class="alert alert-danger">
        {{ error }}
        <button
          class="btn btn-sm btn-outline-danger ms-2"
          @click="loadDashboard"
        >
          Retry
        </button>
      </div>

      <template v-else>
        <DashboardStats :dashboard="dashboard" />

        <!-- Manual Examination Reminder -->
        <div class="dashboard-card mt-4 p-4">
          <div class="d-flex justify-content-between align-items-center flex-wrap gap-3">
            <div>
              <h5 class="fw-bold mb-1">
                <i class="bi bi-envelope-paper me-2"></i>
                Examination Reminders
              </h5>
              <p class="text-muted small mb-0">
                Send examination reminder emails to booked students.
              </p>
            </div>

            <div class="d-flex align-items-end flex-wrap gap-2">
              <div>
                <label class="form-label small fw-semibold">
                  Examination Date
                </label>
                <input
                  v-model="reminderDate"
                  type="date"
                  class="form-control"
                  :disabled="sendingReminders"
                />
              </div>

              <button
                type="button"
                class="btn btn-warning"
                :disabled="sendingReminders || !reminderDate"
                @click="handleSendReminders"
              >
                <i class="bi bi-send me-2"></i>
                {{ sendingReminders ? 'Queuing...' : 'Send Reminders Now' }}
              </button>
            </div>
          </div>

          <div v-if="reminderMessage" class="alert alert-success mt-3 mb-0">
            {{ reminderMessage }}
          </div>

          <div v-if="reminderError" class="alert alert-danger mt-3 mb-0">
            {{ reminderError }}
          </div>
        </div>

        <!-- Manual Monthly Report -->
        <div class="dashboard-card mt-4 p-4">
          <div class="d-flex justify-content-between align-items-center flex-wrap gap-3">
            <div>
              <h5 class="fw-bold mb-1">
                <i class="bi bi-file-earmark-bar-graph me-2"></i>
                Monthly Examination Report
              </h5>
              <p class="text-muted small mb-0">
                Generate and email the previous month's examination report to Admin.
              </p>
            </div>

            <button
              type="button"
              class="btn btn-warning"
              :disabled="generatingReport"
              @click="handleGenerateReport"
            >
              <i class="bi bi-file-earmark-pdf me-2"></i>
              {{ generatingReport ? 'Queuing...' : 'Send Monthly Report Now' }}
            </button>
          </div>

          <div v-if="reportMessage" class="alert alert-success mt-3 mb-0">
            {{ reportMessage }}
          </div>

          <div v-if="reportError" class="alert alert-danger mt-3 mb-0">
            {{ reportError }}
          </div>
        </div>

        <div class="dashboard-sections mt-4">
          <UpcomingExaminations
            :examinations="upcomingExaminations"
          />

          <RecentBookings
            :bookings="recentBookings"
          />
        </div>
      </template>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import DashboardWelcome from '@/components/admin/DashboardWelcome.vue'
import DashboardStats from '@/components/admin/DashboardStats.vue'
import UpcomingExaminations from '@/components/admin/UpcomingExaminations.vue'
import RecentBookings from '@/components/admin/RecentBookings.vue'

import {
  getAdminDashboard,
  getAllSlots,
  getAllBookings,
  sendDailyRemindersNow,
  generateMonthlyReportNow
} from '@/services/adminService'

export default {
  name: 'AdminDashboardView',

  components: {
    DashboardLayout,
    DashboardWelcome,
    DashboardStats,
    UpcomingExaminations,
    RecentBookings
  },

  data() {
    const tomorrow = new Date()
    tomorrow.setDate(tomorrow.getDate() + 1)

    const year = tomorrow.getFullYear()
    const month = String(tomorrow.getMonth() + 1).padStart(2, '0')
    const day = String(tomorrow.getDate()).padStart(2, '0')

    return {
      dashboard: {},
      upcomingExaminations: [],
      recentBookings: [],
      loading: true,
      error: '',

      reminderDate: `${year}-${month}-${day}`,
      sendingReminders: false,
      reminderMessage: '',
      reminderError: '',

      generatingReport: false,
      reportMessage: '',
      reportError: ''
    }
  },

  created() {
    this.loadDashboard()
  },

  methods: {
    async loadDashboard() {
      this.loading = true
      this.error = ''

      try {
        const [dashboard, slots, bookings] = await Promise.all([
          getAdminDashboard(),
          getAllSlots(),
          getAllBookings()
        ])

        this.dashboard = dashboard

        const now = new Date()

        this.upcomingExaminations = (
          Array.isArray(slots) ? slots : []
        )
          .filter(slot =>
            new Date(`${slot.exam_date}T${slot.start_time}`) >= now
          )
          .slice(0, 5)

        this.recentBookings = (
          Array.isArray(bookings) ? bookings : []
        ).slice(0, 5)

      } catch (err) {
        this.error = err.message || 'Failed to load dashboard.'
      } finally {
        this.loading = false
      }
    },

    async handleSendReminders() {
      if (!this.reminderDate || this.sendingReminders) return

      this.sendingReminders = true
      this.reminderMessage = ''
      this.reminderError = ''

      try {
        const response = await sendDailyRemindersNow(this.reminderDate)

        this.reminderMessage =
          `${response.message} Task ID: ${response.task_id}. ` +
          'The Celery worker will process the reminder emails.'

      } catch (err) {
        this.reminderError =
          err.message || 'Unable to queue examination reminders.'
      } finally {
        this.sendingReminders = false
      }
    },

    async handleGenerateReport() {
      if (this.generatingReport) return

      this.generatingReport = true
      this.reportMessage = ''
      this.reportError = ''

      try {
        const response = await generateMonthlyReportNow()

        this.reportMessage =
          `${response.message} Task ID: ${response.task_id}. ` +
          'The Celery worker will generate and email the report.'

      } catch (err) {
        this.reportError =
          err.message || 'Unable to queue the monthly report.'
      } finally {
        this.generatingReport = false
      }
    }
  }
}
</script>

<style scoped>
.admin-dashboard {
  width: 100%;
}

.dashboard-sections {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

@media (max-width: 992px) {
  .dashboard-sections {
    grid-template-columns: 1fr;
  }
}
</style>
