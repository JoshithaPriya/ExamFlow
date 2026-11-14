
<template>
  <section class="dashboard-card bookings-section">
    <div class="section-header">
      <div>
        <h5>Recent Bookings</h5>
        <p>Monitor student examination bookings</p>
      </div>

      <router-link to="/admin/bookings" class="view-link">
        View all <i class="bi bi-arrow-right"></i>
      </router-link>
    </div>

    <div v-if="bookings.length === 0" class="empty-state">
      <div class="empty-icon"><i class="bi bi-calendar-check"></i></div>
      <h6>No bookings available</h6>
      <p>Student bookings will appear here when students reserve examination slots.</p>
    </div>

    <div v-else class="list-group list-group-flush">
      <div v-for="booking in bookings" :key="booking.booking_id" class="py-3 border-bottom">
        <h6 class="mb-1">{{ booking.student_name }}</h6>
        <small class="text-muted">{{ booking.exam_name }} · {{ booking.exam_date }}</small>
        <div class="small text-muted">Examiner: {{ booking.examiner_name }}</div>
        <span class="badge bg-light text-dark mt-1">{{ booking.status }}</span>
      </div>
    </div>
  </section>
</template>

<script>
export default {
  name: 'RecentBookings',

  props: {
    bookings: {
      type: Array,
      default: () => []
    }
  }
}
</script>

<style scoped>
.bookings-section {
  min-height: 280px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 25px;
}

.section-header h5 {
  font-size: 15px;
  font-weight: 700;
  margin-bottom: 5px;
}

.section-header p {
  color: var(--text-muted);
  font-size: 11px;
  margin: 0;
}

.view-link {
  color: var(--primary);
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.empty-state {
  min-height: 170px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}

.empty-icon {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  background: #fff8d9;
  color: #d6a500;
  border-radius: 15px;
  font-size: 22px;
  margin-bottom: 12px;
}

.empty-state h6 {
  font-size: 13px;
  font-weight: 600;
}

.empty-state p {
  max-width: 300px;
  color: var(--text-muted);
  font-size: 11px;
  margin: 0;
}
</style>