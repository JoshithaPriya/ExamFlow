
<template>
  <div class="examinations-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">Assigned Examinations</h5>
        <p class="text-muted small mb-0">
          View the examinations assigned to you.
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search examinations..."
        />
      </div>
    </div>

    <div class="filter-row mb-3">
      <button
        v-for="filter in filters"
        :key="filter.value"
        type="button"
        class="filter-button"
        :class="{ active: selectedFilter === filter.value }"
        @click="selectedFilter = filter.value"
      >
        {{ filter.label }}
      </button>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Course</th>
            <th>Type</th>
            <th>Duration</th>
            <th>Total Marks</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="examination in filteredExaminations"
            :key="examination.exam_id"
          >
            <td class="fw-semibold">{{ examination.exam_name }}</td>
            <td>{{ examination.course_name || '—' }}</td>
            <td>{{ examination.exam_type || '—' }}</td>
            <td>
              {{ examination.duration != null
                ? `${examination.duration} min`
                : '—' }}
            </td>
            <td>{{ examination.maximum_marks ?? '—' }}</td>
            <td>
              <span
                class="status-badge"
                :class="getStatusClass(examination.status)"
              >
                {{ examination.status || 'Unknown' }}
              </span>
            </td>
          </tr>

          <tr v-if="filteredExaminations.length === 0">
            <td colspan="6">
              <div class="empty-state">
                <i class="bi bi-journal-x"></i>
                <h6>No assigned examinations found</h6>
                <p>
                  {{ searchQuery || selectedFilter !== 'all'
                    ? 'Try changing your search or filter.'
                    : 'Examinations assigned to you will appear here.' }}
                </p>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AssignedExaminations',

  props: {
    examinations: {
      type: Array,
      default: () => []
    }
  },

  data() {
    return {
      searchQuery: '',
      selectedFilter: 'all',
      filters: [
        { label: 'All', value: 'all' },
        { label: 'Booking Open', value: 'Booking Open' },
        { label: 'Completed', value: 'Completed' }
      ]
    }
  },

  computed: {
    filteredExaminations() {
      const query = this.searchQuery.toLowerCase().trim()

      return this.examinations.filter(examination => {
        const matchesSearch =
          (examination.exam_name || '').toLowerCase().includes(query) ||
          (examination.course_name || '').toLowerCase().includes(query) ||
          (examination.exam_type || '').toLowerCase().includes(query)

        const matchesFilter =
          this.selectedFilter === 'all' ||
          examination.status === this.selectedFilter

        return matchesSearch && matchesFilter
      })
    }
  },

  methods: {
    getStatusClass(status) {
      const normalizedStatus = (status || '').toLowerCase()

      if (normalizedStatus === 'completed') return 'status-completed'
      if (normalizedStatus === 'booking open') return 'status-upcoming'
      if (normalizedStatus === 'closed') return 'status-ongoing'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.examinations-card {
  padding: 24px;
  background: #fff;
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.search-box {
  display: flex;
  align-items: center;
  gap: 9px;
  min-width: 230px;
  padding: 9px 15px;
  border: 1px solid var(--border-color);
  border-radius: 50px;
  background: #fff8f1;
}

.search-box i {
  color: var(--text-muted);
}

.search-box input {
  width: 100%;
  border: none;
  outline: none;
  background: transparent;
  font-size: 13px;
}

.filter-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.filter-button {
  padding: 7px 15px;
  border: 1px solid var(--border-color);
  border-radius: 50px;
  background: #fff;
  color: var(--text-muted);
  font-size: 12px;
}

.filter-button.active {
  border-color: var(--primary);
  background: #fff0dc;
  color: var(--primary);
  font-weight: 600;
}

.table thead th {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  border-bottom: 1px solid var(--border-color);
}

.table tbody td {
  padding: 15px 10px;
  font-size: 13px;
  white-space: nowrap;
  border-bottom: 1px solid #f6eee8;
}

.status-badge {
  display: inline-block;
  padding: 6px 11px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 600;
}

.status-upcoming {
  color: #b7791f;
  background: #fff5d8;
}

.status-completed {
  color: #198754;
  background: #e8f6ee;
}

.status-ongoing {
  color: #2563eb;
  background: #eff6ff;
}

.status-default {
  color: #6b7280;
  background: #f1f2f4;
}

.empty-state {
  padding: 45px 15px;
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
</style>
