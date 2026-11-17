
<template>
  <DashboardLayout
    role="student"
    title="Examination History"
    description="View your completed examinations."
  >
    <div class="d-flex justify-content-end mb-3">
      <button
        class="btn btn-warning"
        :disabled="isExporting"
        @click="handleExportHistory"
      >
        <i class="bi bi-download me-2"></i>
        {{ isExporting ? 'Requesting...' : 'Export History' }}
      </button>
    </div>

    <div v-if="exportMessage" class="alert alert-info">
      {{ exportMessage }}
    </div>

    <HistoryTable
      :history="history"
      @view="viewExamination"
    />

    <div
      v-if="selectedExamination"
      class="modal-backdrop-custom"
      @click.self="selectedExamination = null"
    >
      <div class="history-modal">
        <HistoryDetails
          :examination="selectedExamination"
          @close="selectedExamination = null"
        />
      </div>
    </div>
  </DashboardLayout>
</template>
<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import HistoryTable from '@/components/student/history/HistoryTable.vue'
import HistoryDetails from '@/components/student/history/HistoryDetails.vue'

import {
  getStudentHistory,
  getStudentResults,
  exportStudentHistory
} from '@/services/studentService'

export default {
  name: 'StudentHistoryView',

  components: {
    DashboardLayout,
    HistoryTable,
    HistoryDetails
  },

  data() {
    return {
      history: [],
      selectedExamination: null,
      exportMessage: '',
      isExporting: false
    }
  },

  async mounted() {
    await this.loadHistory()
  },

  methods: {
    async loadHistory() {
      try {
        const [bookingsResponse, resultsResponse] = await Promise.all([
          getStudentHistory(),
          getStudentResults()
        ])

        const bookings = Array.isArray(bookingsResponse)
          ? bookingsResponse
          : []

        const results = Array.isArray(resultsResponse)
          ? resultsResponse
          : []

        const completedBookings = bookings.filter(
          booking => (booking.status || '').toLowerCase() === 'completed'
        )

        this.history = completedBookings.map(booking => {
          const matchingResult = results.find(result =>
            result.exam_name === booking.exam_name &&
            result.exam_date === booking.exam_date
          )

          return {
            id: booking.booking_id,
            bookingId: booking.booking_id,
            examinationName: booking.exam_name,
            courseName: booking.course_name,
            date: booking.exam_date,
            status: 'Completed',
            marks: matchingResult ? matchingResult.total_marks : null,
            totalMarks: null,
            duration: null,
            examinerName: matchingResult
              ? matchingResult.examiner_name
              : booking.examiner_name || null,
            remarks: matchingResult ? matchingResult.remarks : null,
            evaluationDate: matchingResult
              ? matchingResult.evaluation_date
              : null
          }
        })

        this.history.sort((a, b) =>
          new Date(b.date || 0) - new Date(a.date || 0)
        )
      } catch (error) {
        console.error('Failed to load examination history:', error)
        this.history = []
      }
    },

    viewExamination(examination) {
      this.selectedExamination = examination
    },

    async handleExportHistory() {
      this.isExporting = true
      this.exportMessage = ''

      try {
        const response = await exportStudentHistory()
        this.exportMessage =
          `${response.message} Task ID: ${response.task_id}`
      } catch (error) {
        this.exportMessage =
          error.message || 'Unable to queue history export.'
      } finally {
        this.isExporting = false
      }
    }
  }
}
</script>

<style scoped>
.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  background: rgba(17, 24, 39, 0.45);
}

.history-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  border-radius: 20px;
  background: white;
}
</style>