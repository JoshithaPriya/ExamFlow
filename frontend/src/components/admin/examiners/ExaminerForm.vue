
<template>
  <div class="examiner-form">
    <form @submit.prevent="submitForm">

      <div class="mb-3">
        <label class="form-label">Examiner Name</label>
        <input
          v-model.trim="examiner.fullName"
          type="text"
          class="form-control"
          placeholder="Enter examiner name"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Email Address</label>
        <input
          v-model.trim="examiner.email"
          type="email"
          class="form-control"
          placeholder="Enter examiner email"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Department</label>
        <input
          v-model.trim="examiner.department"
          type="text"
          class="form-control"
          placeholder="Enter department"
          required
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Contact Number</label>
        <input
          v-model.trim="examiner.contactNumber"
          type="tel"
          class="form-control"
          placeholder="Enter contact number"
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Password</label>
        <input
          v-model="examiner.password"
          type="password"
          class="form-control"
          placeholder="Create initial password"
          required
          minlength="8"
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Confirm Password</label>
        <input
          v-model="confirmPassword"
          type="password"
          class="form-control"
          placeholder="Confirm password"
          required
          minlength="8"
        />
      </div>

      <p v-if="error" class="error-message">{{ error }}</p>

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
          {{ loading ? 'Creating...' : 'Add Examiner' }}
        </button>
      </div>

    </form>
  </div>
</template>

<script>
export default {
  name: 'ExaminerForm',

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
      examiner: {
        fullName: '',
        email: '',
        password: '',
        department: '',
        contactNumber: ''
      },
      confirmPassword: ''
    }
  },

  methods: {
    submitForm() {
      if (
        !this.examiner.fullName ||
        !this.examiner.email ||
        !this.examiner.department ||
        !this.examiner.password
      ) {
        return
      }

      if (this.examiner.password.length < 8) {
        return
      }

      if (this.examiner.password !== this.confirmPassword) {
        return
      }

      this.$emit('save', { ...this.examiner })
    }
  }
}
</script>


<style scoped>
.examiner-form {
  width: 100%;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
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

.cancel-button,
.save-button {
  border: none;
  border-radius: 30px;
  padding: 10px 20px;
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

.error-message {
  color: #dc3545;
  font-size: 12px;
  margin-top: 10px;
}
</style>
