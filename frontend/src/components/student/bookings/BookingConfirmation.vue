
<template>
  <div class="booking-confirmation">
    <div class="confirmation-heading">
      <div class="confirmation-icon">
        <i class="bi bi-calendar2-check"></i>
      </div>

      <div>
        <h5>Confirm Your Booking</h5>
        <p>Review your examination details before confirming.</p>
      </div>
    </div>

    <div v-if="examination && slot" class="confirmation-content">
      <div class="exam-section">
        <span class="section-label">EXAMINATION DETAILS</span>

        <h6>{{ examination.name || 'Examination' }}</h6>

        <div class="detail-row">
          <i class="bi bi-book"></i>
          <span>Course</span>
          <strong>{{ examination.courseName || '—' }}</strong>
        </div>

        <div class="detail-row">
          <i class="bi bi-clock"></i>
          <span>Duration</span>
          <strong>
            {{ examination.duration || '—' }}
            {{ examination.duration ? 'minutes' : '' }}
          </strong>
        </div>

        <div class="detail-row">
          <i class="bi bi-award"></i>
          <span>Total Marks</span>
          <strong>{{ examination.totalMarks ?? '—' }}</strong>
        </div>
      </div>

      <div class="slot-section">
        <span class="section-label">SELECTED SLOT</span>

        <div class="detail-row">
          <i class="bi bi-calendar3"></i>
          <span>Date</span>
          <strong>{{ formatDate(slot.date) }}</strong>
        </div>

        <div class="detail-row">
          <i class="bi bi-clock-history"></i>
          <span>Time</span>
          <strong>
            {{ slot.startTime || '—' }} – {{ slot.endTime || '—' }}
          </strong>
        </div>

        <div class="detail-row">
          <i class="bi bi-person"></i>
          <span>Examiner</span>
          <strong>{{ slot.examinerName || '—' }}</strong>
        </div>

        <div class="detail-row">
          <i class="bi bi-people"></i>
          <span>Available Seats</span>
          <strong>{{ remainingSeats }}</strong>
        </div>
      </div>

      <div class="notice-box">
        <i class="bi bi-info-circle-fill"></i>
        <p>
          Please verify the examination and slot details carefully.
          Your booking will be submitted when you confirm.
        </p>
      </div>

      <div class="confirmation-actions">
        <button
          type="button"
          class="secondary-button"
          @click="$emit('cancel')"
        >
          Go Back
        </button>

        <button
          type="button"
          class="confirm-button"
          :disabled="remainingSeats <= 0"
          @click="$emit('confirm')"
        >
          <i class="bi bi-check-circle me-2"></i>
          Confirm Booking
        </button>
      </div>
    </div>

    <div v-else class="empty-state">
      <i class="bi bi-exclamation-circle"></i>
      <p>Please select an examination and an available slot.</p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookingConfirmation',

  props: {
    examination: {
      type: Object,
      default: null
    },

    slot: {
      type: Object,
      default: null
    }
  },

  emits: ['confirm', 'cancel'],

  computed: {
    remainingSeats() {
      if (!this.slot) return 0

      const capacity = Number(this.slot.capacity) || 0
      const bookedCount = Number(this.slot.bookedCount) || 0

      return Math.max(0, capacity - bookedCount)
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) {
        return date
      }

      return parsedDate.toLocaleDateString('en-IN', {
        weekday: 'long',
        day: '2-digit',
        month: 'long',
        year: 'numeric'
      })
    }
  }
}
</script>

<style scoped>
.booking-confirmation {
  background: #ffffff;
  border-radius: 18px;
}

.confirmation-heading {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 25px;
}

.confirmation-icon {
  width: 48px;
  height: 48px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 15px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 22px;
}

.confirmation-heading h5 {
  font-size: 17px;
  font-weight: 700;
  margin-bottom: 5px;
}

.confirmation-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.exam-section,
.slot-section {
  padding: 18px;
  margin-bottom: 15px;
  border: 1px solid var(--border-color);
  border-radius: 15px;
}

.section-label {
  display: block;
  margin-bottom: 15px;
  color: var(--primary);
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.8px;
}

.exam-section h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 17px;
}

.detail-row {
  display: grid;
  grid-template-columns: 20px minmax(90px, 1fr) minmax(0, 1.5fr);
  align-items: center;
  gap: 10px;
  padding: 11px 0;
  border-top: 1px solid #f5eee8;
}

.detail-row i {
  color: var(--primary);
  font-size: 14px;
}

.detail-row span {
  color: var(--text-muted);
  font-size: 11px;
}

.detail-row strong {
  color: var(--text-dark);
  font-size: 11px;
  font-weight: 500;
  text-align: right;
  overflow-wrap: anywhere;
}

.notice-box {
  display: flex;
  align-items: flex-start;
  gap: 11px;
  padding: 14px;
  margin: 18px 0;
  border-radius: 12px;
  background: #fff8e8;
  color: #9a701d;
}

.notice-box i {
  font-size: 16px;
  margin-top: 1px;
}

.notice-box p {
  font-size: 11px;
  line-height: 1.6;
  margin-bottom: 0;
}

.confirmation-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 22px;
}

.secondary-button,
.confirm-button {
  border: none;
  border-radius: 50px;
  padding: 11px 20px;
  font-size: 12px;
  font-weight: 500;
  transition: 0.2s ease;
}

.secondary-button {
  background: #f1f1f1;
  color: #444444;
}

.secondary-button:hover {
  background: #e5e5e5;
}

.confirm-button {
  background: var(--primary);
  color: #ffffff;
}

.confirm-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-2px);
}

.confirm-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.empty-state {
  padding: 35px 15px;
  text-align: center;
  color: var(--text-muted);
}

.empty-state i {
  display: block;
  margin-bottom: 10px;
  color: var(--primary);
  font-size: 26px;
}

.empty-state p {
  font-size: 12px;
  margin-bottom: 0;
}

@media (max-width: 576px) {
  .confirmation-actions {
    flex-direction: column-reverse;
  }

  .confirmation-actions button {
    width: 100%;
  }

  .detail-row {
    grid-template-columns: 18px minmax(75px, 1fr) minmax(0, 1.3fr);
    gap: 7px;
  }
}
</style>
