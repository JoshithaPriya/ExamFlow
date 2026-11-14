
<template>
  <div class="examiner-table">
    <div class="table-header">
      <div>
        <h5>Examiner List</h5>
        <p>View registered examiners and their details</p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search examiners..."
        />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examiner Name</th>
            <th>Email Address</th>
            <th>Department</th>
            <th>Contact Number</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody v-if="filteredExaminers.length">
          <tr
            v-for="examiner in filteredExaminers"
            :key="examiner.user_id"
          >
            <td>{{ examiner.full_name }}</td>
            <td>{{ examiner.email }}</td>
            <td>{{ examiner.department || '—' }}</td>
            <td>{{ examiner.contact_number || '—' }}</td>
            <td>{{ examiner.status || '—' }}</td>
          </tr>
        </tbody>
      </table>

      <div v-if="filteredExaminers.length === 0" class="empty-state">
        <i class="bi bi-person-badge"></i>
        <h6>No examiners available</h6>
        <p>
          {{ searchQuery
            ? 'No examiners match your search.'
            : 'Examiners will appear here once they are added.' }}
        </p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ExaminerTable',

  props: {
    examiners: {
      type: Array,
      default: () => []
    }
  },

  data() {
    return {
      searchQuery: ''
    }
  },

  computed: {
    filteredExaminers() {
      const query = this.searchQuery.trim().toLowerCase()

      if (!query) return this.examiners

      return this.examiners.filter(examiner =>
        (examiner.full_name || '').toLowerCase().includes(query) ||
        (examiner.email || '').toLowerCase().includes(query) ||
        (examiner.department || '').toLowerCase().includes(query)
      )
    }
  }
}
</script>


<style scoped>
.examiner-table {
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