<template>
  <div class="examination-table">
    <div class="table-header">
      <div>
        <h5>Examination List</h5>
        <p>View examinations and manage their status</p>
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

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Course</th>
            <th>Type</th>
            <th>Duration</th>
            <th>Maximum Marks</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody v-if="filteredExaminations.length">
          <tr
            v-for="exam in filteredExaminations"
            :key="exam.exam_id"
          >
            <td>{{ exam.exam_name }}</td>
            <td>{{ exam.course_name || '—' }}</td>
            <td>{{ exam.exam_type }}</td>
            <td>{{ exam.duration }} min</td>
            <td>{{ exam.maximum_marks }}</td>
            <td>
              <select
                class="form-select form-select-sm"
                :value="exam.status"
                @change="$emit('status-change', exam, $event.target.value)"
              >
                <option
                  v-for="status in statuses"
                  :key="status"
                  :value="status"
                >
                  {{ status }}
                </option>
              </select>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="filteredExaminations.length === 0" class="empty-state">
        <i class="bi bi-journal-text"></i>
        <h6>No examinations available</h6>
        <p>
          {{ searchQuery
            ? 'No examinations match your search.'
            : 'Examinations will appear here once they are created.' }}
        </p>
      </div>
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

  emits: ['status-change'],

  data() {
    return {
      searchQuery: '',
      statuses: [
        'Draft',
        'Slot Creation',
        'Booking Open',
        'Closed',
        'Completed'
      ]
    }
  },

  computed: {
    filteredExaminations() {
      const query = this.searchQuery.trim().toLowerCase()

      if (!query) return this.examinations

      return this.examinations.filter(exam =>
        (exam.exam_name || '').toLowerCase().includes(query) ||
        (exam.course_name || '').toLowerCase().includes(query) ||
        (exam.exam_type || '').toLowerCase().includes(query)
      )
    }
  }
}
</script>

<style scoped>
.examination-table {
  padding: 24px;
  background: white;
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.table-header h5 {
  font-size: 16px;
  font-weight: 700;
  margin-bottom: 5px;
}

.table-header p {
  color: var(--text-muted);
  font-size: 11px;
  margin: 0;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  background: #fff8f2;
  border-radius: 25px;
}

.search-box input {
  width: 170px;
  border: none;
  outline: none;
  background: transparent;
  font-size: 12px;
}

.table {
  font-size: 12px;
}

.table thead th {
  color: var(--text-muted);
  font-weight: 600;
  white-space: nowrap;
  border-bottom-color: var(--border-color);
}

.table tbody td {
  padding-top: 16px;
  padding-bottom: 16px;
}

.action-button {
  width: 32px;
  height: 32px;
  border: none;
  border-radius: 9px;
  margin-left: 6px;
}

.edit-button {
  background: #fff5df;
  color: #c58b00;
}

.delete-button {
  background: #fff0ed;
  color: #dc3545;
}

.empty-state {
  padding: 45px 15px;
  text-align: center;
}

.empty-state > i {
  font-size: 30px;
  color: var(--primary);
}

.empty-state h6 {
  margin-top: 12px;
  font-size: 13px;
  font-weight: 600;
}

.empty-state p {
  color: var(--text-muted);
  font-size: 11px;
}

@media (max-width: 768px) {
  .table-header {
    align-items: stretch;
    flex-direction: column;
  }

  .search-box input {
    width: 100%;
  }
}
</style>