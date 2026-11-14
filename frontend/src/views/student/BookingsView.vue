
<template>
  <DashboardLayout role="student" title="My Bookings">
    <BookingManagementTable
      :bookings="bookings"
      @view="viewBooking"
      @reschedule="openReschedule"
      @cancel="openCancel"
    />

    <!-- Booking Details -->
    <div v-if="selectedBooking && modal === 'details'" class="modal-backdrop-custom">
      <div class="booking-modal">
        <BookingDetails :booking="selectedBooking" @close="closeModal" />
      </div>
    </div>

    <!-- Reschedule Booking -->
    <div v-if="selectedBooking && modal === 'reschedule'" class="modal-backdrop-custom">
      <div class="booking-modal">
        <RescheduleBooking
          :booking="selectedBooking"
          :slots="slots"
          @reschedule="handleReschedule"
          @cancel="closeModal"
        />
      </div>
    </div>

    <!-- Cancel Booking -->
    <div v-if="selectedBooking && modal === 'cancel'" class="modal-backdrop-custom">
      <div class="booking-modal cancel-modal">
        <h5 class="fw-bold">Cancel Booking?</h5>
        <p class="text-muted">
          Are you sure you want to cancel this examination booking?
        </p>

        <div class="d-flex justify-content-end gap-2">
          <button class="btn btn-light" @click="closeModal">Keep Booking</button>
          <button class="btn btn-danger" @click="handleCancellation">
            Confirm Cancellation
          </button>
        </div>
      </div>
    </div>

    <p v-if="notice" class="alert alert-info mt-3">{{ notice }}</p>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import BookingManagementTable from '@/components/student/bookings/BookingManagementTable.vue'
import BookingDetails from '@/components/student/bookings/BookingDetails.vue'
import RescheduleBooking from '@/components/student/bookings/RescheduleBooking.vue'

export default {
  name: 'StudentBookingsView',

  components: {
    DashboardLayout,
    BookingManagementTable,
    BookingDetails,
    RescheduleBooking
  },

  data() {
    return {
      bookings: [],
      slots: [],
      selectedBooking: null,
      modal: null,
      notice: ''
    }
  },

  methods: {
    viewBooking(booking) {
      this.selectedBooking = booking
      this.modal = 'details'
    },

    openReschedule(booking) {
      this.selectedBooking = booking
      this.modal = 'reschedule'
    },

    openCancel(booking) {
      this.selectedBooking = booking
      this.modal = 'cancel'
    },

    closeModal() {
      this.modal = null
      this.selectedBooking = null
    },

    handleReschedule() {
      this.closeModal()
      this.notice = 'Rescheduling will be available after backend integration.'
    },

    handleCancellation() {
      this.closeModal()
      this.notice = 'Cancellation will be available after backend integration.'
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