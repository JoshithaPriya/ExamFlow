
<template>
  <div class="auth-field">
    <label :for="inputId">{{ label }}</label>

    <input
      :id="inputId"
      :type="type"
      :placeholder="placeholder"
      :value="modelValue"
      @input="$emit('update:modelValue', $event.target.value)"
    />

    <p v-if="error" class="field-error">
      {{ error }}
    </p>
  </div>
</template>

<script>
export default {
  name: 'AuthFormField',

  props: {
    label: String,
    type: {
      type: String,
      default: 'text'
    },
    placeholder: String,
    modelValue: String,
    error: String
  },

  emits: ['update:modelValue'],

  computed: {
    inputId() {
      return `auth-${this.label?.toLowerCase().replace(/\s+/g, '-') || 'field'}`
    }
  }
}
</script>

<style scoped>
.auth-field {
  margin-bottom: 18px;
}

.auth-field label {
  display: block;
  margin-bottom: 8px;
  font-size: 13px;
  font-weight: 500;
}

.auth-field input {
  width: 100%;
  padding: 12px 15px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  outline: none;
}

.auth-field input:focus {
  border-color: var(--primary);
}

.field-error {
  color: var(--danger);
  font-size: 11px;
  margin-top: 5px;
}
</style>
