
<template>
  <div class="table-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">Student Bookings</h5>
        <p class="text-muted small mb-0">
          View and manage examination slot bookings.
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input v-model="searchQuery" type="text" placeholder="Search bookings..." />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Student</th>
            <th>Examination</th>
            <th>Examiner</th>
            <th>Exam Date</th>
            <th>Start Time</th>
            <th>Status</th>
            <th class="text-end">Actions</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="booking in filteredBookings" :key="booking.booking_id">
            <td class="fw-semibold">{{ booking.student_name }}</td>
            <td>{{ booking.exam_name }}</td>
            <td>{{ booking.examiner_name || '—' }}</td>
            <td>{{ formatDate(booking.exam_date) }}</td>
            <td>{{ booking.start_time || '—' }}</td>
            <td>
              <span
                class="status-badge"
                :class="getStatusClass(booking.status)"
              >
                {{ formatStatus(booking.status) }}
              </span>
            </td>
            <td class="text-end">
              <button
                type="button"
                class="action-button reschedule-button"
                title="Reschedule booking"
                @click="$emit('reschedule', booking)"
              >
                <i class="bi bi-calendar2-week"></i>
              </button>

              <button
                type="button"
                class="action-button reassign-button"
                title="Reassign examiner"
                @click="$emit('reassign', booking)"
              >
                <i class="bi bi-person-gear"></i>
              </button>
            </td>
          </tr>

          <tr v-if="filteredBookings.length === 0">
            <td colspan="7">
              <div class="empty-state">
                <i class="bi bi-calendar2-x"></i>
                <h6>No bookings found</h6>
                <p>Student examination bookings will appear here.</p>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookingTable',

  props: {
    bookings: {
      type: Array,
      default: () => []
    }
  },

  emits: ['reschedule', 'reassign'],

  data() {
    return {
      searchQuery: ''
    }
  },

  computed: {
    filteredBookings() {
      const query = this.searchQuery.toLowerCase().trim()

      if (!query) return this.bookings

      return this.bookings.filter(booking =>
        (booking.student_name || '').toLowerCase().includes(query) ||
        (booking.exam_name || '').toLowerCase().includes(query) ||
        (booking.examiner_name || '').toLowerCase().includes(query)
      )
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      return Number.isNaN(parsedDate.getTime())
        ? date
        : parsedDate.toLocaleDateString('en-IN', {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
          })
    },

    formatStatus(status) {
      if (!status) return 'Unknown'
      return status.charAt(0).toUpperCase() + status.slice(1)
    },

    getStatusClass(status) {
      const value = (status || '').toLowerCase()

      if (value === 'confirmed') return 'status-confirmed'
      if (value === 'completed') return 'status-completed'
      if (value === 'cancelled') return 'status-cancelled'
      if (value === 'pending') return 'status-pending'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.table-card {
  background: #fff;
  border-radius: 20px;
  padding: 24px;
  box-shadow: var(--card-shadow);
}

.search-box {
  display: flex;
  align-items: center;
  gap: 9px;
  min-width: 230px;
  padding: 9px 15px;
  border: 1px solid var(--border-color);
  border-radius: 50px;
  background: #fff8f1;
}

.search-box i {
  color: var(--text-muted);
}

.search-box input {
  width: 100%;
  border: none;
  outline: none;
  background: transparent;
  font-size: 13px;
}

.table thead th {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  border-bottom: 1px solid var(--border-color);
}

.table tbody td {
  padding: 14px 10px;
  font-size: 13px;
  white-space: nowrap;
  border-bottom: 1px solid #f6eee8;
}

.student-cell {
  display: flex;
  align-items: center;
  gap: 10px;
}

.student-avatar {
  width: 36px;
  height: 36px;
  display: flex;
  flex-shrink: 0;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #fff0dc;
  color: var(--primary);
  font-size: 12px;
  font-weight: 600;
}

.status-badge {
  display: inline-block;
  padding: 6px 11px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 600;
}

.status-confirmed {
  color: #198754;
  background: #e8f6ee;
}

.status-completed {
  color: #2563eb;
  background: #eff6ff;
}

.status-cancelled {
  color: #dc3545;
  background: #fff0f0;
}

.status-pending {
  color: #b7791f;
  background: #fff5d8;
}

.status-default {
  color: #6b7280;
  background: #f1f2f4;
}

.action-button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 9px;
  margin-left: 4px;
}

.reschedule-button {
  color: #b7791f;
  background: #fff5d8;
}

.reassign-button {
  color: var(--primary);
  background: #fff0dc;
}

.empty-state {
  padding: 45px 15px;
  text-align: center;
  color: var(--text-muted);
}

.empty-state i {
  display: block;
  margin-bottom: 12px;
  color: var(--primary);
  font-size: 35px;
}

.empty-state h6 {
  color: var(--text-dark);
  font-weight: 600;
}

.empty-state p {
  margin-bottom: 0;
  font-size: 12px;
}
</style>
