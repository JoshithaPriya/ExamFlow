
<template>
  <div class="examinations-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">My Assigned Examinations</h5>
        <p class="text-muted small mb-0">
          View examinations assigned to you.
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
            <th>Exam Date</th>
            <th>Duration</th>
            <th>Total Marks</th>
            <th>Status</th>
            <th class="text-end">Action</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="examination in filteredExaminations"
            :key="examination.id"
          >
            <td class="fw-semibold">{{ examination.name }}</td>
            <td>{{ examination.courseName || '—' }}</td>
            <td>{{ formatDate(examination.examDate) }}</td>
            <td>
              {{ examination.duration != null
                ? `${examination.duration} min`
                : '—' }}
            </td>
            <td>{{ examination.totalMarks ?? '—' }}</td>

            <td>
              <span
                class="status-badge"
                :class="getStatusClass(examination.status)"
              >
                {{ formatStatus(examination.status) }}
              </span>
            </td>

            <td class="text-end">
              <button
                type="button"
                class="view-button"
                title="View examination details"
                @click="$emit('view', examination)"
              >
                <i class="bi bi-eye"></i>
                <span>View</span>
              </button>
            </td>
          </tr>

          <tr v-if="filteredExaminations.length === 0">
            <td colspan="7">
              <div class="empty-state">
                <i class="bi bi-journal-x"></i>
                <h6>No examinations found</h6>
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
  name: 'ExaminationTable',

  props: {
    examinations: {
      type: Array,
      default: () => []
    }
  },

  emits: ['view'],

  data() {
    return {
      searchQuery: '',
      selectedFilter: 'all',
      filters: [
        { label: 'All', value: 'all' },
        { label: 'Upcoming', value: 'upcoming' },
        { label: 'Ongoing', value: 'ongoing' },
        { label: 'Completed', value: 'completed' }
      ]
    }
  },

  computed: {
    filteredExaminations() {
      const query = this.searchQuery.toLowerCase().trim()

      return this.examinations.filter(examination => {
        const matchesSearch =
          (examination.name || '').toLowerCase().includes(query) ||
          (examination.courseName || '').toLowerCase().includes(query)

        const status = (examination.status || '').toLowerCase()

        const matchesFilter =
          this.selectedFilter === 'all' ||
          status === this.selectedFilter

        return matchesSearch && matchesFilter
      })
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) return date

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    },

    formatStatus(status) {
      if (!status) return 'Unknown'

      return status.charAt(0).toUpperCase() + status.slice(1)
    },

    getStatusClass(status) {
      const normalizedStatus = (status || '').toLowerCase()

      if (normalizedStatus === 'upcoming') return 'status-upcoming'
      if (normalizedStatus === 'ongoing') return 'status-ongoing'
      if (normalizedStatus === 'completed') return 'status-completed'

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

.status-ongoing {
  color: #2563eb;
  background: #eff6ff;
}

.status-completed {
  color: #198754;
  background: #e8f6ee;
}

.status-default {
  color: #6b7280;
  background: #f1f2f4;
}

.view-button {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 12px;
  border: none;
  border-radius: 9px;
  background: #fff0dc;
  color: var(--primary);
  font-size: 12px;
  font-weight: 500;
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
