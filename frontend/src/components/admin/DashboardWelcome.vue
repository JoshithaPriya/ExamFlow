<template>
  <section class="dashboard-welcome">
    <div>
      <p class="welcome-label">ADMINISTRATION</p>
      <h2>Welcome to ExamFlow</h2>
      <p class="welcome-description">
        Manage courses, examinations, examiners and student bookings
        from one place.
      </p>
    </div>

    <div class="welcome-icon">
      <i class="bi bi-mortarboard-fill"></i>
    </div>
  </section>
</template>

<script>
export default {
  name: 'DashboardWelcome'
}
</script>

<style scoped>
.dashboard-welcome {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 28px 32px;
  margin-bottom: 24px;
  background: linear-gradient(110deg, #fff0dc, #ffffff);
  border-radius: 22px;
  border: 1px solid rgba(255, 255, 255, 0.8);
}

.welcome-label {
  color: var(--primary);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.dashboard-welcome h2 {
  font-size: 24px;
  font-weight: 700;
  margin: 8px 0;
}

.welcome-description {
  color: var(--text-muted);
  font-size: 12px;
  margin: 0;
}

.welcome-icon {
  width: 65px;
  height: 65px;
  display: grid;
  place-items: center;
  border-radius: 20px;
  background: var(--accent-yellow);
  font-size: 30px;
}

@media (max-width: 576px) {
  .dashboard-welcome {
    padding: 22px;
  }

  .dashboard-welcome h2 {
    font-size: 19px;
  }

  .welcome-icon {
    display: none;
  }
}
</style>