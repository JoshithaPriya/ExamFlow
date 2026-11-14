<template>
  <div class="auth-field">
    <label :for="fieldId">{{ label }}</label>

    <div class="password-input-wrapper">
      <input
        :id="fieldId"
        :type="passwordVisible ? 'text' : 'password'"
        :value="modelValue"
        :placeholder="placeholder"
        :required="required"
        autocomplete="current-password"
        @input="$emit('update:modelValue', $event.target.value)"
      />

      <button
        type="button"
        class="password-toggle"
        :aria-label="passwordVisible ? 'Hide password' : 'Show password'"
        @click="toggleVisibility"
      >
        <i :class="passwordVisible ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
      </button>
    </div>

    <small v-if="error" class="field-error">
      {{ error }}
    </small>
  </div>
</template>

<script>
export default {
  name: 'PasswordField',

  props: {
    label: {
      type: String,
      default: 'Password'
    },
    modelValue: {
      type: String,
      default: ''
    },
    placeholder: {
      type: String,
      default: 'Enter your password'
    },
    error: {
      type: String,
      default: ''
    },
    required: {
      type: Boolean,
      default: true
    }
  },

  emits: ['update:modelValue'],

  data() {
    return {
      passwordVisible: false
    }
  },

  computed: {
    fieldId() {
      return `password-${this._.uid}`
    }
  },

  methods: {
    /** Toggle password visibility. */
    toggleVisibility() {
      this.passwordVisible = !this.passwordVisible
    }
  }
}
</script>

<style scoped>
.password-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.password-input-wrapper input {
  width: 100%;
  padding: 12px 45px 12px 15px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  outline: none;
  font-size: 13px;
  transition: border-color 0.2s ease;
}

.password-input-wrapper input:focus {
  border-color: var(--primary);
}

.password-toggle {
  position: absolute;
  right: 14px;
  border: none;
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  font-size: 17px;
}

.password-toggle:hover {
  color: var(--primary);
}

.field-error {
  display: block;
  color: var(--danger);
  font-size: 11px;
  margin-top: 5px;
}
</style>