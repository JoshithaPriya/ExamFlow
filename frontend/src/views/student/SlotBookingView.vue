
<template>
  <DashboardLayout
    role="student"
    title="Book an Examination"
    description="Choose an examination and reserve an available slot."
  >
    <div class="dashboard-card">
      <label class="form-label fw-semibold">Select Examination</label>

      <select
        v-model="selectedExaminationId"
        class="form-select mb-3"
        @change="loadSlots"
      >
        <option value="">Choose an examination</option>
        <option
          v-for="exam in examinations"
          :key="exam.exam_id"
          :value="String(exam.exam_id)"
        >
          {{ exam.exam_name }}
        </option>
      </select>

      <p v-if="loading" class="text-muted">Loading...</p>
      <p v-if="error" class="text-danger">{{ error }}</p>
      <p v-if="notice" class="text-success">{{ notice }}</p>

      <AvailableSlots
        v-if="selectedExaminationId && !loading"
        :slots="slots"
        :selected-slot-id="selectedSlot ? selectedSlot.id : null"
        @select="selectSlot"
      />

      <p
        v-if="!selectedExaminationId && !loading"
        class="text-muted mt-3"
      >
        Select an examination to view available slots.
      </p>
    </div>

    <div
      v-if="showConfirmation"
      class="modal-backdrop-custom"
      @click.self="showConfirmation = false"
    >
      <div class="confirmation-modal">
  <BookingConfirmation
  :examination="selectedExamination"
  :selected-slot="selectedSlot"
  @confirm="confirmBooking"
  @cancel="showConfirmation = false"
/>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import AvailableSlots from '@/components/student/bookings/AvailableSlots.vue'
import BookingConfirmation from '@/components/student/bookings/BookingConfirmation.vue'
import {
  getAvailableExaminations,
  getAvailableSlots,
  bookSlot
} from '@/services/studentService'

export default {
  name: 'StudentSlotBookingView',

  components: {
    DashboardLayout,
    AvailableSlots,
    BookingConfirmation
  },

  data() {
    return {
      examinations: [],
      slots: [],
      selectedExaminationId: '',
      selectedSlot: null,
      showConfirmation: false,
      loading: false,
      error: '',
      notice: ''
    }
  },

  computed: {
    selectedExamination() {
      return this.examinations.find(
        exam => String(exam.exam_id) === this.selectedExaminationId
      ) || null
    }
  },

  async created() {
    try {
      this.loading = true
      this.examinations = await getAvailableExaminations()

      const id = this.$route.query.examinationId
      if (id) {
        this.selectedExaminationId = String(id)
        await this.loadSlots()
      }
    } catch (error) {
      this.error = error.message
    } finally {
      this.loading = false
    }
  },

  methods: {
    async loadSlots() {
      this.slots = []
      this.selectedSlot = null
      this.notice = ''
      this.error = ''

      if (!this.selectedExaminationId) return

      try {
        this.loading = true

        const data = await getAvailableSlots(
          this.selectedExaminationId
        )

        this.slots = data.map(slot => ({
          ...slot,
          id: slot.slot_id,
          examinationId: this.selectedExaminationId,
          date: slot.exam_date
        }))
      } catch (error) {
        this.error = error.message
      } finally {
        this.loading = false
      }
    },

    selectSlot(slot) {
      this.selectedSlot = slot
      this.showConfirmation = true
    },

    async confirmBooking() {
      try {
        await bookSlot(this.selectedSlot.slot_id)
        this.showConfirmation = false
        this.selectedSlot = null
        this.notice = 'Your examination slot has been booked.'
        await this.loadSlots()
      } catch (error) {
        this.error = error.message
      }
    }
  }
}
</script>

<style scoped>
.dashboard-card {
  padding: 24px;
  background: var(--surface);
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
}

.form-select {
  max-width: 550px;
  padding: 12px;
  border-radius: 12px;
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
}



.confirmation-modal {
  width: 100%;
  max-width: 550px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  overflow-x: hidden;
  background: white;
  border-radius: 20px;
  padding: 22px;
  box-sizing: border-box;
}

.confirmation-modal::-webkit-scrollbar {
  width: 5px;
}

.confirmation-modal::-webkit-scrollbar-thumb {
  background: #d1d5db;
  border-radius: 10px;
}
</style>
