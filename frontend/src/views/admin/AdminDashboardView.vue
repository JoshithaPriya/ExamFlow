
<template>
  <DashboardLayout page-title="Admin Dashboard" role="admin">
    <div class="admin-dashboard">
      <DashboardWelcome />

      <div v-if="loading" class="text-center py-4">
        Loading dashboard...
      </div>

      <div v-else-if="error" class="alert alert-danger">
        {{ error }}
        <button class="btn btn-sm btn-outline-danger ms-2" @click="loadDashboard">
          Retry
        </button>
      </div>

      <template v-else>
        <DashboardStats :dashboard="dashboard" />

        <div class="dashboard-sections">
          <UpcomingExaminations :examinations="upcomingExaminations" />
          <RecentBookings :bookings="recentBookings" />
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
  getAllBookings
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
    return {
      dashboard: {},
      upcomingExaminations: [],
      recentBookings: [],
      loading: true,
      error: ''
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

        this.upcomingExaminations = (Array.isArray(slots) ? slots : [])
          .filter(slot => new Date(`${slot.exam_date}T${slot.start_time}`) >= now)
          .slice(0, 5)

        this.recentBookings = (Array.isArray(bookings) ? bookings : []).slice(0, 5)
      } catch (err) {
        this.error = err.message || 'Failed to load dashboard.'
      } finally {
        this.loading = false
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
