

<template>
  <div v-if="booking" class="booking-details">
    <div class="details-heading">
      <div>
        <h5>Booking Details</h5>
        <p>Information about the selected student booking.</p>
      </div>

      <button
        type="button"
        class="close-button"
        aria-label="Close details"
        @click="$emit('close')"
      >
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <div class="student-profile">
      <div class="student-avatar">
        {{ getInitials(booking.student_name) }}
      </div>

      <div>
        <h6>{{ booking.student_name || 'Unnamed student' }}</h6>
        <p>{{ booking.student_email || 'Email not available' }}</p>
      </div>

      <span :class="['status-badge', statusClass(booking.status)]">
        {{ formatStatus(booking.status) }}
      </span>
    </div>

    <div class="details-section">
      <h6 class="section-title">Student Information</h6>

      <div class="detail-grid">
        <div class="detail-item">
          <span>Student ID</span>
          <strong>{{ booking.student_id || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>Contact Number</span>
          <strong>{{ booking.contact_number || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>Email</span>
          <strong>{{ booking.student_email || '—' }}</strong>
        </div>
      </div>
    </div>

    <div class="details-section">
      <h6 class="section-title">Examination Information</h6>

      <div class="detail-grid">
        <div class="detail-item">
          <span>Examination</span>
          <strong>{{ booking.examination_name || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>Course</span>
          <strong>{{ booking.course_name || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>Booking ID</span>
          <strong>{{ booking.booking_id || '—' }}</strong>
        </div>
      </div>
    </div>

    <div class="details-section">
      <h6 class="section-title">Slot Information</h6>

      <div class="detail-grid">
        <div class="detail-item">
          <span>Slot Date</span>
          <strong>{{ formatDate(booking.date) }}</strong>
        </div>

        <div class="detail-item">
          <span>Start Time</span>
          <strong>{{ booking.start_time || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>End Time</span>
          <strong>{{ booking.end_time || '—' }}</strong>
        </div>

        <div class="detail-item">
          <span>Maximum Capacity</span>
          <strong>{{ booking.maximum_capacity ?? '—' }}</strong>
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

  <div v-else class="no-booking">
    <i class="bi bi-info-circle"></i>
    <p>No booking selected.</p>
  </div>
</template>

<script>
export default {
  name: 'BookingDetails',

  props: {
    booking: {
      type: Object,
      default: null
    }
  },

  emits: ['close'],

  methods: {
    getInitials(name) {
      if (!name) return '?'

      return name
        .trim()
        .split(/\s+/)
        .slice(0, 2)
        .map(part => part.charAt(0).toUpperCase())
        .join('')
    },

    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) return date

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    },

    formatStatus(status) {
      if (!status) return 'Unknown'

      return status.charAt(0).toUpperCase() + status.slice(1)
    },

    statusClass(status) {
      const value = (status || '').toLowerCase()

      if (value === 'booked') return 'status-confirmed'
      if (value === 'cancelled') return 'status-cancelled'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.booking-details {
  background: #ffffff;
  border-radius: 18px;
}

.details-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
  margin-bottom: 24px;
}

.details-heading h5 {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 5px;
}

.details-heading p {
  color: var(--text-muted);
  font-size: 12px;
  margin-bottom: 0;
}

.close-button {
  width: 34px;
  height: 34px;
  flex-shrink: 0;
  border: none;
  border-radius: 50%;
  background: #f5f5f5;
  color: #555555;
}

.close-button:hover {
  background: #eeeeee;
}

.student-profile {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 18px;
  margin-bottom: 24px;
  background: #fff8f2;
  border: 1px solid #f7e9dc;
  border-radius: 15px;
}

.student-avatar {
  width: 48px;
  height: 48px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #ffe3d0;
  color: var(--primary);
  font-size: 15px;
  font-weight: 600;
}

.student-profile h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 4px;
}

.student-profile p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
  overflow-wrap: anywhere;
}

.status-badge {
  margin-left: auto;
  flex-shrink: 0;
  padding: 6px 12px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 500;
}

.status-confirmed {
  background: #e8f6ed;
  color: #198754;
}

.status-pending {
  background: #fff4df;
  color: #b7791f;
}

.status-cancelled {
  background: #fff0f0;
  color: #dc3545;
}

.status-default {
  background: #f1f1f1;
  color: #666666;
}

.details-section {
  padding: 18px 0;
  border-bottom: 1px solid var(--border-color);
}

.section-title {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 16px;
}

.detail-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}

.detail-item span {
  color: var(--text-muted);
  font-size: 11px;
}

.detail-item strong {
  color: var(--text-dark);
  font-size: 12px;
  font-weight: 500;
  overflow-wrap: anywhere;
}

.details-footer {
  display: flex;
  justify-content: flex-end;
  margin-top: 22px;
}

.secondary-button {
  border: none;
  border-radius: 50px;
  background: #f1f1f1;
  color: #444444;
  padding: 9px 22px;
  font-size: 12px;
}

.secondary-button:hover {
  background: #e5e5e5;
}

.no-booking {
  padding: 30px;
  text-align: center;
  color: var(--text-muted);
}

.no-booking i {
  font-size: 24px;
  margin-bottom: 10px;
}

.no-booking p {
  font-size: 13px;
  margin-bottom: 0;
}

@media (max-width: 576px) {
  .student-profile {
    flex-wrap: wrap;
  }

  .student-profile .status-badge {
    margin-left: 62px;
  }

  .detail-grid {
    grid-template-columns: 1fr;
  }
}
</style>
