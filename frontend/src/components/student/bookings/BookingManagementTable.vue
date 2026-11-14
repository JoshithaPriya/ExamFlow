<template>
  <div class="dashboard-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">My Bookings</h5>
        <p class="text-muted small mb-0">
          View and manage your examination bookings.
        </p>
      </div>

      <span class="booking-count">
        {{ filteredBookings.length }} booking(s)
      </span>
    </div>

    <!-- Search and Filter -->
    <div class="row g-3 mb-4">
      <div class="col-md-7">
        <div class="search-box">
          <i class="bi bi-search"></i>
          <input
            v-model="searchQuery"
            type="text"
            class="form-control"
            placeholder="Search by examination name..."
          />
        </div>
      </div>

      <div class="col-md-5">
        <select
          v-model="selectedStatus"
          class="form-select filter-select"
        >
          <option value="all">All Bookings</option>
          <option value="confirmed">Confirmed</option>
          <option value="pending">Pending</option>
          <option value="cancelled">Cancelled</option>
          <option value="completed">Completed</option>
        </select>
      </div>
    </div>

    <!-- Booking Table -->
    <div class="table-responsive">
      <table class="table align-middle booking-table">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Exam Date</th>
            <th>Time</th>
            <th>Examiner</th>
            <th>Status</th>
            <th class="text-end">Actions</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="booking in filteredBookings"
            :key="booking.id"
          >
            <td>
              <div class="fw-semibold">
                {{ booking.examinationName }}
              </div>
              <div class="text-muted small">
                {{ booking.courseName || 'Course details unavailable' }}
              </div>
            </td>

            <td>{{ formatDate(booking.date) }}</td>

            <td>
              {{ booking.startTime || '—' }}
              <span v-if="booking.endTime">
                – {{ booking.endTime }}
              </span>
            </td>

            <td>{{ booking.examinerName || '—' }}</td>

            <td>
              <span
                class="status-badge"
                :class="getStatusClass(booking.status)"
              >
                {{ formatStatus(booking.status) }}
              </span>
            </td>

            <td>
              <div class="d-flex justify-content-end gap-2">
                <button
                  type="button"
                  class="action-button view-button"
                  title="View booking"
                  @click="$emit('view', booking)"
                >
                  <i class="bi bi-eye"></i>
                </button>

                <button
                  v-if="canManage(booking)"
                  type="button"
                  class="action-button edit-button"
                  title="Reschedule booking"
                  @click="$emit('reschedule', booking)"
                >
                  <i class="bi bi-calendar2-week"></i>
                </button>

                <button
                  v-if="canManage(booking)"
                  type="button"
                  class="action-button delete-button"
                  title="Cancel booking"
                  @click="$emit('cancel', booking)"
                >
                  <i class="bi bi-x-circle"></i>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Empty State -->
    <div
      v-if="filteredBookings.length === 0"
      class="empty-state"
    >
      <i class="bi bi-calendar-x"></i>

      <h6 class="fw-semibold mt-3">
        {{ bookings.length === 0 ? 'No Bookings Yet' : 'No Matching Bookings' }}
      </h6>

      <p class="text-muted small mb-0">
        {{
          bookings.length === 0
            ? 'Your examination bookings will appear here.'
            : 'Try changing your search or status filter.'
        }}
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookingManagementTable',

  props: {
    bookings: {
      type: Array,
      default: () => []
    }
  },

  emits: ['view', 'reschedule', 'cancel'],

  data() {
    return {
      searchQuery: '',
      selectedStatus: 'all'
    }
  },

  computed: {
    filteredBookings() {
      const query = this.searchQuery.trim().toLowerCase()

      return this.bookings.filter(booking => {
        const examinationName =
          (booking.examinationName || '').toLowerCase()

        const matchesSearch = examinationName.includes(query)

        const status = (booking.status || '').toLowerCase()
        const matchesStatus =
          this.selectedStatus === 'all' ||
          status === this.selectedStatus

        return matchesSearch && matchesStatus
      })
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

    formatStatus(status) {
      if (!status) return 'Unknown'

      return status
        .replace(/_/g, ' ')
        .replace(/\b\w/g, character => character.toUpperCase())
    },

    getStatusClass(status) {
      const normalizedStatus = (status || '').toLowerCase()

      const classes = {
        confirmed: 'status-confirmed',
        pending: 'status-pending',
        cancelled: 'status-cancelled',
        completed: 'status-completed'
      }

      return classes[normalizedStatus] || 'status-unknown'
    },

    canManage(booking) {
      const status = (booking.status || '').toLowerCase()

      return ['confirmed', 'pending'].includes(status)
    }
  }
}
</script>

<style scoped>
.dashboard-card {
  background: var(--surface);
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
  padding: 24px;
}

.booking-count {
  padding: 7px 14px;
  border-radius: 30px;
  background: #fff0e4;
  color: var(--primary);
  font-size: 12px;
  font-weight: 600;
}

.search-box {
  position: relative;
}

.search-box i {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
}

.search-box .form-control {
  padding: 11px 14px 11px 40px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
}

.filter-select {
  padding: 11px 14px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
}

.search-box .form-control:focus,
.filter-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.booking-table {
  min-width: 800px;
}

.booking-table thead th {
  padding: 14px 12px;
  background: #fff8f1;
  color: #777;
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  border-bottom: 1px solid var(--border-color);
}

.booking-table tbody td {
  padding: 16px 12px;
  font-size: 13px;
  border-bottom: 1px solid #f4eee9;
}

.status-badge {
  display: inline-block;
  padding: 6px 11px;
  border-radius: 30px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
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

.action-button {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: 9px;
  background: #f7f5f2;
  transition: 0.2s ease;
}

.action-button:hover {
  transform: translateY(-2px);
}

.view-button {
  color: #555;
}

.edit-button {
  color: var(--primary);
  background: #fff0e4;
}

.delete-button {
  color: #dc3545;
  background: #fde8e8;
}

.empty-state {
  padding: 45px 15px;
  text-align: center;
}

.empty-state > i {
  font-size: 42px;
  color: #e8b18b;
}

.empty-state p {
  max-width: 350px;
  margin: 0 auto;
}

@media (max-width: 576px) {
  .dashboard-card {
    padding: 17px;
  }
}
</style>