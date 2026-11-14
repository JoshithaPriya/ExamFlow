
<template>
  <div class="course-form">
    <form @submit.prevent="submitForm">
      <div class="mb-3">
        <label class="form-label">Course Name</label>
        <input
          v-model="course.courseName"
          type="text"
          class="form-control"
          placeholder="Enter course name"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Course Code</label>
        <input
          v-model="course.courseCode"
          type="text"
          class="form-control"
          placeholder="Enter course code"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Course Description</label>
        <textarea
          v-model="course.description"
          class="form-control"
          rows="4"
          placeholder="Enter course description"
        ></textarea>
      </div>

      <div class="form-actions">
        <button
          type="button"
          class="btn cancel-button"
          @click="$emit('cancel')"
          :disabled="loading"
        >
          Cancel
        </button>

        <button type="submit" class="btn save-button" :disabled="loading">
          {{ loading ? 'Saving...' : 'Add Course' }}
        </button>
      </div>
    </form>
  </div>
</template>

<script>
export default {
  name: 'CourseForm',

  props: {
    loading: {
      type: Boolean,
      default: false
    }
  },

  emits: ['save', 'cancel'],

  data() {
    return {
      course: {
        courseName: '',
        courseCode: '',
        description: ''
      }
    }
  },

  methods: {
    submitForm() {
      if (!this.course.courseName.trim() || !this.course.courseCode.trim()) {
        return
      }

      this.$emit('save', { ...this.course })
    }
  }
}
</script>

<style scoped>
.course-form {
  width: 100%;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-dark);
}

.form-control {
  padding: 12px 14px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  font-size: 13px;
}

.form-control:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
}

.cancel-button {
  border: 1px solid var(--border-color);
  border-radius: 30px;
  padding: 10px 22px;
}

.save-button {
  background: var(--primary);
  color: white;
  border-radius: 30px;
  padding: 10px 22px;
}

.save-button:hover {
  background: #cf6120;
  color: white;
}
</style>
