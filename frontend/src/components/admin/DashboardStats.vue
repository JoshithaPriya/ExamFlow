
<template>
  <div class="stats-grid">
    <div v-for="stat in statistics" :key="stat.title" class="stat-card">
      <div class="stat-icon" :class="stat.color">
        <i :class="['bi', stat.icon]"></i>
      </div>

      <div class="stat-details">
        <p>{{ stat.title }}</p>
        <h3>{{ dashboard[stat.key] ?? 0 }}</h3>
      </div>

      <span class="stat-description">Overview</span>
    </div>
  </div>
</template>

<script>
export default {
  name: 'DashboardStats',

  props: {
    dashboard: {
      type: Object,
      default: () => ({})
    }
  },

  data() {
    return {
      statistics: [
        { title: 'Total Courses', key: 'courses', icon: 'bi-book', color: 'orange' },
        { title: 'Total Examinations', key: 'examinations', icon: 'bi-journal-text', color: 'yellow' },
        { title: 'Total Examiners', key: 'examiners', icon: 'bi-people', color: 'green' },
        { title: 'Student Bookings', key: 'bookings', icon: 'bi-calendar-check', color: 'purple' }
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
  margin-bottom: 24px;
}

.stat-card {
  position: relative;
  padding: 22px;
  background: white;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
  transition: transform 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
}

.stat-icon {
  width: 44px;
  height: 44px;
  display: grid;
  place-items: center;
  border-radius: 14px;
  font-size: 20px;
  margin-bottom: 18px;
}

.orange { background: #fff0e5; color: #e8742a; }
.yellow { background: #fff8d9; color: #d6a500; }
.green { background: #e5f6ec; color: #198754; }
.purple { background: #f0eaff; color: #7952b3; }

.stat-details p {
  color: var(--text-muted);
  font-size: 12px;
  margin-bottom: 6px;
}

.stat-details h3 {
  font-size: 25px;
  font-weight: 700;
  margin: 0;
}

.stat-description {
  display: block;
  margin-top: 10px;
  color: var(--text-muted);
  font-size: 10px;
}

@media (max-width: 992px) {
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 480px) {
  .stats-grid { gap: 12px; }
  .stat-card { padding: 16px; }
}
</style>
