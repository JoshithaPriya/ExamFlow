
<template>
  <div class="stats-grid">
    <div
      v-for="stat in stats"
      :key="stat.label"
      class="stat-card"
    >
      <div class="stat-top">
        <div class="stat-icon" :class="stat.iconClass">
          <i :class="stat.icon"></i>
        </div>

        <span class="stat-label">{{ stat.label }}</span>
      </div>

      <div class="stat-value">{{ stat.value }}</div>
      <p class="stat-description">{{ stat.description }}</p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ExaminerStats',

  props: {
    assignedExaminations: {
      type: Number,
      default: null
    },
    totalSlots: {
      type: Number,
      default: null
    },
    bookedStudents: {
      type: Number,
      default: null
    },
    pendingEvaluations: {
      type: Number,
      default: null
    }
  },

  computed: {
    stats() {
      return [
        {
          label: 'Assigned Examinations',
          value: this.assignedExaminations ?? '—',
          description: 'Examinations assigned to you',
          icon: 'bi bi-journal-text',
          iconClass: 'icon-orange'
        },
        {
          label: 'Total Slots',
          value: this.totalSlots ?? '—',
          description: 'Slots created by you',
          icon: 'bi bi-calendar-event',
          iconClass: 'icon-yellow'
        },
        {
          label: 'Booked Students',
          value: this.bookedStudents ?? '—',
          description: 'Students booked into your slots',
          icon: 'bi bi-people',
          iconClass: 'icon-blue'
        },
        {
          label: 'Pending Evaluations',
          value: this.pendingEvaluations ?? '—',
          description: 'Evaluations awaiting completion',
          icon: 'bi bi-hourglass-split',
          iconClass: 'icon-green'
        }
      ]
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
  background: #fff;
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--card-shadow);
  transition: transform 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-3px);
}

.stat-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 19px;
}

.stat-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  flex-shrink: 0;
  border-radius: 12px;
  font-size: 19px;
}

.icon-orange {
  color: #e8742a;
  background: #fff0dc;
}

.icon-yellow {
  color: #b7791f;
  background: #fff5d8;
}

.icon-blue {
  color: #2563eb;
  background: #eff6ff;
}

.icon-green {
  color: #198754;
  background: #e8f6ee;
}

.stat-label {
  color: var(--text-muted);
  font-size: 11px;
  font-weight: 500;
  line-height: 1.5;
}

.stat-value {
  margin-bottom: 5px;
  color: var(--text-dark);
  font-size: 27px;
  font-weight: 700;
}

.stat-description {
  margin-bottom: 0;
  color: var(--text-muted);
  font-size: 11px;
  line-height: 1.5;
}

@media (max-width: 992px) {
  .stats-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 480px) {
  .stats-grid {
    grid-template-columns: 1fr;
    gap: 12px;
  }

  .stat-card {
    padding: 17px;
  }
}
</style>
