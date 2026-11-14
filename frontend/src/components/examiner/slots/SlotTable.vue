

<template>
  <div class="slot-table-card">
    <div class="table-heading">
      <div>
        <h5 class="mb-1">My Examination Slots</h5>
        <p class="text-muted small mb-0">
          View and manage the slots you have created.
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          class="form-control"
          placeholder="Search slots..."
          aria-label="Search examination slots"
        />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Date</th>
            <th>Time</th>
            <th>Maximum Capacity</th>
            <th class="text-end">Actions</th>
          </tr>
        </thead>

        <tbody v-if="filteredSlots.length">
          <tr v-for="slot in filteredSlots" :key="slot.slot_id">
            <td>
              <div class="fw-semibold">
                {{ slot.exam_name || 'Examination' }}
              </div>
            </td>

            <td>{{ formatDate(slot.exam_date) }}</td>

            <td>{{ slot.start_time }} – {{ slot.end_time }}</td>

            <td>
              <span class="capacity-value">
                {{ slot.maximum_capacity ?? '—' }}
              </span>
            </td>

            <td class="text-end">
              <button
                type="button"
                class="action-button edit-button"
                title="Edit slot"
                aria-label="Edit slot"
                @click="$emit('edit', slot)"
              >
                <i class="bi bi-pencil-square"></i>
              </button>

              <button
                type="button"
                class="action-button delete-button"
                title="Delete slot"
                aria-label="Delete slot"
                @click="$emit('delete', slot)"
              >
                <i class="bi bi-trash"></i>
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="filteredSlots.length === 0" class="empty-state">
      <div class="empty-icon">
        <i class="bi bi-calendar2-week"></i>
      </div>

      <h6>{{ searchQuery ? 'No matching slots found' : 'No slots created yet' }}</h6>

      <p>
        {{
          searchQuery
            ? 'Try searching with a different examination name or date.'
            : 'Your examination slots will appear here once you create them.'
        }}
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'SlotTable',

  props: {
    slots: {
      type: Array,
      default: () => []
    }
  },

  emits: ['edit', 'delete'],

  data() {
    return {
      searchQuery: ''
    }
  },

  computed: {
    filteredSlots() {
      const query = this.searchQuery.trim().toLowerCase()

      if (!query) return this.slots

      return this.slots.filter(slot => {
        const examination = (slot.exam_name || '').toLowerCase()
        const date = (slot.exam_date || '').toLowerCase()

        return examination.includes(query) || date.includes(query)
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
    }
  }
}
</script>

<style scoped>
.slot-table-card {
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
  margin-bottom: 24px;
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
  padding: 16px 12px;
  font-size: 13px;
  border-bottom: 1px solid #f5eee8;
}

.table tbody tr:last-child td {
  border-bottom: none;
}

.capacity-value {
  font-weight: 600;
}

.status-badge {
  display: inline-block;
  padding: 6px 12px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 500;
}

.status-available {
  background: #e8f6ed;
  color: #198754;
}

.status-full {
  background: #fff0df;
  color: #d97706;
}

.status-closed {
  background: #f1f1f1;
  color: #6b7280;
}

.status-completed {
  background: #e8efff;
  color: #3156a5;
}

.status-default {
  background: #f5f5f5;
  color: #555555;
}

.action-button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 10px;
  margin-left: 5px;
  transition: 0.2s ease;
}

.edit-button {
  color: var(--primary);
  background: #fff1e7;
}

.delete-button {
  color: #dc3545;
  background: #fff0f0;
}

.action-button:hover {
  transform: translateY(-2px);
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
  .slot-table-card {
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
