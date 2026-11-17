
<template>
  <div class="history-details">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h5 class="fw-bold mb-0">Examination Details</h5>

      <button
        type="button"
        class="close-button"
        @click="$emit('close')"
      >
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <h6 class="fw-semibold">
      {{ examination.examinationName || '—' }}
    </h6>

    <p class="text-muted small">
      {{ examination.courseName || 'Course details unavailable' }}
    </p>

    <hr />

    <div class="details-grid">
      <div>
        <span>Examination Date</span>
        <strong>{{ formatDate(examination.date) }}</strong>
      </div>

      <div>
        <span>Duration</span>
        <strong>
          {{ examination.duration ? `${examination.duration} minutes` : '—' }}
        </strong>
      </div>

      <div>
        <span>Marks Obtained</span>
        <strong>{{ examination.marks ?? '—' }}</strong>
      </div>

      <div>
        <span>Total Marks</span>
        <strong>{{ examination.totalMarks ?? '—' }}</strong>
      </div>

      <div>
        <span>Evaluation Status</span>
        <strong>{{ examination.status || '—' }}</strong>
      </div>

      <div>
        <span>Examiner</span>
        <strong>{{ examination.examinerName || '—' }}</strong>
      </div>

      <div>
        <span>Evaluation Date</span>
        <strong>{{ formatDate(examination.evaluationDate) }}</strong>
      </div>
    </div>

    <div v-if="examination.remarks" class="mt-4">
      <span class="text-muted small">Examiner Remarks</span>
      <p class="mt-2 mb-0">{{ examination.remarks }}</p>
    </div>

    <div class="text-end mt-4">
      <button
        type="button"
        class="close-action"
        @click="$emit('close')"
      >
        Close
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'HistoryDetails',

  props: {
    examination: {
      type: Object,
      required: true
    }
  },

  emits: ['close'],

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const value = new Date(date)

      return Number.isNaN(value.getTime())
        ? date
        : value.toLocaleDateString('en-IN', {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
          })
    }
  }
}
</script>

<style scoped>
.history-details {
  padding: 24px;
  background: white;
  border-radius: 20px;
}

.close-button {
  width: 34px;
  height: 34px;
  border: none;
  border-radius: 50%;
  background: #fff3e6;
}

.details-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 22px;
}

.details-grid div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.details-grid span {
  color: var(--text-muted);
  font-size: 12px;
}

.details-grid strong {
  font-size: 13px;
  overflow-wrap: anywhere;
}

.close-action {
  padding: 9px 22px;
  border: none;
  border-radius: 30px;
  background: var(--primary);
  color: white;
}

@media (max-width: 480px) {
  .details-grid {
    grid-template-columns: 1fr;
  }
}
</style>