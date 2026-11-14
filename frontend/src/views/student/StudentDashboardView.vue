
<template>
  <DashboardLayout
    role="student"
    title="Student Dashboard"
    description="Your examination activities at a glance."
  >
    <div class="student-dashboard">
      <!-- Welcome Banner -->
      <StudentWelcome />

      <!-- Dashboard Statistics -->
      <StudentStats
        :upcoming-examinations="dashboardStats.upcomingExaminations"
        :active-bookings="dashboardStats.activeBookings"
        :completed-examinations="dashboardStats.completedExaminations"
        :published-results="dashboardStats.publishedResults"
      />

      <!-- Dashboard Content -->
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
      recentBookings: []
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
