<template>
  <div class="reschedule-form">
    <div class="form-header">
      <div>
        <span class="section-label">MANAGE BOOKING</span>
        <h5 class="fw-bold mt-2 mb-1">Reschedule Examination</h5>
        <p class="text-muted small mb-0">
          Choose a new available slot for your examination.
        </p>
      </div>

      <button
        type="button"
        class="close-button"
        aria-label="Close"
        @click="$emit('cancel')"
      >
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <form class="form-body" @submit.prevent="submitReschedule">
      <!-- Current Booking -->
      <div class="current-booking">
        <span class="text-muted small">Current Booking</span>

        <h6 class="fw-semibold mt-2 mb-2">
          {{ booking.examinationName || 'Examination' }}
        </h6>

        <div class="current-booking-info">
          <span>
            <i class="bi bi-calendar3"></i>
            {{ formatDate(booking.date) }}
          </span>

          <span>
            <i class="bi bi-clock"></i>
            {{ booking.startTime || '—' }}
            <template v-if="booking.endTime">
              – {{ booking.endTime }}
            </template>
          </span>
        </div>
      </div>

      <!-- Available Slot Selection -->
      <div class="mb-4">
        <label for="newSlot" class="form-label fw-semibold">
          Select New Slot <span class="text-danger">*</span>
        </label>

        <select
          id="newSlot"
          v-model="selectedSlotId"
          class="form-select"
          required
        >
          <option value="" disabled>
            Choose an available slot
          </option>

          <option
            v-for="slot in availableSlots"
            :key="slot.id"
            :value="String(slot.id)"
          >
            {{ formatDate(slot.date) }} |
            {{ slot.startTime }} – {{ slot.endTime }}
            | {{ slot.examinerName || 'Examiner not assigned' }}
          </option>
        </select>

        <p
          v-if="availableSlots.length === 0"
          class="text-muted small mt-2 mb-0"
        >
          No alternative slots are currently available.
        </p>
      </div>

      <!-- Selected Slot Details -->
      <div
        v-if="selectedSlot"
        class="selected-slot"
      >
        <h6 class="fw-semibold mb-3">
          <i class="bi bi-calendar-check me-2"></i>
          New Slot Details
        </h6>

        <div class="slot-detail">
          <span>Date</span>
          <strong>{{ formatDate(selectedSlot.date) }}</strong>
        </div>

        <div class="slot-detail">
          <span>Time</span>
          <strong>
            {{ selectedSlot.startTime }} – {{ selectedSlot.endTime }}
          </strong>
        </div>

        <div class="slot-detail">
          <span>Examiner</span>
          <strong>
            {{ selectedSlot.examinerName || 'Not assigned' }}
          </strong>
        </div>

        <div class="slot-detail">
          <span>Available Seats</span>
          <strong>{{ remainingSeats(selectedSlot) }}</strong>
        </div>
      </div>

      <p v-if="errorMessage" class="text-danger small mt-3 mb-0">
        {{ errorMessage }}
      </p>

      <div class="form-actions">
        <button
          type="button"
          class="cancel-button"
          @click="$emit('cancel')"
        >
          Cancel
        </button>

        <button
          type="submit"
          class="primary-button"
          :disabled="!selectedSlot"
        >
          Confirm New Slot
        </button>
      </div>
    </form>
  </div>
</template>

<script>
export default {
  name: 'RescheduleBooking',

  props: {
    booking: {
      type: Object,
      required: true
    },

    slots: {
      type: Array,
      default: () => []
    }
  },

  emits: ['reschedule', 'cancel'],

  data() {
    return {
      selectedSlotId: '',
      errorMessage: ''
    }
  },

  computed: {
    availableSlots() {
      const currentSlotId = this.booking.slotId

      return this.slots.filter(slot => {
        const isSameSlot =
          currentSlotId != null &&
          String(slot.id) === String(currentSlotId)

        const status = (slot.status || 'available').toLowerCase()
        const capacity = Number(slot.capacity || 0)
        const bookedCount = Number(slot.bookedCount || 0)

        return (
          !isSameSlot &&
          String(slot.examinationId) === String(this.booking.examinationId) &&
          status === 'available' &&
          capacity > bookedCount
        )
      })
    },

    selectedSlot() {
      return this.availableSlots.find(
        slot => String(slot.id) === String(this.selectedSlotId)
      ) || null
    }
  },

  watch: {
    booking: {
      immediate: true,
      handler() {
        this.selectedSlotId = ''
        this.errorMessage = ''
      }
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(date)

      if (Number.isNaN(parsedDate.getTime())) {
        return date
      }

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    },

    remainingSeats(slot) {
      const capacity = Number(slot.capacity || 0)
      const bookedCount = Number(slot.bookedCount || 0)

      return Math.max(0, capacity - bookedCount)
    },

    submitReschedule() {
      this.errorMessage = ''

      if (!this.selectedSlot) {
        this.errorMessage = 'Please select an available slot.'
        return
      }

      this.$emit('reschedule', {
        booking: this.booking,
        newSlot: this.selectedSlot
      })
    }
  }
}
</script>

<style scoped>
.reschedule-form {
  width: 100%;
  background: white;
  border-radius: 20px;
  overflow: hidden;
}

.form-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
  padding: 24px;
  background: #fff8f1;
  border-bottom: 1px solid var(--border-color);
}

.section-label {
  color: var(--primary);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 1.2px;
}

.form-header h5 {
  color: var(--text-dark);
}

.close-button {
  width: 34px;
  height: 34px;
  flex-shrink: 0;
  border: none;
  border-radius: 50%;
  background: white;
  color: #666;
}

.close-button:hover {
  color: var(--primary);
  background: #ffeadb;
}

.form-body {
  padding: 24px;
}

.current-booking {
  padding: 16px;
  margin-bottom: 24px;
  background: #faf8f5;
  border-radius: 13px;
}

.current-booking h6 {
  color: var(--text-dark);
}

.current-booking-info {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
}

.current-booking-info span {
  color: #777;
  font-size: 12px;
}

.current-booking-info i {
  color: var(--primary);
  margin-right: 5px;
}

.form-label {
  font-size: 13px;
}

.form-select {
  padding: 12px 14px;
  border: 1px solid var(--border-color);
  border-radius: 11px;
  font-size: 13px;
}

.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.selected-slot {
  padding: 17px;
  background: #fff8f1;
  border: 1px solid #f5dfcc;
  border-radius: 13px;
}

.selected-slot h6 {
  color: var(--primary);
  font-size: 13px;
}

.slot-detail {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  padding: 9px 0;
  border-bottom: 1px solid #f0e5dc;
}

.slot-detail:last-child {
  border-bottom: none;
}

.slot-detail span {
  color: var(--text-muted);
  font-size: 12px;
}

.slot-detail strong {
  color: var(--text-dark);
  font-size: 12px;
  text-align: right;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 25px;
}

.cancel-button,
.primary-button {
  padding: 10px 20px;
  border-radius: 30px;
  font-size: 12px;
  font-weight: 600;
  transition: 0.2s ease;
}

.cancel-button {
  border: 1px solid var(--border-color);
  background: white;
  color: var(--text-dark);
}

.cancel-button:hover {
  background: #fff3e6;
}

.primary-button {
  border: none;
  background: var(--primary);
  color: white;
}

.primary-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-1px);
}

.primary-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 480px) {
  .form-header,
  .form-body {
    padding: 18px;
  }

  .form-actions {
    flex-direction: column-reverse;
  }

  .form-actions button {
    width: 100%;
  }
}
</style>