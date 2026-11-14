
<template>
  <div class="booking-controls">
    <div class="section-heading mb-4">
      <h5 class="fw-bold mb-1">Examination Booking Settings</h5>
      <p class="text-muted small mb-0">
        Control slot creation and student booking through examination status.
      </p>
    </div>

    <div class="row g-3">
      <div class="col-md-6">
        <div class="control-card">
          <div class="control-icon">
            <i class="bi bi-journal-text"></i>
          </div>

          <div class="control-content">
            <h6>Select Examination</h6>
            <select
              class="form-select mt-3"
              :value="selectedExamId"
              @change="$emit('select-exam', $event.target.value)"
            >
              <option value="">Select an examination</option>
              <option
                v-for="exam in examinations"
                :key="exam.exam_id"
                :value="String(exam.exam_id)"
              >
                {{ exam.exam_name }}
              </option>
            </select>
          </div>
        </div>
      </div>

      <div class="col-md-6">
        <div class="control-card">
          <div class="control-icon booking-icon">
            <i class="bi bi-calendar-check"></i>
          </div>

          <div class="control-content">
            <h6>Examination Status</h6>
            <select
              class="form-select mt-3"
              :value="selectedStatus"
              :disabled="!selectedExamId || updating"
              @change="$emit('update-status', $event.target.value)"
            >
              <option
                v-for="status in statuses"
                :key="status"
                :value="status"
              >
                {{ status }}
              </option>
            </select>
            <p v-if="updating" class="small text-muted mt-2 mb-0">
              Updating status...
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BookingControls',

  props: {
    examinations: {
      type: Array,
      default: () => []
    },
    selectedExamId: {
      type: String,
      default: ''
    },
    selectedStatus: {
      type: String,
      default: 'Draft'
    },
    updating: {
      type: Boolean,
      default: false
    }
  },

  emits: ['select-exam', 'update-status'],

  data() {
    return {
      statuses: [
        'Draft',
        'Slot Creation',
        'Booking Open',
        'Closed',
        'Completed'
      ]
    }
  }
}
</script>

<style scoped>
.booking-controls {
  background: #fff;
  padding: 24px;
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.control-card {
  display: flex;
  gap: 16px;
  height: 100%;
  padding: 20px;
  border: 1px solid var(--border-color);
  border-radius: 16px;
  background: #fffaf5;
}

.control-icon {
  flex-shrink: 0;
  width: 45px;
  height: 45px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 13px;
  background: #fff0dc;
  color: var(--primary);
  font-size: 20px;
}

.booking-icon {
  background: #fff5d8;
  color: #b7791f;
}

.control-content {
  flex: 1;
  min-width: 0;
}

.control-content h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 7px;
}

.control-content p {
  color: var(--text-muted);
  font-size: 12px;
  line-height: 1.6;
  margin-bottom: 0;
}

.status-label {
  font-size: 12px;
  font-weight: 600;
}

.status-open {
  color: var(--success);
}

.status-closed {
  color: var(--text-muted);
}

.toggle-button {
  width: 46px;
  height: 25px;
  padding: 3px;
  border: none;
  border-radius: 50px;
  background: #d1d5db;
  cursor: pointer;
  transition: background 0.2s ease;
}

.toggle-button.active {
  background: var(--success);
}

.toggle-circle {
  display: block;
  width: 19px;
  height: 19px;
  border-radius: 50%;
  background: #fff;
  transition: transform 0.2s ease;
}

.toggle-button.active .toggle-circle {
  transform: translateX(21px);
}

@media (max-width: 576px) {
  .booking-controls {
    padding: 18px;
  }

  .control-card {
    padding: 16px;
  }
}
</style>
