
<template>
  <div class="table-card">
    <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
      <div>
        <h5 class="fw-bold mb-1">Examination Slots</h5>
        <p class="text-muted small mb-0">
          View slots created by examiners.
        </p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input v-model="searchQuery" type="text" placeholder="Search slots..." />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Examination</th>
            <th>Examiner</th>
            <th>Date</th>
            <th>Time</th>
            <th>Capacity</th>
            <th class="text-end">Action</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="slot in filteredSlots" :key="slot.slot_id">
            <td class="fw-semibold">{{ slot.exam_name }}</td>
            <td>{{ slot.examiner_name }}</td>
            <td>{{ formatDate(slot.exam_date) }}</td>
            <td>{{ slot.start_time }} – {{ slot.end_time }}</td>
            <td>{{ slot.maximum_capacity }}</td>
            <td class="text-end">
              <button
                type="button"
                class="action-button"
                title="View slot details"
                @click="$emit('view', slot)"
              >
                <i class="bi bi-eye"></i>
              </button>
            </td>
          </tr>

          <tr v-if="filteredSlots.length === 0">
            <td colspan="6">
              <div class="empty-state">
                <i class="bi bi-calendar2-x"></i>
                <h6>No examination slots found</h6>
                <p>Examiner-created slots will appear here.</p>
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
  name: 'SlotTable',

  props: {
    slots: {
      type: Array,
      default: () => []
    }
  },

  emits: ['view'],

  data() {
    return {
      searchQuery: ''
    }
  },

  computed: {
    filteredSlots() {
      const query = this.searchQuery.toLowerCase().trim()

      if (!query) return this.slots

      return this.slots.filter(slot =>
        (slot.exam_name || '').toLowerCase().includes(query) ||
        (slot.examiner_name || '').toLowerCase().includes(query)
      )
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      return Number.isNaN(parsedDate.getTime())
        ? date
        : parsedDate.toLocaleDateString('en-IN', {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
          })
    }
  }
}
</script>

<style scoped>
.table-card {
  background: #fff;
  border-radius: 20px;
  padding: 24px;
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

.status-available {
  color: #198754;
  background: #e8f6ee;
}

.status-full {
  color: #b7791f;
  background: #fff5d8;
}

.status-closed {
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
