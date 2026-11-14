


<template>
  <DashboardLayout
    role="examiner"
    title="Booked Students"
    description="View students who have booked your examination slots."
  >
    <div class="students-page">
      <div class="page-heading">
        <div>
          <h4>Student Bookings</h4>
          <p>View booking information for your assigned examinations.</p>
        </div>
      </div>

      <div class="summary-card">
        <div class="summary-icon">
          <i class="bi bi-people-fill"></i>
        </div>

        <div>
          <p>Total Bookings</p>
          <h3>{{ bookings.length }}</h3>
        </div>
      </div>

      <div v-if="loading" class="text-center py-3">
        Loading student bookings...
      </div>

      <div v-if="errorMessage" class="alert alert-danger">
        {{ errorMessage }}
      </div>

      <BookedStudentsTable
        :bookings="bookings"
        @view="openBookingDetails"
      />

      <!-- Booking Details Modal -->
      <div
        v-if="showDetails"
        class="modal-backdrop-custom"
        @click.self="closeBookingDetails"
      >
        <div class="custom-modal">
          <BookingDetails
            :booking="selectedBooking"
            @close="closeBookingDetails"
          />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import BookedStudentsTable from '@/components/examiner/students/BookedStudentsTable.vue'
import BookingDetails from '@/components/examiner/students/BookingDetails.vue'

import {
  getSlots,
  getAssignedExaminations,
  getBookedStudents
} from '@/services/examinerService'

export default {
  name: 'ExaminerStudentsView',

  components: {
    DashboardLayout,
    BookedStudentsTable,
    BookingDetails
  },

  data() {
    return {
      bookings: [],
      selectedBooking: null,
      showDetails: false,
      loading: false,
      errorMessage: ''
    }
  },

  async mounted() {
    await this.loadBookings()
  },

  methods: {
    async loadBookings() {
      this.loading = true
      this.errorMessage = ''

      try {
        const [slots, examinations] = await Promise.all([
          getSlots(),
          getAssignedExaminations()
        ])

        const safeSlots = Array.isArray(slots) ? slots : []
        const safeExaminations = Array.isArray(examinations)
          ? examinations
          : []

        const courseMap = new Map(
          safeExaminations.map(exam => [
            exam.exam_id,
            exam.course_name
          ])
        )

        const studentResponses = await Promise.all(
          safeSlots.map(slot => getBookedStudents(slot.slot_id))
        )

        this.bookings = safeSlots.flatMap((slot, index) => {
          const students = Array.isArray(studentResponses[index])
            ? studentResponses[index]
            : []

          return students.map(student => ({
            booking_id: student.booking_id,
            student_id: student.student_id,
            student_name: student.full_name,
            student_email: student.email,
            contact_number: student.contact_number,
            status: student.booking_status,
            exam_id: slot.exam_id,
            examination_name: slot.exam_name,
            course_name: courseMap.get(slot.exam_id) || '—',
            slot_id: slot.slot_id,
            date: slot.exam_date,
            start_time: slot.start_time,
            end_time: slot.end_time,
            maximum_capacity: slot.maximum_capacity
          }))
        })
      } catch (error) {
        this.errorMessage =
          error.message || 'Failed to load student bookings.'
      } finally {
        this.loading = false
      }
    },

    openBookingDetails(booking) {
      this.selectedBooking = { ...booking }
      this.showDetails = true
    },

    closeBookingDetails() {
      this.showDetails = false
      this.selectedBooking = null
    }
  }
}
</script>

<style scoped>
.students-page {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.page-heading h4 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 6px;
}

.page-heading p {
  color: var(--text-muted);
  font-size: 13px;
  margin-bottom: 0;
}

.summary-card {
  display: flex;
  align-items: center;
  gap: 16px;
  width: fit-content;
  min-width: 220px;
  padding: 18px 24px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--card-shadow);
}

.summary-icon {
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 15px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 21px;
}

.summary-card p {
  color: var(--text-muted);
  font-size: 12px;
  margin-bottom: 4px;
}

.summary-card h3 {
  font-size: 23px;
  font-weight: 700;
  margin-bottom: 0;
}

.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(17, 24, 39, 0.45);
  backdrop-filter: blur(5px);
  overflow-y: auto;
}

.custom-modal {
  width: 100%;
  max-width: 620px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  padding: 26px;
  background: #ffffff;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}

@media (max-width: 576px) {
  .custom-modal {
    padding: 18px;
  }

  .summary-card {
    width: 100%;
  }
}
</style>
