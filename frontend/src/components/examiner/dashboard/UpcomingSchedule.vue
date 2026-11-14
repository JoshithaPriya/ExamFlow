
<template>
  <div class="schedule-card">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h5 class="fw-bold mb-1">Upcoming Schedule</h5>
        <p class="text-muted small mb-0">
          Your scheduled examination slots.
        </p>
      </div>

      <div class="schedule-icon">
        <i class="bi bi-calendar-week"></i>
      </div>
    </div>

    <div v-if="sortedSlots.length > 0" class="schedule-list">
      <div
        v-for="slot in sortedSlots"
        :key="slot.slot_id"
        class="schedule-item"
      >
        <div class="date-box">
          <span class="date-day">{{ getDay(slot.exam_date) }}</span>
          <span class="date-month">{{ getMonth(slot.exam_date) }}</span>
        </div>

        <div class="schedule-details">
          <h6>{{ slot.exam_name || 'Examination' }}</h6>

          <p class="mb-1">
            <i class="bi bi-clock me-1"></i>
            {{ slot.start_time }} – {{ slot.end_time }}
          </p>

          <p class="mb-0">
            <i class="bi bi-people me-1"></i>
            Maximum capacity: {{ slot.maximum_capacity ?? '—' }}
          </p>
        </div>
      </div>
    </div>

    <div v-else class="empty-state">
      <i class="bi bi-calendar2-x"></i>
      <h6>No upcoming examinations</h6>
      <p>Your upcoming examination slots will appear here.</p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'UpcomingSchedule',

  props: {
    slots: {
      type: Array,
      default: () => []
    }
  },

  computed: {
    sortedSlots() {
      const now = new Date()

      return this.slots
        .filter(slot => {
          if (!slot.exam_date) return false

          const dateTime = new Date(
            `${slot.exam_date}T${slot.start_time || '00:00:00'}`
          )

          return !Number.isNaN(dateTime.getTime()) && dateTime >= now
        })
        .sort((a, b) => {
          const first = new Date(
            `${a.exam_date}T${a.start_time || '00:00:00'}`
          )
          const second = new Date(
            `${b.exam_date}T${b.start_time || '00:00:00'}`
          )

          return first - second
        })
    }
  },

  methods: {
    getDay(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)
      if (Number.isNaN(parsedDate.getTime())) return '—'

      return parsedDate.getDate()
    },

    getMonth(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)
      if (Number.isNaN(parsedDate.getTime())) return '—'

      return parsedDate.toLocaleDateString('en-IN', {
        month: 'short'
      })
    }
  }
}
</script>

<style scoped>
.schedule-card {
  height: 100%;
  padding: 24px;
  background: #fff;
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.schedule-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  border-radius: 12px;
  background: #fff0dc;
  color: var(--primary);
  font-size: 19px;
}

.schedule-list {
  display: flex;
  flex-direction: column;
}

.schedule-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 15px 0;
  border-bottom: 1px solid #f6eee8;
}

.schedule-item:last-child {
  border-bottom: none;
}

.date-box {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  width: 49px;
  height: 55px;
  flex-shrink: 0;
  border-radius: 12px;
  background: #fff3e6;
}

.date-day {
  color: var(--primary);
  font-size: 19px;
  font-weight: 700;
  line-height: 1.2;
}

.date-month {
  color: #9a6b4c;
  font-size: 10px;
  font-weight: 600;
  text-transform: uppercase;
}

.schedule-details {
  flex: 1;
  min-width: 0;
}

.schedule-details h6 {
  margin-bottom: 6px;
  color: var(--text-dark);
  font-size: 13px;
  font-weight: 600;
}

.schedule-details p {
  color: var(--text-muted);
  font-size: 11px;
}

.slot-status {
  padding: 6px 10px;
  border-radius: 50px;
  font-size: 10px;
  font-weight: 600;
  white-space: nowrap;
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

.status-scheduled {
  color: #b7791f;
  background: #fff5d8;
}

.empty-state {
  padding: 40px 15px;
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

@media (max-width: 576px) {
  .schedule-card {
    padding: 18px;
  }

  .schedule-item {
    flex-wrap: wrap;
  }

  .slot-status {
    margin-left: 63px;
  }
}
</style>
