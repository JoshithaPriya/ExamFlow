<template>
  <div class="result-details">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h5 class="fw-bold mb-0">Result Details</h5>

      <button class="close-button" @click="$emit('close')">
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <h6 class="fw-semibold">
      {{ result.examinationName || '—' }}
    </h6>

    <p class="text-muted small">
      {{ result.courseName || '—' }}
    </p>

    <div class="marks-card">
      <span>Marks Obtained</span>
      <h2>{{ result.marks ?? '—' }}</h2>
    </div>

    <div class="details-grid">
      <div>
        <span>Examination Date</span>
        <strong>{{ formatDate(result.date) }}</strong>
      </div>

      <div>
        <span>Examiner</span>
        <strong>{{ result.examinerName || '—' }}</strong>
      </div>

      <div>
        <span>Evaluation Status</span>
        <strong>Published</strong>
      </div>

      <div>
        <span>Evaluation Date</span>
        <strong>{{ formatDate(result.evaluationDate) }}</strong>
      </div>
    </div>

    <div v-if="result.feedback" class="feedback">
      <h6 class="fw-semibold">Examiner Feedback</h6>
      <p class="text-muted small mb-0">
        {{ result.feedback }}
      </p>
    </div>

    <div class="text-end mt-4">
      <button class="close-action" @click="$emit('close')">
        Close
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultDetails',

  props: {
    result: {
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
        : value.toLocaleDateString('en-IN')
    }
  }
}
</script>

<style scoped>
.result-details {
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

.marks-card {
  margin: 22px 0;
  padding: 22px;
  text-align: center;
  background: #fff3e6;
  border-radius: 15px;
}

.marks-card span {
  color: #777;
  font-size: 12px;
}

.marks-card h2 {
  margin: 8px 0 0;
  color: var(--primary);
  font-weight: 700;
}

.details-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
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
}

.feedback {
  margin-top: 24px;
  padding: 16px;
  background: #faf8f5;
  border-radius: 12px;
}

.feedback h6 {
  font-size: 13px;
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