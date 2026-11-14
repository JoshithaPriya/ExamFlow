<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-brand">
        <i class="bi bi-mortarboard-fill"></i>
        <span>ExamFlow</span>
      </div>

      <slot />
    </div>
  </div>
</template>

<script>
export default {
  name: 'AuthLayout'
}
</script>

<style scoped>
.auth-brand {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
  margin-bottom: 30px;
  color: var(--primary);
  font-size: 22px;
  font-weight: 700;
}

.auth-brand i {
  font-size: 28px;
}
</style>