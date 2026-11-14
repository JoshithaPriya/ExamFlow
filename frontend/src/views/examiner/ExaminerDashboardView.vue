
<template>
  <DashboardLayout
    role="examiner"
    title="Examiner Dashboard"
    description="Your examination overview and schedule"
  >
    <div class="page-content">
      <section class="mb-4">
        <ExaminerWelcome />
      </section>

      <section class="mb-4">
        <ExaminerStats
          :assigned-examinations="dashboardStats.assignedExaminations"
          :total-slots="dashboardStats.totalSlots"
          :booked-students="dashboardStats.bookedStudents"
          :pending-evaluations="dashboardStats.pendingEvaluations"
        />
      </section>

      <section class="mb-4">
        <AssignedExaminations :examinations="assignedExaminations" />
      </section>

      <section class="mb-4">
        <UpcomingSchedule :slots="upcomingSlots" />
      </section>

      <div v-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <div v-if="loading" class="text-center py-3">
        Loading dashboard...
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import ExaminerWelcome from '@/components/examiner/dashboard/ExaminerWelcome.vue'
import ExaminerStats from '@/components/examiner/dashboard/ExaminerStats.vue'
import AssignedExaminations from '@/components/examiner/dashboard/AssignedExaminations.vue'
import UpcomingSchedule from '@/components/examiner/dashboard/UpcomingSchedule.vue'

import {
  getExaminerDashboard,
  getAssignedExaminations,
  getSlots
} from '@/services/examinerService'

export default {
  name: 'ExaminerDashboardView',

  components: {
    DashboardLayout,
    ExaminerWelcome,
    ExaminerStats,
    AssignedExaminations,
    UpcomingSchedule
  },

  data() {
    return {
      dashboardStats: {
        assignedExaminations: null,
        totalSlots: null,
        bookedStudents: null,
        pendingEvaluations: null
      },
      assignedExaminations: [],
      upcomingSlots: [],
      loading: false,
      errorMessage: ''
    }
  },

  async mounted() {
    await this.loadDashboard()
  },

  methods: {
    async loadDashboard() {
      this.loading = true
      this.errorMessage = ''

      try {
        const [dashboard, examinations, slots] = await Promise.all([
          getExaminerDashboard(),
          getAssignedExaminations(),
          getSlots()
        ])

        this.dashboardStats = {
          assignedExaminations: dashboard.assigned_exams,
          totalSlots: dashboard.total_slots,
          bookedStudents: dashboard.booked_students,
          pendingEvaluations: dashboard.pending_evaluations
        }

        this.assignedExaminations = Array.isArray(examinations)
          ? examinations
          : []

        this.upcomingSlots = Array.isArray(slots)
          ? slots
          : []
      } catch (error) {
        this.errorMessage = error.message || 'Unable to load examiner dashboard.'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.page-content {
  padding: 10px 4px;
}

section {
  width: 100%;
}

@media (max-width: 768px) {
  .page-content {
    padding: 5px 0;
  }
}
</style>
