
<template>
  <section class="dashboard-card upcoming-section">
    <div class="section-header">
      <div>
        <h5>Upcoming Examinations</h5>
        <p>Keep track of scheduled examinations</p>
      </div>

      <router-link to="/admin/examinations" class="view-link">
        View all <i class="bi bi-arrow-right"></i>
      </router-link>
    </div>

    <div v-if="examinations.length === 0" class="empty-state">
      <div class="empty-icon"><i class="bi bi-calendar2-event"></i></div>
      <h6>No upcoming examinations</h6>
      <p>Examinations will appear here once slots are scheduled.</p>
    </div>

    <div v-else class="list-group list-group-flush">
      <div v-for="exam in examinations" :key="exam.slot_id" class="py-3 border-bottom">
        <h6 class="mb-1">{{ exam.exam_name }}</h6>
        <small class="text-muted">
          {{ exam.exam_date }} · {{ exam.start_time }} – {{ exam.end_time }}
        </small>
        <div class="small text-muted">Examiner: {{ exam.examiner_name }}</div>
      </div>
    </div>
  </section>
</template>

<script>
export default {
  name: 'UpcomingExaminations',

  props: {
    examinations: {
      type: Array,
      default: () => []
    }
  }
}
</script>


<style scoped>
.upcoming-section {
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
  background: #fff0e5;
  color: var(--primary);
  border-radius: 15px;
  font-size: 22px;
  margin-bottom: 12px;
}

.empty-state h6 {
  font-size: 13px;
  font-weight: 600;
}

.empty-state p {
  color: var(--text-muted);
  font-size: 11px;
  margin: 0;
}
</style>