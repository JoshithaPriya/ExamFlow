
<template>
  <div class="recent-bookings-card">
    <div class="section-heading">
      <div>
        <h5>Recent Bookings</h5>
        <p>Track the status of your examination slot bookings.</p>
      </div>

      <router-link
        to="/student/bookings"
        class="view-all-link"
      >
        View All
        <i class="bi bi-arrow-right ms-1"></i>
      </router-link>
    </div>

    <div v-if="bookings.length" class="booking-list">
      <div
        v-for="booking in recentBookings"
        :key="booking.id"
        class="booking-item"
      >
        <div class="booking-icon">
          <i class="bi bi-calendar-check"></i>
        </div>

        <div class="booking-details">
          <h6>{{ booking.examinationName || 'Examination' }}</h6>

          <p>{{ booking.courseName || 'Course not specified' }}</p>

          <div class="booking-meta">
            <span>
              <i class="bi bi-calendar3 me-1"></i>
              {{ formatDate(booking.date) }}
            </span>

            <span>
              <i class="bi bi-clock me-1"></i>
              {{ booking.startTime || '—' }}
            </span>
          </div>
        </div>

        <span
          :class="['booking-status', statusClass(booking.status)]"
        >
          {{ formatStatus(booking.status) }}
        </span>
      </div>
    </div>

    <div v-else class="empty-state">
      <div class="empty-icon">
        <i class="bi bi-calendar2-plus"></i>
      </div>

      <h6>No bookings yet</h6>

      <p>
        Your examination slot bookings will appear here once you book a slot.
      </p>

      <router-link
        to="/student/examinations"
        class="browse-link"
      >
        Find Examinations
        <i class="bi bi-arrow-right ms-1"></i>
      </router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: 'RecentBookings',

  props: {
    bookings: {
      type: Array,
      default: () => []
    }
  },

  computed: {
    recentBookings() {
      return [...this.bookings]
        .sort((first, second) => {
          return new Date(second.createdAt || second.date || 0) -
            new Date(first.createdAt || first.date || 0)
        })
        .slice(0, 5)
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

    statusClass(status) {
      const value = (status || '').toLowerCase()

      if (value === 'confirmed') return 'status-confirmed'
      if (value === 'pending') return 'status-pending'
      if (value === 'cancelled') return 'status-cancelled'
      if (value === 'completed') return 'status-completed'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.recent-bookings-card {
  padding: 24px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
  margin-bottom: 20px;
}

.section-heading h5 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 5px;
}

.section-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.view-all-link,
.browse-link {
  color: var(--primary);
  font-size: 11px;
  font-weight: 500;
  white-space: nowrap;
}

.view-all-link:hover,
.browse-link:hover {
  color: #cf6120;
}

.booking-list {
  display: flex;
  flex-direction: column;
}

.booking-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 17px 0;
  border-bottom: 1px solid #f5eee8;
}

.booking-item:last-child {
  border-bottom: none;
}

.booking-icon {
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 19px;
}

.booking-details {
  flex: 1;
  min-width: 0;
}

.booking-details h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 4px;
}

.booking-details p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 7px;
}

.booking-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.booking-meta span {
  color: #888888;
  font-size: 10px;
}

.booking-status {
  flex-shrink: 0;
  padding: 6px 11px;
  border-radius: 50px;
  font-size: 10px;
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

.status-completed {
  background: #e8efff;
  color: #3156a5;
}

.status-default {
  background: #f1f1f1;
  color: #666666;
}

.empty-state {
  padding: 35px 15px;
  text-align: center;
}

.empty-icon {
  width: 55px;
  height: 55px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 14px;
  border-radius: 17px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 23px;
}

.empty-state h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 7px;
}

.empty-state p {
  max-width: 330px;
  margin: 0 auto 12px;
  color: var(--text-muted);
  font-size: 11px;
  line-height: 1.6;
}

@media (max-width: 576px) {
  .recent-bookings-card {
    padding: 17px;
  }

  .booking-item {
    flex-wrap: wrap;
  }

  .booking-status {
    margin-left: 58px;
  }
}
</style>
