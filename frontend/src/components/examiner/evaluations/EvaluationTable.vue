

<template>
  <div class="evaluation-card">
    <div class="table-heading">
      <div>
        <h5 class="mb-1">Student Evaluations</h5>
        <p class="text-muted small mb-0">
          Review examination submissions and manage evaluations.
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          class="form-control"
          placeholder="Search students..."
          aria-label="Search evaluations"
        />
      </div>
    </div>

    <div class="filter-row">
      <button
        v-for="filter in filters"
        :key="filter.value"
        type="button"
        :class="[
          'filter-button',
          { active: selectedFilter === filter.value }
        ]"
        @click="selectedFilter = filter.value"
      >
        {{ filter.label }}
      </button>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Student</th>
            <th>Examination</th>
            <th>Date</th>
            <th>Evaluation Status</th>
            <th class="text-end">Action</th>
          </tr>
        </thead>

        <tbody v-if="filteredEvaluations.length">
          <tr
            v-for="evaluation in filteredEvaluations"
            :key="`${evaluation.status}-${evaluation.id}`"
          >
            <td>
              <div class="student-cell">
                <div class="student-avatar">
                  {{ getInitials(evaluation.studentName) }}
                </div>

                <div>
                  <div class="fw-semibold">
                    {{ evaluation.studentName || 'Unnamed student' }}
                  </div>
                  <small class="text-muted">
                    {{ evaluation.studentEmail || '—' }}
                  </small>
                </div>
              </div>
            </td>

            <td>{{ evaluation.examinationName || '—' }}</td>

            <td>{{ formatDate(evaluation.submissionDate) }}</td>

            <td>
              <span
                :class="[
                  'status-badge',
                  statusClass(evaluation.status)
                ]"
              >
                {{ evaluation.status }}
              </span>
            </td>

            <td class="text-end">
              <button
                type="button"
                class="evaluate-button"
                @click="$emit('evaluate', evaluation)"
              >
                <i class="bi bi-clipboard-check me-1"></i>
                {{ evaluation.status === 'Completed' ? 'View' : 'Evaluate' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="filteredEvaluations.length === 0" class="empty-state">
      <div class="empty-icon">
        <i class="bi bi-clipboard2-check"></i>
      </div>

      <h6>
        {{
          searchQuery || selectedFilter !== 'all'
            ? 'No matching evaluations found'
            : 'No submissions to evaluate'
        }}
      </h6>

      <p>
        {{
          searchQuery || selectedFilter !== 'all'
            ? 'Try changing your search or status filter.'
            : 'Student examination submissions will appear here when available.'
        }}
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'EvaluationTable',

  props: {
    evaluations: {
      type: Array,
      default: () => []
    }
  },

  emits: ['evaluate'],

  data() {
    return {
      searchQuery: '',
      selectedFilter: 'all',
      filters: [
        { label: 'All', value: 'all' },
        { label: 'Pending', value: 'Pending' },
        { label: 'Completed', value: 'Completed' }
      ]
    }
  },

  computed: {
    filteredEvaluations() {
      let result = [...this.evaluations]

      if (this.selectedFilter !== 'all') {
        result = result.filter(
          evaluation => evaluation.status === this.selectedFilter
        )
      }

      const query = this.searchQuery.trim().toLowerCase()

      if (query) {
        result = result.filter(evaluation => {
          const fields = [
            evaluation.studentName,
            evaluation.studentEmail,
            evaluation.examinationName,
            evaluation.submissionDate,
            evaluation.status
          ]

          return fields.some(field =>
            String(field || '').toLowerCase().includes(query)
          )
        })
      }

      return result
    }
  },

  methods: {
    getInitials(name) {
      if (!name) return '?'

      return name
        .trim()
        .split(/\s+/)
        .slice(0, 2)
        .map(part => part.charAt(0).toUpperCase())
        .join('')
    },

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

    statusClass(status) {
      if (status === 'Pending') return 'status-pending'
      if (status === 'Completed') return 'status-completed'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.evaluation-card {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  padding: 24px;
  box-shadow: var(--card-shadow);
}

.table-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 22px;
}

.table-heading h5 {
  font-size: 17px;
  font-weight: 600;
}

.search-box {
  position: relative;
  width: 240px;
}

.search-box i {
  position: absolute;
  left: 13px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
}

.search-box .form-control {
  border: 1px solid var(--border-color);
  border-radius: 50px;
  padding: 10px 15px 10px 36px;
  font-size: 13px;
}

.search-box .form-control:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.filter-row {
  display: flex;
  flex-wrap: wrap;
  gap: 9px;
  margin-bottom: 20px;
}

.filter-button {
  border: 1px solid var(--border-color);
  background: #ffffff;
  color: #777777;
  border-radius: 50px;
  padding: 7px 15px;
  font-size: 12px;
  transition: 0.2s ease;
}

.filter-button:hover {
  border-color: var(--primary);
  color: var(--primary);
}

.filter-button.active {
  background: var(--primary);
  color: #ffffff;
  border-color: var(--primary);
}

.table {
  margin-bottom: 0;
  white-space: nowrap;
}

.table thead th {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 500;
  padding: 14px 12px;
  border-bottom: 1px solid var(--border-color);
}

.table tbody td {
  padding: 15px 12px;
  font-size: 13px;
  border-bottom: 1px solid #f5eee8;
}

.table tbody tr:last-child td {
  border-bottom: none;
}

.student-cell {
  display: flex;
  align-items: center;
  gap: 11px;
}

.student-avatar {
  width: 38px;
  height: 38px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #fff0e4;
  color: var(--primary);
  font-size: 12px;
  font-weight: 600;
}

.status-badge {
  display: inline-block;
  padding: 6px 12px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 500;
}

.status-pending {
  background: #fff4df;
  color: #b7791f;
}

.status-progress {
  background: #e8efff;
  color: #3156a5;
}

.status-completed {
  background: #e8f6ed;
  color: #198754;
}

.status-default {
  background: #f1f1f1;
  color: #666666;
}

.evaluate-button {
  border: none;
  background: #fff1e7;
  color: var(--primary);
  border-radius: 50px;
  padding: 8px 14px;
  font-size: 12px;
  transition: 0.2s ease;
}

.evaluate-button:hover {
  background: #ffe3d0;
}

.empty-state {
  text-align: center;
  padding: 42px 20px;
}

.empty-icon {
  width: 58px;
  height: 58px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 15px;
  border-radius: 18px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 25px;
}

.empty-state h6 {
  font-weight: 600;
  margin-bottom: 8px;
}

.empty-state p {
  color: var(--text-muted);
  font-size: 13px;
  margin-bottom: 0;
}

@media (max-width: 576px) {
  .evaluation-card {
    padding: 16px;
  }

  .table-heading {
    align-items: stretch;
    flex-direction: column;
  }

  .search-box {
    width: 100%;
  }
}
</style>
