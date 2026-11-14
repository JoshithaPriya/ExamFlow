
<template>
  <form @submit.prevent="submitForm">
    <div class="mb-3">
      <label class="form-label">Criterion Name</label>
      <input
        v-model.trim="rubric.criterionName"
        type="text"
        class="form-control"
        placeholder="e.g. Technical Knowledge"
        required
      />
    </div>

    <div class="mb-3">
      <label class="form-label">Description</label>
      <textarea
        v-model.trim="rubric.description"
        class="form-control"
        rows="3"
        placeholder="Describe this evaluation criterion"
      ></textarea>
    </div>

    <div class="mb-3">
      <label class="form-label">Maximum Marks</label>
      <input
        v-model.number="rubric.maximumMarks"
        type="number"
        class="form-control"
        min="1"
        placeholder="Enter maximum marks"
        required
      />
    </div>

    <div class="mb-4">
      <label class="form-label">Weightage</label>
      <input
        v-model.number="rubric.weightage"
        type="number"
        class="form-control"
        min="0"
        step="any"
        placeholder="Enter weightage"
        required
      />
    </div>

    <div v-if="error" class="alert alert-danger py-2">
      {{ error }}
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
        :disabled="loading"
      >
        {{ loading ? 'Saving...' : 'Create Criterion' }}
      </button>
    </div>
  </form>
</template>

<script>
export default {
  name: 'RubricForm',

  props: {
    loading: {
      type: Boolean,
      default: false
    },
    error: {
      type: String,
      default: ''
    }
  },

  emits: ['save', 'cancel'],

  data() {
    return {
      rubric: {
        criterionName: '',
        description: '',
        maximumMarks: '',
        weightage: ''
      }
    }
  },

  methods: {
    submitForm() {
      if (
        !this.rubric.criterionName ||
        this.rubric.maximumMarks === '' ||
        this.rubric.weightage === '' ||
        Number(this.rubric.maximumMarks) <= 0 ||
        Number(this.rubric.weightage) < 0
      ) {
        return
      }

      this.$emit('save', { ...this.rubric })
    }
  }
}
</script>


<style scoped>
.criterion-card {
  padding: 16px;
  border: 1px solid var(--border-color);
  border-radius: 14px;
  background: #fffaf5;
}

.form-control {
  border-radius: 10px;
  padding: 10px 12px;
}

.form-control:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.12);
}

.form-label {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-dark);
}

.primary-button {
  background: var(--primary);
  color: #fff;
  border: none;
  border-radius: 50px;
  padding: 10px 22px;
}

.primary-button:hover {
  background: #cf6120;
}
</style>
