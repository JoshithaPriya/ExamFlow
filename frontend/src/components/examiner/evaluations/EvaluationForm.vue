

<template>
  <div class="evaluation-form">
    <div class="form-heading">
      <div>
        <h5>{{ isReadOnly ? 'Evaluation Details' : 'Evaluate Student' }}</h5>
        <p>Review the submission and enter marks according to the rubric.</p>
      </div>

      <span class="evaluation-label">
        <i class="bi bi-clipboard-check me-1"></i>
        {{ isReadOnly ? 'Submitted' : 'Evaluation' }}
      </span>
    </div>

    <div class="student-info">
      <div class="student-avatar">
        {{ getInitials(student.studentName) }}
      </div>

      <div>
        <h6>{{ student.studentName || 'Student' }}</h6>
        <p>{{ student.studentEmail || '—' }}</p>
        <small>{{ student.examinationName || 'Examination' }}</small>
      </div>
    </div>

    <template v-if="isReadOnly">
      <div class="rubric-section">
        <h6>Evaluation Result</h6>

        <div class="evaluation-summary">
          <div>
            <span>Total Marks Awarded</span>
            <strong>{{ initialEvaluation?.totalMarks ?? '—' }}</strong>
          </div>

          <div>
            <span>Evaluation Date</span>
            <strong>{{ formatDate(initialEvaluation?.evaluationDate) }}</strong>
          </div>
        </div>
      </div>

      <div class="feedback-section">
        <label class="form-label">Feedback / Remarks</label>
        <div class="form-control" style="min-height: 100px; white-space: pre-wrap;">{{ initialEvaluation?.remarks || 'No remarks provided.' }}</div>
      </div>
    </template>

    <form v-else @submit.prevent="submitEvaluation">
      <div class="rubric-section">
        <div class="section-heading">
          <div>
            <h6>Evaluation Rubric</h6>
            <p>Assign marks for each evaluation criterion.</p>
          </div>

          <div class="total-marks">
            <span>Total Marks</span>
            <strong>{{ totalAwarded }} / {{ maximumMarks }}</strong>
          </div>
        </div>

        <div v-if="criteria.length === 0" class="empty-rubric">
          <i class="bi bi-clipboard2-x"></i>
          <p>No rubric criteria are available for this examination.</p>
        </div>

        <div
          v-for="(criterion, index) in criteria"
          :key="criterion.rubric_id"
          class="criterion-card"
        >
          <div class="criterion-heading">
            <div>
              <h6>{{ criterion.criterion_name }}</h6>
              <p>{{ criterion.description || 'No description provided.' }}</p>
            </div>

            <span class="maximum-marks">
              Max: {{ Number(criterion.maximum_marks) || 0 }}
            </span>
          </div>

          <div class="marks-input">
            <label :for="`criterion-${index}`">Marks Awarded</label>

            <div class="marks-control">
              <input
                :id="`criterion-${index}`"
                v-model.number="criterion.awardedMarks"
                type="number"
                class="form-control"
                min="0"
                :max="Number(criterion.maximum_marks) || 0"
                step="0.5"
                required
              />

              <span>/ {{ Number(criterion.maximum_marks) || 0 }}</span>
            </div>

            <small v-if="errors[index]" class="field-error">
              {{ errors[index] }}
            </small>
          </div>
        </div>
      </div>

      <div class="feedback-section">
        <label for="evaluation-feedback" class="form-label">
          Feedback / Remarks
        </label>

        <textarea
          id="evaluation-feedback"
          v-model="remarks"
          class="form-control"
          rows="4"
          placeholder="Enter feedback for the student..."
        ></textarea>
      </div>

      <div class="evaluation-summary">
        <div>
          <span>Total Marks Awarded</span>
          <strong>{{ totalAwarded }} / {{ maximumMarks }}</strong>
        </div>

        <div>
          <span>Evaluation Progress</span>
          <strong>{{ completionPercentage }}%</strong>
        </div>
      </div>

      <p v-if="validationMessage" class="validation-message">
        {{ validationMessage }}
      </p>

      <div class="form-actions">
        <button
          type="button"
          class="secondary-button"
          @click="$emit('cancel')"
        >
          Cancel
        </button>

        <button
          type="submit"
          class="primary-button"
          :disabled="criteria.length === 0 || saving"
        >
          <i class="bi bi-check-circle me-2"></i>
          {{ saving ? 'Submitting...' : 'Submit Evaluation' }}
        </button>
      </div>
    </form>

    <div v-if="isReadOnly" class="form-actions">
      <button
        type="button"
        class="secondary-button"
        @click="$emit('cancel')"
      >
        Close
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'EvaluationForm',

  props: {
    student: {
      type: Object,
      default: () => ({})
    },
    rubric: {
      type: Array,
      default: () => []
    },
    initialEvaluation: {
      type: Object,
      default: null
    },
    isReadOnly: {
      type: Boolean,
      default: false
    },
    saving: {
      type: Boolean,
      default: false
    }
  },

  emits: ['submit', 'cancel'],

  data() {
    return {
      criteria: [],
      remarks: '',
      errors: {},
      validationMessage: ''
    }
  },

  computed: {
    maximumMarks() {
      return this.criteria.reduce((total, criterion) => {
        return total + (Number(criterion.maximum_marks) || 0)
      }, 0)
    },

    totalAwarded() {
      return this.criteria.reduce((total, criterion) => {
        return total + (Number(criterion.awardedMarks) || 0)
      }, 0)
    },

    completionPercentage() {
      if (this.maximumMarks === 0) return 0

      return Math.round(
        (this.totalAwarded / this.maximumMarks) * 100
      )
    }
  },

  watch: {
    rubric: {
      immediate: true,
      handler() {
        this.loadRubric()
      }
    }
  },

  methods: {
    loadRubric() {
      this.criteria = this.rubric.map(item => ({
        rubric_id: item.id,
        criterion_name: item.name,
        description: item.description,
        maximum_marks: Number(item.maxMarks) || 0,
        awardedMarks: ''
      }))

      this.remarks = ''
      this.errors = {}
      this.validationMessage = ''
    },

    getInitials(name) {
      if (!name) return '?'

      return name
        .trim()
        .split(/\s+/)
        .slice(0, 2)
        .map(part => part.charAt(0).toUpperCase())
        .join('')
    },

    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(date)

      if (Number.isNaN(parsedDate.getTime())) return date

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    },

    validateEvaluation() {
      this.errors = {}
      this.validationMessage = ''

      if (this.criteria.length === 0) {
        this.validationMessage = 'No rubric criteria are available.'
        return false
      }

      let valid = true

      this.criteria.forEach((criterion, index) => {
        const marks = Number(criterion.awardedMarks)
        const maximum = Number(criterion.maximum_marks)

        if (
          criterion.awardedMarks === '' ||
          criterion.awardedMarks === null ||
          !Number.isFinite(marks)
        ) {
          this.errors[index] = 'Enter the marks awarded.'
          valid = false
        } else if (marks < 0 || marks > maximum) {
          this.errors[index] = `Marks must be between 0 and ${maximum}.`
          valid = false
        }
      })

      if (!valid) {
        this.validationMessage =
          'Please correct the marks before submitting.'
      }

      return valid
    },

    submitEvaluation() {
      if (!this.validateEvaluation()) return

      this.$emit('submit', {
        criteria: this.criteria.map(criterion => ({
          rubric_id: criterion.rubric_id,
          awardedMarks: Number(criterion.awardedMarks)
        })),
        remarks: this.remarks.trim()
      })
    }
  }
}
</script>

<style scoped>
.evaluation-form {
  background: #ffffff;
  border-radius: 18px;
}

.form-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
  margin-bottom: 22px;
}

.form-heading h5 {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 5px;
}

.form-heading p {
  font-size: 12px;
  color: var(--text-muted);
  margin-bottom: 0;
}

.evaluation-label {
  flex-shrink: 0;
  padding: 7px 12px;
  border-radius: 50px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 11px;
}

.student-info {
  display: flex;
  align-items: center;
  gap: 13px;
  padding: 17px;
  margin-bottom: 24px;
  border-radius: 15px;
  background: #fff8f2;
  border: 1px solid #f7e9dc;
}

.student-avatar {
  width: 46px;
  height: 46px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #ffe3d0;
  color: var(--primary);
  font-size: 14px;
  font-weight: 600;
}

.student-info h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 3px;
}

.student-info p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 3px;
}

.student-info small {
  color: #98745c;
  font-size: 11px;
}

.rubric-section {
  margin-bottom: 24px;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 16px;
}

.section-heading h6 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 4px;
}

.section-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.total-marks {
  text-align: right;
  flex-shrink: 0;
}

.total-marks span,
.total-marks strong {
  display: block;
}

.total-marks span {
  color: var(--text-muted);
  font-size: 10px;
}

.total-marks strong {
  color: var(--primary);
  font-size: 16px;
}

.criterion-card {
  padding: 17px;
  margin-bottom: 12px;
  border: 1px solid var(--border-color);
  border-radius: 14px;
}

.criterion-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  margin-bottom: 15px;
}

.criterion-heading h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 5px;
}

.criterion-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.maximum-marks {
  flex-shrink: 0;
  padding: 5px 10px;
  border-radius: 50px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 10px;
  font-weight: 500;
}

.marks-input {
  max-width: 240px;
}

.marks-input label,
.feedback-section .form-label {
  font-size: 12px;
  font-weight: 500;
  margin-bottom: 7px;
}

.marks-control {
  display: flex;
  align-items: center;
  gap: 10px;
}

.marks-control .form-control {
  max-width: 120px;
  padding: 9px 12px;
  border-radius: 10px;
  border: 1px solid var(--border-color);
  font-size: 13px;
}

.marks-control .form-control:focus,
.feedback-section .form-control:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.marks-control span {
  color: var(--text-muted);
  font-size: 12px;
}

.field-error {
  display: block;
  color: #dc3545;
  font-size: 10px;
  margin-top: 5px;
}

.empty-rubric {
  padding: 28px;
  text-align: center;
  background: #fff8f2;
  border-radius: 14px;
  color: var(--text-muted);
}

.empty-rubric i {
  font-size: 25px;
  color: var(--primary);
}

.empty-rubric p {
  font-size: 12px;
  margin: 9px 0 0;
}

.feedback-section {
  margin-bottom: 22px;
}

.feedback-section .form-control {
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 12px;
  font-size: 12px;
  resize: vertical;
}

.evaluation-summary {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  padding: 16px;
  margin-bottom: 22px;
  background: #fff8f2;
  border-radius: 14px;
}

.evaluation-summary div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.evaluation-summary span {
  color: var(--text-muted);
  font-size: 11px;
}

.evaluation-summary strong {
  color: var(--text-dark);
  font-size: 16px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.primary-button,
.secondary-button {
  border: none;
  border-radius: 50px;
  padding: 10px 20px;
  font-size: 12px;
  font-weight: 500;
  transition: 0.2s ease;
}

.primary-button {
  background: var(--primary);
  color: #ffffff;
}

.primary-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-2px);
}

.primary-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.secondary-button {
  background: #f1f1f1;
  color: #444444;
}

.secondary-button:hover {
  background: #e5e5e5;
}

.validation-message {
  color: #dc3545;
  font-size: 11px;
  margin: 12px 0 0;
  text-align: right;
}

@media (max-width: 576px) {
  .form-heading,
  .section-heading {
    flex-direction: column;
    align-items: flex-start;
  }

  .total-marks {
    text-align: left;
  }

  .evaluation-summary {
    flex-direction: column;
  }

  .form-actions {
    flex-direction: column-reverse;
  }

  .form-actions button {
    width: 100%;
  }
}
</style>
