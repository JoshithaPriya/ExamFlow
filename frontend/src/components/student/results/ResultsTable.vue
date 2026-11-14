<template>
  <div class="dashboard-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">My Results</h5>
        <p class="text-muted small mb-0">View your published examination results.</p>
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
            <th>Result</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="result in filteredResults" :key="result.id">
            <td class="fw-semibold">{{ result.examinationName }}</td>
            <td>{{ result.courseName || '—' }}</td>
            <td>{{ formatDate(result.date) }}</td>
            <td>{{ result.marks ?? '—' }} / {{ result.totalMarks ?? '—' }}</td>
            <td>
              <span class="result-badge">
                {{ result.published ? 'Published' : 'Not Published' }}
              </span>
            </td>
            <td>
              <button
                class="view-button"
                :disabled="!result.published"
                @click="$emit('view', result)"
              >
                View
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="filteredResults.length === 0" class="empty-state">
      <i class="bi bi-award"></i>
      <h6 class="fw-semibold mt-3">No Results Available</h6>
      <p class="text-muted small mb-0">
        Your published examination results will appear here.
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultsTable',

  props: {
    results: {
      type: Array,
      default: () => []
    }
  },

  emits: ['view'],

  data() {
    return { search: '' }
  },

  computed: {
    filteredResults() {
      const query = this.search.toLowerCase().trim()

      return this.results.filter(result =>
        (result.examinationName || '').toLowerCase().includes(query) ||
        (result.courseName || '').toLowerCase().includes(query)
      )
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const value = new Date(date)

      return Number.isNaN(value.getTime())
        ? date
        : value.toLocaleDateString('en-IN')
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

.result-badge {
  padding: 6px 11px;
  border-radius: 20px;
  background: #e4f6eb;
  color: #198754;
  font-size: 11px;
}

.view-button {
  padding: 6px 14px;
  border: none;
  border-radius: 20px;
  background: #fff0e4;
  color: var(--primary);
  font-size: 12px;
}

.view-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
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