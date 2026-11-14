
<template>
  <div class="card shadow-sm border-0 rounded-4 p-4">
    <h5 class="mb-3">Examination Result Details</h5>

    <div v-if="!examination" class="text-muted py-3">
      Select an examination to view its details.
    </div>

    <div v-else>
      <div class="table-responsive">
        <table class="table align-middle">
          <tbody>
            <tr>
              <th>Examination</th>
              <td>{{ examination.exam_name }}</td>
            </tr>
            <tr>
              <th>Course</th>
              <td>{{ examination.course_name }}</td>
            </tr>
            <tr>
              <th>Exam Type</th>
              <td>{{ examination.exam_type }}</td>
            </tr>
            <tr>
              <th>Maximum Marks</th>
              <td>{{ examination.maximum_marks }}</td>
            </tr>
            <tr>
              <th>Publication Status</th>
              <td>
                <span
                  :class="examination.results_published
                    ? 'badge bg-success'
                    : 'badge bg-secondary'"
                >
                  {{ examination.results_published ? 'Published' : 'Not Published' }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="alert alert-info mb-0">
        Individual student marks are not available through the current Admin
        backend API. This section displays examination and publication details.
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultsTable',

  props: {
    examination: {
      type: Object,
      default: null
    }
  }
}
</script>

<style scoped>
.results-table-card {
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
  transition: 0.2s ease;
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
  padding: 14px 10px;
  font-size: 13px;
  border-bottom: 1px solid #f6eee8;
}

.status-badge {
  display: inline-block;
  padding: 6px 11px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.evaluated,
.published {
  color: #198754;
  background: #e8f6ee;
}

.pending,
.unpublished {
  color: #b7791f;
  background: #fff5d8;
}

.status-default {
  color: #6b7280;
  background: #f1f2f4;
}

.action-button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 9px;
  color: var(--primary);
  background: #fff0dc;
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
