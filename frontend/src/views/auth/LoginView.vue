
<template>
  <AuthLayout>
    <div class="login-heading">
      <h2>Welcome Back!</h2>
      <p>Sign in to continue to ExamFlow</p>
    </div>

    <form @submit.prevent="handleLogin">
      <AuthFormField
        v-model="email"
        label="Email Address"
        type="email"
        placeholder="Enter your email"
      />

      <PasswordField
        v-model="password"
        label="Password"
        placeholder="Enter your password"
      />

      <p v-if="errorMessage" class="validation-message">
        {{ errorMessage }}
      </p>

      <button
        type="submit"
        class="login-button"
        :disabled="loading"
      >
        {{ loading ? 'Signing in...' : 'Sign In' }}
        <i v-if="!loading" class="bi bi-arrow-right"></i>
      </button>
    </form>

    <div class="register-link">
      Don't have a student account?
      <router-link to="/register">Register here</router-link>
    </div>
  </AuthLayout>
</template>

<script>
import AuthLayout from '@/components/auth/AuthLayout.vue'
import AuthFormField from '@/components/auth/AuthFormField.vue'
import PasswordField from '@/components/auth/PasswordField.vue'
import { loginUser } from '@/services/authService'
import { authStore } from '@/services/authStore'

export default {
  name: 'LoginView',

  components: {
    AuthLayout,
    AuthFormField,
    PasswordField
  },

  data() {
    return {
      email: '',
      password: '',
      errorMessage: '',
      loading: false
    }
  },

  methods: {
    async handleLogin() {
      this.errorMessage = ''

      if (!this.email.trim() || !this.password) {
        this.errorMessage = 'Please enter your email and password.'
        return
      }

      try {
        this.loading = true

        const response = await loginUser(
          this.email.trim(),
          this.password
        )
        authStore.setUser(response.user)

        const role = response.user.role

        const dashboardRoutes = {
          admin: '/admin/dashboard',
          examiner: '/examiner/dashboard',
          student: '/student/dashboard'
        }

        if (!dashboardRoutes[role]) {
          throw new Error('Invalid user role.')
        }

        await this.$router.push(dashboardRoutes[role])
      } catch (error) {
        this.errorMessage = error.message || 'Login failed.'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.login-heading {
  text-align: center;
  margin-bottom: 30px;
}

.login-heading h2 {
  font-size: 25px;
  font-weight: 700;
  margin-bottom: 8px;
}

.login-heading p {
  color: var(--text-muted);
  font-size: 13px;
}

.login-button {
  width: 100%;
  padding: 13px;
  margin-top: 12px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: white;
  font-weight: 600;
  transition: 0.2s ease;
}

.login-button:hover {
  background: #cf6120;
  transform: translateY(-2px);
}

.login-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.validation-message {
  color: var(--danger);
  font-size: 12px;
  margin: 10px 0;
}

.register-link {
  text-align: center;
  margin-top: 24px;
  font-size: 12px;
  color: var(--text-muted);
}

.register-link a {
  color: var(--primary);
  font-weight: 600;
}
</style>
