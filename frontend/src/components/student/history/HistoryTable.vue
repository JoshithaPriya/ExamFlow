
<template>
  <div class="dashboard-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">Examination History</h5>
        <p class="text-muted small mb-0">
          Your previously completed examinations.
        </p>
      </div>

      <input
        v-model="search"
        class="form-control search-input"
        placeholder="Search examinations..."
      />
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Course</th>
            <th>Date</th>
            <th>Marks</th>
            <th>Status</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="exam in filteredHistory" :key="exam.id">
            <td class="fw-semibold">{{ exam.examinationName }}</td>
            <td>{{ exam.courseName || '—' }}</td>
            <td>{{ formatDate(exam.date) }}</td>
            <td>{{ exam.marks ?? '—' }} / {{ exam.totalMarks ?? '—' }}</td>

            <td>
              <span class="status-badge" :class="statusClass(exam.status)">
                {{ exam.status || 'Unknown' }}
              </span>
            </td>

            <td>
              <button
                type="button"
                class="view-button"
                @click="$emit('view', exam)"
              >
                View
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="filteredHistory.length === 0" class="empty-state">
      <i class="bi bi-clock-history"></i>
      <h6 class="fw-semibold mt-3">No Examination History</h6>
      <p class="text-muted small mb-0">
        Completed examinations will appear here.
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'HistoryTable',

  props: {
    history: {
      type: Array,
      default: () => []
    }
  },

  emits: ['view'],

  data() {
    return {
      search: ''
    }
  },

  computed: {
    filteredHistory() {
      const query = this.search.toLowerCase().trim()

      return this.history.filter(exam =>
        (exam.examinationName || '').toLowerCase().includes(query) ||
        (exam.courseName || '').toLowerCase().includes(query)
      )
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const value = new Date(`${date}T00:00:00`)

      return Number.isNaN(value.getTime())
        ? date
        : value.toLocaleDateString('en-IN')
    },

    statusClass(status) {
      return {
        completed: 'status-completed',
        evaluated: 'status-evaluated',
        pending: 'status-pending'
      }[(status || '').toLowerCase()] || 'status-unknown'
    }
  }
}
</script>

<style scoped>
.dashboard-card {
  padding: 24px;
  background: white;
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
}

.search-input {
  max-width: 250px;
  border-radius: 10px;
  font-size: 13px;
}

thead th {
  background: #fff8f1;
  color: #777;
  font-size: 12px;
  white-space: nowrap;
}

tbody td {
  font-size: 13px;
}

.status-badge {
  padding: 6px 11px;
  border-radius: 20px;
  font-size: 11px;
  background: #eee;
}

.status-completed,
.status-evaluated {
  background: #e4f6eb;
  color: #198754;
}

.status-pending {
  background: #fff3d6;
  color: #a87500;
}

.status-unknown {
  color: #666;
}

.view-button {
  padding: 6px 14px;
  border: none;
  border-radius: 20px;
  background: #fff0e4;
  color: var(--primary);
  font-size: 12px;
}

.empty-state {
  padding: 40px 15px;
  text-align: center;
}

.empty-state i {
  font-size: 38px;
  color: var(--primary);
}
</style>