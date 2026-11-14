<template>
  <DashboardLayout
    role="student"
    title="Book an Examination"
    description="Choose an examination and reserve an available slot."
  >
    <div class="bookings-page">
      <div class="page-heading mb-4">
        <div>
          <h4 class="fw-bold mb-1">Available Slots</h4>
          <p class="text-muted mb-0">
            Select an examination to view its available slots.
          </p>
        </div>
      </div>

      <!-- Examination Selection -->
      <section class="dashboard-card mb-4">
        <label for="examinationSelect" class="form-label fw-semibold">
          Select Examination
        </label>

        <select
          id="examinationSelect"
          v-model="selectedExaminationId"
          class="form-select"
          @change="handleExaminationChange"
        >
          <option value="">Choose an examination</option>

          <option
            v-for="examination in examinations"
            :key="examination.id"
            :value="String(examination.id)"
          >
            {{ examination.name }}
          </option>
        </select>

        <p
          v-if="examinations.length === 0"
          class="text-muted small mt-2 mb-0"
        >
          No examinations are currently available for booking.
        </p>
      </section>

      <!-- Selected Examination Details -->
      <section
        v-if="selectedExamination"
        class="dashboard-card mb-4"
      >
        <div class="d-flex justify-content-between align-items-start flex-wrap gap-3">
          <div>
            <span class="text-muted small">Selected examination</span>
            <h5 class="fw-bold mt-1 mb-1">
              {{ selectedExamination.name }}
            </h5>
            <p class="text-muted mb-0">
              {{ selectedExamination.courseName || 'Course details unavailable' }}
            </p>
          </div>

          <span class="badge rounded-pill text-bg-warning">
            {{ filteredSlots.length }} available slot(s)
          </span>
        </div>
      </section>

      <!-- Available Slots -->
      <section v-if="selectedExamination">
        <AvailableSlots
          :slots="filteredSlots"
          :selected-slot-id="selectedSlot ? selectedSlot.id : null"
          @select="selectSlot"
        />
      </section>

      <section
        v-else
        class="dashboard-card text-center py-5"
      >
        <i class="bi bi-calendar2-week empty-icon"></i>
        <h5 class="fw-semibold mt-3">Select an Examination</h5>
        <p class="text-muted mb-0">
          Available booking slots will appear here after you select an examination.
        </p>
      </section>

      <!-- Booking Notice -->
      <div
        v-if="notice"
        class="alert alert-info mt-4"
        role="alert"
      >
        {{ notice }}
      </div>
    </div>

    <!-- Booking Confirmation Modal -->
    <div
      v-if="showConfirmation"
      class="modal-backdrop-custom"
      @click.self="closeConfirmation"
    >
      <div class="confirmation-modal">
        <BookingConfirmation
          :examination="selectedExamination"
          :slot="selectedSlot"
          @confirm="handleBookingConfirmation"
          @cancel="closeConfirmation"
        />
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import AvailableSlots from '@/components/student/bookings/AvailableSlots.vue'
import BookingConfirmation from '@/components/student/bookings/BookingConfirmation.vue'

export default {
  name: 'StudentBookingsView',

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
      notice: ''
    }
  },

  computed: {
    selectedExamination() {
      return this.examinations.find(
        examination =>
          String(examination.id) === String(this.selectedExaminationId)
      ) || null
    },

    filteredSlots() {
      if (!this.selectedExaminationId) {
        return []
      }

      return this.slots.filter(
        slot =>
          String(slot.examinationId) ===
          String(this.selectedExaminationId)
      )
    }
  },

  created() {
    const examinationId = this.$route.query.examinationId

    if (examinationId) {
      this.selectedExaminationId = String(examinationId)
    }
  },

  methods: {
    handleExaminationChange() {
      this.selectedSlot = null
      this.notice = ''
    },

    selectSlot(slot) {
      this.selectedSlot = slot
      this.notice = ''
      this.showConfirmation = true
    },

    closeConfirmation() {
      this.showConfirmation = false
    },

    handleBookingConfirmation() {
      this.showConfirmation = false
      this.notice =
        'Booking submission is not connected yet. It will be available after backend integration.'
    }
  }
}
</script>

<style scoped>
.bookings-page {
  width: 100%;
}

.page-heading h4 {
  color: var(--text-dark);
}

.dashboard-card {
  background: var(--surface);
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
  padding: 24px;
}

.form-label {
  font-size: 14px;
}

.form-select {
  max-width: 550px;
  padding: 12px 15px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
}

.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.empty-icon {
  font-size: 42px;
  color: var(--primary);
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
}

.confirmation-modal {
  width: 100%;
  max-width: 550px;
  max-height: 90vh;
  overflow-y: auto;
  background: white;
  border-radius: 20px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

@media (max-width: 576px) {
  .dashboard-card {
    padding: 18px;
  }

  .modal-backdrop-custom {
    padding: 12px;
  }
}
</style>