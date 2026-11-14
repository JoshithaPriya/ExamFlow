
<template>
  <div class="examination-form">
    <form @submit.prevent="submitForm">

      <div v-if="error" class="alert alert-danger">
        {{ error }}
      </div>

      <div class="mb-3">
        <label class="form-label">Examination Name</label>
        <input
          v-model.trim="examination.examName"
          type="text"
          class="form-control"
          placeholder="Enter examination name"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Course</label>
        <select
          v-model="examination.courseId"
          class="form-select"
          required
        >
          <option value="" disabled>Select a course</option>
          <option
            v-for="course in courses"
            :key="course.course_id"
            :value="course.course_id"
          >
            {{ course.course_code }} - {{ course.course_name }}
          </option>
        </select>
      </div>

      <div class="mb-3">
        <label class="form-label">Examination Type</label>
        <select v-model="examination.examType" class="form-select" required>
          <option value="" disabled>Select examination type</option>
          <option value="Viva">Viva</option>
          <option value="Practical">Practical</option>
          <option value="Project Demo">Project Demo</option>
          <option value="Assessment">Assessment</option>
        </select>
      </div>

      <div class="mb-3">
        <label class="form-label">Instructions</label>
        <textarea
          v-model.trim="examination.instructions"
          class="form-control"
          rows="3"
          placeholder="Enter examination instructions"
        ></textarea>
      </div>

      <div class="row">
        <div class="col-md-6 mb-3">
          <label class="form-label">Duration (minutes)</label>
          <input
            v-model.number="examination.duration"
            type="number"
            min="1"
            class="form-control"
            required
          />
        </div>

        <div class="col-md-6 mb-3">
          <label class="form-label">Maximum Marks</label>
          <input
            v-model.number="examination.maximumMarks"
            type="number"
            min="1"
            class="form-control"
            required
          />
        </div>
      </div>

      <div class="mb-3">
        <label class="form-label">Slot Creation Starts</label>
        <input
          v-model="examination.slotCreationStart"
          type="datetime-local"
          class="form-control"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Slot Creation Ends</label>
        <input
          v-model="examination.slotCreationEnd"
          type="datetime-local"
          class="form-control"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Student Booking Starts</label>
        <input
          v-model="examination.slotBookingStart"
          type="datetime-local"
          class="form-control"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Student Booking Ends</label>
        <input
          v-model="examination.slotBookingEnd"
          type="datetime-local"
          class="form-control"
          required
        />
      </div>

      <div class="form-actions">
        <button
          type="button"
          class="cancel-button"
          :disabled="loading"
          @click="$emit('cancel')"
        >
          Cancel
        </button>

        <button
          type="submit"
          class="save-button"
          :disabled="loading"
        >
          {{ loading ? 'Creating...' : 'Create Examination' }}
        </button>
      </div>

    </form>
  </div>
</template>


<script>
export default {
  name: 'ExaminationForm',

  props: {
    courses: {
      type: Array,
      default: () => []
    },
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
      examination: {
        examName: '',
        courseId: '',
        examType: '',
        duration: null,
        maximumMarks: null,
        instructions: '',
        slotCreationStart: '',
        slotCreationEnd: '',
        slotBookingStart: '',
        slotBookingEnd: ''
      }
    }
  },

  methods: {
    submitForm() {
      const exam = this.examination

      if (
        !exam.examName ||
        !exam.courseId ||
        !exam.examType ||
        !exam.duration ||
        !exam.maximumMarks ||
        !exam.slotCreationStart ||
        !exam.slotCreationEnd ||
        !exam.slotBookingStart ||
        !exam.slotBookingEnd
      ) {
        return
      }

      if (
        exam.slotCreationStart >= exam.slotCreationEnd ||
        exam.slotBookingStart >= exam.slotBookingEnd
      ) {
        return
      }

      this.$emit('save', { ...exam })
    }
  }
}
</script>

<style scoped>
.examination-form {
  width: 100%;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
}

.form-control,
.form-select {
  padding: 12px 14px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  font-size: 13px;
}

.form-control:focus,
.form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 22px;
}

.cancel-button,
.save-button {
  border: none;
  border-radius: 30px;
  padding: 11px 20px;
  font-size: 12px;
}

.cancel-button {
  background: #f1f1f1;
  color: var(--text-dark);
}

.save-button {
  background: var(--primary);
  color: white;
  font-weight: 600;
}

.save-button:hover {
  background: #cf6120;
}
</style>