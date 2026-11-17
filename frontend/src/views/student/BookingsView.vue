

<template>
  <DashboardLayout role="student" title="My Bookings">
    <BookingManagementTable
      :bookings="bookings"
      @view="viewBooking"
      @cancel="openCancel"
    />

    <!-- Booking Details -->
    <div
      v-if="selectedBooking && modal === 'details'"
      class="modal-backdrop-custom"
    >
      <div class="booking-modal">
        <BookingDetails
          :booking="selectedBooking"
          @close="closeModal"
        />
      </div>
    </div>

    <!-- Cancel Booking -->
    <div
      v-if="selectedBooking && modal === 'cancel'"
      class="modal-backdrop-custom"
    >
      <div class="booking-modal cancel-modal">
        <h5 class="fw-bold">Cancel Booking?</h5>

        <p class="text-muted">
          Are you sure you want to cancel your booking for
          <strong>{{ selectedBooking.examinationName }}</strong>?
        </p>

        <div class="d-flex justify-content-end gap-2">
          <button
            class="btn btn-light"
            :disabled="cancelling"
            @click="closeModal"
          >
            Keep Booking
          </button>

          <button
            class="btn btn-danger"
            :disabled="cancelling"
            @click="handleCancellation"
          >
            {{ cancelling ? 'Cancelling...' : 'Confirm Cancellation' }}
          </button>
        </div>
      </div>
    </div>

    <p
      v-if="notice"
      :class="[
        'alert',
        noticeType === 'success' ? 'alert-success' : 'alert-danger',
        'mt-3'
      ]"
    >
      {{ notice }}
    </p>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import BookingManagementTable from '@/components/student/bookings/BookingManagementTable.vue'
import BookingDetails from '@/components/student/bookings/BookingDetails.vue'

import {
  getStudentBookings,
  cancelBooking
} from '@/services/studentService'

export default {
  name: 'StudentBookingsView',

  components: {
    DashboardLayout,
    BookingManagementTable,
    BookingDetails
  },

  data() {
    return {
      bookings: [],
      selectedBooking: null,
      modal: null,
      notice: '',
      noticeType: 'success',
      cancelling: false
    }
  },

  async mounted() {
    await this.loadBookings()
  },

  methods: {
    async loadBookings() {
      try {
        const response = await getStudentBookings()

        const records = Array.isArray(response) ? response : []

        this.bookings = records.map(booking => ({
          ...booking,

          id: booking.booking_id,
          examinationName: booking.exam_name,
          courseName: booking.course_name,
          date: booking.exam_date,
          createdAt: booking.booking_date,
          startTime: booking.start_time,
          endTime: booking.end_time,
          examinerName: booking.examiner_name,

          slotId: booking.slot_id,
          examinationId: booking.exam_id
        }))
      } catch (error) {
        console.error('Failed to load bookings:', error)

        this.notice = error.message || 'Unable to load your bookings.'
        this.noticeType = 'error'
      }
    },

    viewBooking(booking) {
      this.selectedBooking = booking
      this.modal = 'details'
      this.notice = ''
    },

    openCancel(booking) {
      this.selectedBooking = booking
      this.modal = 'cancel'
      this.notice = ''
    },

    closeModal() {
      if (this.cancelling) return

      this.modal = null
      this.selectedBooking = null
    },

    async handleCancellation() {
      if (!this.selectedBooking || this.cancelling) return

      this.cancelling = true

      try {
        await cancelBooking(this.selectedBooking.id)

        this.modal = null
        this.selectedBooking = null

        this.notice = 'Your examination booking has been cancelled successfully.'
        this.noticeType = 'success'

        await this.loadBookings()
      } catch (error) {
        console.error('Booking cancellation failed:', error)

        this.notice = error.message || 'Unable to cancel your booking.'
        this.noticeType = 'error'
      } finally {
        this.cancelling = false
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

.booking-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  background: white;
  border-radius: 20px;
}

.cancel-modal {
  padding: 28px;
}

.cancel-modal p {
  font-size: 14px;
}
</style>