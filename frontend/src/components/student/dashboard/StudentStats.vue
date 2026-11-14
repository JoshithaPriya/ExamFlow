
<template>
  <div class="stats-grid">
    <div
      v-for="stat in stats"
      :key="stat.label"
      class="stat-card"
    >
      <div class="stat-top">
        <div :class="['stat-icon', stat.iconClass]">
          <i :class="stat.icon"></i>
        </div>

        <span class="stat-label">{{ stat.label }}</span>
      </div>

      <div class="stat-bottom">
        <h3>{{ stat.value }}</h3>
        <span class="stat-description">{{ stat.description }}</span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentStats',

  props: {
    upcomingExaminations: {
      type: Number,
      default: null
    },

    activeBookings: {
      type: Number,
      default: null
    },

    completedExaminations: {
      type: Number,
      default: null
    },

    publishedResults: {
      type: Number,
      default: null
    }
  },

  computed: {
    stats() {
      return [
        {
          label: 'Upcoming Exams',
          value: this.formatValue(this.upcomingExaminations),
          description: 'Examinations scheduled ahead',
          icon: 'bi bi-calendar-event',
          iconClass: 'icon-orange'
        },
        {
          label: 'Active Bookings',
          value: this.formatValue(this.activeBookings),
          description: 'Your active examination slots',
          icon: 'bi bi-ticket-perforated',
          iconClass: 'icon-yellow'
        },
        {
          label: 'Completed Exams',
          value: this.formatValue(this.completedExaminations),
          description: 'Examinations completed',
          icon: 'bi bi-check-circle',
          iconClass: 'icon-green'
        },
        {
          label: 'Published Results',
          value: this.formatValue(this.publishedResults),
          description: 'Results available to view',
          icon: 'bi bi-award',
          iconClass: 'icon-purple'
        }
      ]
    }
  },

  methods: {
    formatValue(value) {
      return Number.isFinite(value) && value >= 0 ? value : '—'
    }
  }
}
</script>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.stat-card {
  padding: 21px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--card-shadow);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(80, 50, 30, 0.11);
}

.stat-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.stat-icon {
  width: 43px;
  height: 43px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  font-size: 19px;
}

.icon-orange {
  background: #fff0e4;
  color: #e8742a;
}

.icon-yellow {
  background: #fff8dc;
  color: #c18a19;
}

.icon-green {
  background: #e8f6ed;
  color: #198754;
}

.icon-purple {
  background: #f0eaff;
  color: #7856b8;
}

.stat-label {
  color: var(--text-muted);
  font-size: 11px;
  font-weight: 500;
}

.stat-bottom h3 {
  font-size: 27px;
  font-weight: 700;
  margin-bottom: 5px;
  color: var(--text-dark);
}

.stat-description {
  color: var(--text-muted);
  font-size: 10px;
  line-height: 1.5;
}

@media (max-width: 992px) {
  .stats-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 576px) {
  .stats-grid {
    grid-template-columns: 1fr;
    gap: 12px;
  }

  .stat-card {
    padding: 17px;
  }
}
</style>
