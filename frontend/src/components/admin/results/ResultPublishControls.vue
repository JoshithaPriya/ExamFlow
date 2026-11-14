
<template>
  <div class="card shadow-sm border-0 rounded-4 p-4 mb-4">
    <h5 class="mb-3">Publish Examination Results</h5>

    <div class="row align-items-end g-3">
      <div class="col-md-8">
        <label class="form-label">Select Examination</label>

        <select
          class="form-select"
          :value="selectedExaminationId"
          @change="$emit('select', $event.target.value)"
        >
          <option value="" disabled>Select an examination</option>

          <option
            v-for="exam in examinations"
            :key="exam.exam_id"
            :value="String(exam.exam_id)"
          >
            {{ exam.exam_name }} - {{ exam.course_name }}
          </option>
        </select>
      </div>

      <div class="col-md-4">
        <button
          class="btn btn-warning w-100"
          :disabled="!selectedExamination || selectedExamination.results_published || publishing"
          @click="$emit('publish')"
        >
          <span v-if="publishing">Publishing...</span>
          <span v-else-if="selectedExamination?.results_published">
            Results Published
          </span>
          <span v-else>Publish Results</span>
        </button>
      </div>
    </div>

    <div v-if="selectedExamination" class="mt-3">
      <span class="text-muted">Publication status: </span>

      <span
        :class="selectedExamination.results_published
          ? 'badge bg-success'
          : 'badge bg-secondary'"
      >
        {{ selectedExamination.results_published ? 'Published' : 'Not Published' }}
      </span>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ResultPublishControls',

  props: {
    examinations: {
      type: Array,
      default: () => []
    },
    selectedExaminationId: {
      type: [String, Number],
      default: ''
    },
    publishing: {
      type: Boolean,
      default: false
    }
  },

  emits: ['select', 'publish'],

  computed: {
    selectedExamination() {
      return this.examinations.find(
        exam => String(exam.exam_id) === String(this.selectedExaminationId)
      ) || null
    }
  }
}
</script>

<style scoped>
.publish-card {
  padding: 24px;
  background: #fff;
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.publish-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  flex-shrink: 0;
  border-radius: 14px;
  background: #fff0dc;
  color: var(--primary);
  font-size: 21px;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
}

.form-select {
  padding: 11px 13px;
  border-radius: 11px;
  border-color: var(--border-color);
  font-size: 13px;
}

.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.publish-button {
  padding: 12px 18px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: #fff;
  font-size: 13px;
  font-weight: 500;
  transition: 0.2s ease;
}

.publish-button:hover:not(:disabled) {
  background: #cf6120;
  transform: translateY(-2px);
}

.publish-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.publication-info {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  padding: 18px;
  background: #fffaf5;
  border: 1px solid var(--border-color);
  border-radius: 14px;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 0;
}

.info-item > span:first-child {
  color: var(--text-muted);
  font-size: 11px;
}

.info-item strong {
  overflow-wrap: anywhere;
  font-size: 13px;
}

.publication-badge {
  width: fit-content;
  padding: 5px 10px;
  border-radius: 50px;
  font-size: 11px;
  font-weight: 600;
}

.published {
  color: #198754;
  background: #e8f6ee;
}

.unpublished {
  color: #b7791f;
  background: #fff5d8;
}

.empty-message {
  padding: 12px 15px;
  border-radius: 10px;
  background: #fff8ed;
  color: #9a6b28;
  font-size: 12px;
}

@media (max-width: 576px) {
  .publish-card {
    padding: 18px;
  }

  .publication-info {
    grid-template-columns: 1fr;
  }
}
</style>
