
<template>
  <AuthLayout>
    <div class="register-heading">
      <h2>Create Account</h2>
      <p>Register to continue to ExamFlow</p>
    </div>

    <!-- Role Selection -->
    <div class="role-section">
      <label class="role-label">Select Account Type</label>

      <div class="role-selector">
        <button
          v-for="item in roles"
          :key="item.value"
          type="button"
          class="role-option"
          :class="{
            active: selectedRole === item.value,
            disabled: item.value !== 'student'
          }"
          :disabled="item.value !== 'student'"
          @click="selectedRole = item.value"
        >
          <i :class="item.icon"></i>
          <span>{{ item.label }}</span>
        </button>
      </div>

      <small class="role-note">
        Admin and Examiner accounts are created by the Admin.
      </small>
    </div>

    <form @submit.prevent="handleRegister">
      <AuthFormField
        v-model="fullName"
        label="Full Name"
        type="text"
        placeholder="Enter your full name"
      />

      <AuthFormField
        v-model="email"
        label="Email Address"
        type="email"
        placeholder="Enter your email"
      />

      <AuthFormField
        v-model="contactNumber"
        label="Contact Number"
        type="tel"
        placeholder="Enter your contact number"
      />

      <PasswordField
        v-model="password"
        label="Password"
        placeholder="Create a password"
      />

      <p v-if="message" :class="messageType">
        {{ message }}
      </p>

      <button
        type="submit"
        class="register-button"
        :disabled="loading || selectedRole !== 'student'"
      >
        {{ loading ? 'Creating account...' : 'Register as Student' }}
      </button>
    </form>

    <div class="login-link">
      Already have an account?
      <router-link to="/login">Sign in</router-link>
    </div>
  </AuthLayout>
</template>

<script>
import AuthLayout from '@/components/auth/AuthLayout.vue'
import AuthFormField from '@/components/auth/AuthFormField.vue'
import PasswordField from '@/components/auth/PasswordField.vue'
import { registerStudent } from '@/services/authService'

export default {
  name: 'RegisterView',

  components: {
    AuthLayout,
    AuthFormField,
    PasswordField
  },

  data() {
    return {
      selectedRole: 'student',

      roles: [
        { label: 'Admin', value: 'admin', icon: 'bi bi-shield-lock' },
        { label: 'Examiner', value: 'examiner', icon: 'bi bi-clipboard-check' },
        { label: 'Student', value: 'student', icon: 'bi bi-mortarboard' }
      ],

      fullName: '',
      email: '',
      contactNumber: '',
      password: '',
      message: '',
      messageType: 'error-message',
      loading: false
    }
  },

  methods: {
    async handleRegister() {
      this.message = ''

      if (this.selectedRole !== 'student') {
        this.message = 'Only students can register.'
        return
      }

      if (!this.fullName.trim() || !this.email.trim() || !this.password) {
        this.message = 'Please fill in all required fields.'
        return
      }

      if (this.password.length < 8) {
        this.message = 'Password must contain at least 8 characters.'
        return
      }

      try {
        this.loading = true

        await registerStudent({
          fullName: this.fullName.trim(),
          email: this.email.trim(),
          password: this.password,
          contactNumber: this.contactNumber.trim()
        })

        this.messageType = 'success-message'
        this.message = 'Registration successful! Please sign in.'

        this.fullName = ''
        this.email = ''
        this.contactNumber = ''
        this.password = ''
      } catch (error) {
        this.messageType = 'error-message'
        this.message = error.message || 'Registration failed.'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.register-heading {
  text-align: center;
  margin-bottom: 22px;
}

.register-heading h2 {
  font-size: 25px;
  font-weight: 700;
  margin-bottom: 8px;
}

.register-heading p {
  color: var(--text-muted);
  font-size: 13px;
}

.role-section {
  margin-bottom: 22px;
}

.role-label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 10px;
}

.role-selector {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 9px;
}

.role-option {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 13px 5px;
  border: 1px solid var(--border-color);
  border-radius: 13px;
  background: white;
  color: var(--text-muted);
  font-size: 12px;
  cursor: pointer;
}

.role-option i {
  font-size: 20px;
}

.role-option.active {
  background: var(--accent-yellow);
  border-color: var(--accent-yellow);
  color: #111827;
  font-weight: 700;
}

.role-option.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.role-note {
  display: block;
  margin-top: 9px;
  color: var(--text-muted);
  font-size: 10px;
}

.register-button {
  width: 100%;
  padding: 13px;
  margin-top: 12px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: white;
  font-weight: 600;
  cursor: pointer;
}

.register-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.error-message,
.success-message {
  font-size: 12px;
  margin-top: 12px;
}

.error-message {
  color: var(--danger);
}

.success-message {
  color: #198754;
}

.login-link {
  text-align: center;
  margin-top: 24px;
  font-size: 12px;
  color: var(--text-muted);
}

.login-link a {
  color: var(--primary);
  font-weight: 600;
}
</style>
