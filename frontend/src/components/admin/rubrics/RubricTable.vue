
<template>
  <div class="rubric-table-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">Evaluation Criteria</h5>
        <p class="text-muted small mb-0">
          Criteria configured for the selected examination
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search criteria..."
        />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Criterion</th>
            <th>Description</th>
            <th>Maximum Marks</th>
            <th>Weightage</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="rubric in filteredRubrics"
            :key="rubric.rubric_id"
          >
            <td class="fw-semibold">
              {{ rubric.criterion_name }}
            </td>
            <td>{{ rubric.description || '—' }}</td>
            <td>{{ rubric.maximum_marks }}</td>
            <td>{{ rubric.weightage }}</td>
          </tr>

          <tr v-if="filteredRubrics.length === 0">
            <td colspan="4">
              <div class="empty-state">
                <i class="bi bi-clipboard2-check"></i>
                <h6>No criteria found</h6>
                <p>
                  {{ searchQuery
                    ? 'Try another search term.'
                    : 'Add an evaluation criterion to get started.' }}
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
  name: 'RubricTable',

  props: {
    rubrics: {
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
    filteredRubrics() {
      const query = this.searchQuery.toLowerCase().trim()

      if (!query) return this.rubrics

      return this.rubrics.filter(rubric =>
        (rubric.criterion_name || '')
          .toLowerCase()
          .includes(query)
      )
    }
  }
}
</script>

<style scoped>
.rubric-table-card {
  background: #fff;
  border-radius: 20px;
  padding: 24px;
  box-shadow: var(--card-shadow);
}

.search-box {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #fff8f1;
  border: 1px solid var(--border-color);
  border-radius: 50px;
  padding: 9px 15px;
  min-width: 230px;
}

.search-box i {
  color: var(--text-muted);
}

.search-box input {
  border: none;
  outline: none;
  background: transparent;
  width: 100%;
  font-size: 13px;
}

.table thead th {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  border-bottom: 1px solid var(--border-color);
}

.table tbody td {
  font-size: 13px;
  padding: 15px 10px;
  border-bottom: 1px solid #f6eee8;
}

.action-button {
  border: none;
  border-radius: 9px;
  width: 34px;
  height: 34px;
  margin-left: 5px;
}

.edit-button {
  color: #b7791f;
  background: #fff6dc;
}

.delete-button {
  color: #dc3545;
  background: #fff0f0;
}

.empty-state {
  text-align: center;
  padding: 45px 15px;
  color: var(--text-muted);
}

.empty-state i {
  font-size: 35px;
  display: block;
  margin-bottom: 12px;
  color: var(--primary);
}

.empty-state h6 {
  color: var(--text-dark);
  font-weight: 600;
}

.empty-state p {
  font-size: 12px;
  margin-bottom: 0;
}
</style>
