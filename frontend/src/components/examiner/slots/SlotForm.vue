

<template>
  <form @submit.prevent="submitForm">
    <div class="mb-3">
      <label class="form-label">Examination</label>

      <select
        v-model="slot.examId"
        class="form-select"
        required
      >
        <option value="" disabled>Select examination</option>

        <option
          v-for="examination in examinations"
          :key="examination.exam_id"
          :value="String(examination.exam_id)"
        >
          {{ examination.exam_name }}
        </option>
      </select>

      <small v-if="examinations.length === 0" class="text-muted">
        No assigned examinations are available.
      </small>
    </div>

    <div class="mb-3">
      <label class="form-label">Slot Date</label>
      <input
        v-model="slot.date"
        type="date"
        class="form-control"
        :min="minimumDate"
        required
      />
    </div>

    <div class="row g-3 mb-3">
      <div class="col-md-6">
        <label class="form-label">Start Time</label>
        <input
          v-model="slot.startTime"
          type="time"
          class="form-control"
          required
        />
      </div>

      <div class="col-md-6">
        <label class="form-label">End Time</label>
        <input
          v-model="slot.endTime"
          type="time"
          class="form-control"
          required
        />
      </div>
    </div>

    <div class="mb-3">
      <label class="form-label">Maximum Student Capacity</label>
      <input
        v-model.number="slot.capacity"
        type="number"
        class="form-control"
        min="1"
        placeholder="Enter student capacity"
        required
      />
    </div>

    <div class="mb-4">
      <label class="form-label">Meeting Link (Optional)</label>
      <input
        v-model.trim="slot.meetingLink"
        type="url"
        class="form-control"
        placeholder="https://example.com/meeting"
      />
    </div>

    <div v-if="errorMessage" class="alert alert-danger py-2 small">
      {{ errorMessage }}
    </div>

    <div class="d-flex justify-content-end gap-2">
      <button
        type="button"
        class="btn btn-light rounded-pill px-4"
        @click="$emit('cancel')"
      >
        Cancel
      </button>

      <button
        type="submit"
        class="primary-button"
        :disabled="examinations.length === 0 || saving"
      >
        {{
          saving
            ? 'Saving...'
            : isEditing
              ? 'Update Slot'
              : 'Create Slot'
        }}
      </button>
    </div>
  </form>
</template>

<script>
export default {
  name: 'SlotForm',

  props: {
    examinations: {
      type: Array,
      default: () => []
    },
    initialSlot: {
      type: Object,
      default: null
    },
    isEditing: {
      type: Boolean,
      default: false
    },
    saving: {
      type: Boolean,
      default: false
    }
  },

  emits: ['save', 'cancel'],

  data() {
    return {
      slot: this.createEmptySlot(),
      errorMessage: ''
    }
  },

  computed: {
    minimumDate() {
      return new Date().toLocaleDateString('en-CA')
    }
  },

  watch: {
    initialSlot: {
      immediate: true,
      handler(value) {
        this.slot = value
          ? {
              examId: String(value.exam_id ?? ''),
              date: value.exam_date || '',
              startTime: value.start_time || '',
              endTime: value.end_time || '',
              capacity: value.maximum_capacity ?? '',
              meetingLink: value.meeting_link || ''
            }
          : this.createEmptySlot()

        this.errorMessage = ''
      }
    }
  },

  methods: {
    createEmptySlot() {
      return {
        examId: '',
        date: '',
        startTime: '',
        endTime: '',
        capacity: '',
        meetingLink: ''
      }
    },

    submitForm() {
      this.errorMessage = ''

      if (
        !this.slot.examId ||
        !this.slot.date ||
        !this.slot.startTime ||
        !this.slot.endTime ||
        !this.slot.capacity
      ) {
        this.errorMessage = 'Please complete all required fields.'
        return
      }

      if (this.slot.date < this.minimumDate) {
        this.errorMessage = 'The slot date cannot be in the past.'
        return
      }

      if (this.slot.startTime >= this.slot.endTime) {
        this.errorMessage = 'End time must be later than start time.'
        return
      }

      if (
        !Number.isInteger(Number(this.slot.capacity)) ||
        Number(this.slot.capacity) < 1
      ) {
        this.errorMessage = 'Capacity must be a positive whole number.'
        return
      }

      this.$emit('save', {
        examId: Number(this.slot.examId),
        date: this.slot.date,
        startTime: this.slot.startTime,
        endTime: this.slot.endTime,
        capacity: Number(this.slot.capacity),
        meetingLink: this.slot.meetingLink
      })
    }
  }
}
</script>

<style scoped>
.form-label {
  color: var(--text-dark);
  font-size: 13px;
  font-weight: 600;
}

.form-control,
.form-select {
  padding: 11px 13px;
  border: 1px solid var(--border-color);
  border-radius: 11px;
  font-size: 13px;
}

.form-control:focus,
.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.primary-button {
  padding: 10px 22px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: #fff;
  font-size: 13px;
  transition: 0.2s ease;
}

.primary-button:hover:not(:disabled) {
  background: #cf6120;
}

.primary-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
