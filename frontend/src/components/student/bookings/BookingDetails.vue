<template>
  <div class="booking-details">
    <div class="details-header">
      <div>
        <span class="section-label">BOOKING DETAILS</span>
        <h5 class="fw-bold mt-2 mb-0">
          {{ booking.examinationName || 'Examination Details' }}
        </h5>
      </div>

      <button
        type="button"
        class="close-button"
        aria-label="Close"
        @click="$emit('close')"
      >
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <div class="details-body">
      <!-- Booking Status -->
      <div class="status-section">
        <span class="text-muted small">Booking Status</span>
        <span
          class="status-badge"
          :class="getStatusClass(booking.status)"
        >
          {{ formatStatus(booking.status) }}
        </span>
      </div>

      <!-- Examination Information -->
      <div class="detail-section">
        <h6 class="detail-heading">
          <i class="bi bi-journal-text"></i>
          Examination Information
        </h6>

        <div class="detail-grid">
          <div class="detail-item">
            <span>Examination</span>
            <strong>{{ booking.examinationName || '—' }}</strong>
          </div>

          <div class="detail-item">
            <span>Course</span>
            <strong>{{ booking.courseName || '—' }}</strong>
          </div>

          <div class="detail-item">
            <span>Duration</span>
            <strong>
              {{ booking.duration ? `${booking.duration} minutes` : '—' }}
            </strong>
          </div>

          <div class="detail-item">
            <span>Total Marks</span>
            <strong>{{ booking.totalMarks ?? '—' }}</strong>
          </div>
        </div>
      </div>

      <!-- Schedule Information -->
      <div class="detail-section">
        <h6 class="detail-heading">
          <i class="bi bi-calendar-event"></i>
          Schedule Information
        </h6>

        <div class="detail-grid">
          <div class="detail-item">
            <span>Examination Date</span>
            <strong>{{ formatDate(booking.date) }}</strong>
          </div>

          <div class="detail-item">
            <span>Start Time</span>
            <strong>{{ booking.startTime || '—' }}</strong>
          </div>

          <div class="detail-item">
            <span>End Time</span>
            <strong>{{ booking.endTime || '—' }}</strong>
          </div>

          <div class="detail-item">
            <span>Examiner</span>
            <strong>{{ booking.examinerName || '—' }}</strong>
          </div>
        </div>
      </div>

      <!-- Booking Information -->
      <div class="detail-section">
        <h6 class="detail-heading">
          <i class="bi bi-ticket-perforated"></i>
          Booking Information
        </h6>

        <div class="detail-grid">
          <div class="detail-item">
            <span>Booking ID</span>
            <strong>{{ booking.id ?? '—' }}</strong>
          </div>

          <div class="detail-item">
            <span>Booking Date</span>
            <strong>{{ formatDate(booking.createdAt) }}</strong>
          </div>
        </div>
      </div>
    </div>

    <div class="details-footer">
      <button
        type="button"
        class="secondary-button"
        @click="$emit('close')"
      >
        Close
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookingDetails',

  props: {
    booking: {
      type: Object,
      required: true
    }
  },

  emits: ['close'],

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(date)

      if (Number.isNaN(parsedDate.getTime())) {
        return date
      }

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'long',
        year: 'numeric'
      })
    },

    formatStatus(status) {
      if (!status) return 'Unknown'

      return status
        .replace(/_/g, ' ')
        .replace(/\b\w/g, character => character.toUpperCase())
    },

    getStatusClass(status) {
      const classes = {
        confirmed: 'status-confirmed',
        pending: 'status-pending',
        cancelled: 'status-cancelled',
        completed: 'status-completed'
      }

      return classes[(status || '').toLowerCase()] || 'status-unknown'
    }
  }
}
</script>

<style scoped>
.booking-details {
  width: 100%;
  background: #fff;
  border-radius: 20px;
  overflow: hidden;
}

.details-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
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

.details-header h5 {
  color: var(--text-dark);
}

.close-button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 50%;
  background: #fff;
  color: #666;
  transition: 0.2s ease;
}

.close-button:hover {
  color: var(--primary);
  background: #ffeadb;
}

.details-body {
  padding: 24px;
  max-height: 65vh;
  overflow-y: auto;
}

.status-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  padding: 14px 16px;
  background: #faf8f5;
  border-radius: 12px;
}

.status-badge {
  padding: 7px 13px;
  border-radius: 30px;
  font-size: 11px;
  font-weight: 600;
}

.status-confirmed {
  background: #e4f6eb;
  color: #198754;
}

.status-pending {
  background: #fff3d6;
  color: #a87500;
}

.status-cancelled {
  background: #fde8e8;
  color: #dc3545;
}

.status-completed {
  background: #e8eaff;
  color: #5058a8;
}

.status-unknown {
  background: #eeeeee;
  color: #666;
}

.detail-section {
  margin-bottom: 25px;
}

.detail-section:last-child {
  margin-bottom: 0;
}

.detail-heading {
  display: flex;
  align-items: center;
  gap: 9px;
  margin-bottom: 17px;
  font-size: 14px;
  font-weight: 600;
}

.detail-heading i {
  color: var(--primary);
  font-size: 17px;
}

.detail-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 5px;
  min-width: 0;
}

.detail-item span {
  color: var(--text-muted);
  font-size: 11px;
}

.detail-item strong {
  color: var(--text-dark);
  font-size: 13px;
  font-weight: 600;
  overflow-wrap: anywhere;
}

.details-footer {
  display: flex;
  justify-content: flex-end;
  padding: 16px 24px;
  border-top: 1px solid var(--border-color);
}

.secondary-button {
  padding: 9px 22px;
  border: 1px solid var(--border-color);
  border-radius: 30px;
  background: white;
  color: var(--text-dark);
  font-size: 13px;
  font-weight: 500;
  transition: 0.2s ease;
}

.secondary-button:hover {
  background: #fff3e6;
  border-color: var(--primary);
}

@media (max-width: 480px) {
  .details-header,
  .details-body {
    padding: 18px;
  }

  .detail-grid {
    grid-template-columns: 1fr;
    gap: 14px;
  }
}
</style>