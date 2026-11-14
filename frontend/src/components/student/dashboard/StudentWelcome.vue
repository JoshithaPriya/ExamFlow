
<template>
  <div class="student-welcome">
    <div class="welcome-content">
      <div class="welcome-text">
        <span class="welcome-label">
          <i class="bi bi-mortarboard-fill me-2"></i>
          STUDENT PORTAL
        </span>

        <h2>Welcome back!</h2>

        <p>
          Manage your examinations, book available slots,
          and keep track of your results — all in one place.
        </p>

        <router-link
          to="/student/examinations"
          class="explore-button"
        >
          Explore Examinations
          <i class="bi bi-arrow-right ms-2"></i>
        </router-link>
      </div>

      <div class="welcome-illustration">
        <div class="illustration-circle">
          <i class="bi bi-journal-check"></i>
        </div>

        <div class="floating-icon floating-icon-one">
          <i class="bi bi-calendar-event"></i>
        </div>

        <div class="floating-icon floating-icon-two">
          <i class="bi bi-award"></i>
        </div>

        <div class="floating-icon floating-icon-three">
          <i class="bi bi-book"></i>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentWelcome'
}
</script>

<style scoped>
.student-welcome {
  position: relative;
  overflow: hidden;
  padding: 32px 38px;
  border-radius: 22px;
  background: linear-gradient(115deg, #fff0df, #ffe0c3, #ffd6ad);
  border: 1px solid rgba(232, 116, 42, 0.12);
}

.welcome-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  min-height: 185px;
  gap: 24px;
}

.welcome-text {
  max-width: 540px;
  position: relative;
  z-index: 1;
}

.welcome-label {
  display: inline-flex;
  align-items: center;
  padding: 7px 13px;
  margin-bottom: 15px;
  border-radius: 50px;
  background: rgba(255, 255, 255, 0.65);
  color: var(--primary);
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 1px;
}

.welcome-text h2 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 10px;
}

.welcome-text p {
  max-width: 440px;
  color: #80634e;
  font-size: 13px;
  line-height: 1.8;
  margin-bottom: 20px;
}

.explore-button {
  display: inline-flex;
  align-items: center;
  padding: 11px 20px;
  border-radius: 50px;
  background: var(--primary);
  color: #ffffff;
  font-size: 12px;
  font-weight: 500;
  transition: 0.2s ease;
}

.explore-button:hover {
  background: #cf6120;
  color: #ffffff;
  transform: translateY(-2px);
}

.welcome-illustration {
  position: relative;
  width: 190px;
  height: 165px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.illustration-circle {
  width: 125px;
  height: 125px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.65);
  color: var(--primary);
  font-size: 65px;
  box-shadow: 0 12px 30px rgba(130, 80, 40, 0.08);
}

.floating-icon {
  position: absolute;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 13px;
  background: #ffffff;
  color: var(--primary);
  font-size: 17px;
  box-shadow: 0 6px 18px rgba(80, 50, 30, 0.1);
}

.floating-icon-one {
  top: 5px;
  right: 18px;
}

.floating-icon-two {
  bottom: 8px;
  right: 12px;
  color: #c18a19;
}

.floating-icon-three {
  bottom: 18px;
  left: 5px;
  color: #198754;
}

@media (max-width: 768px) {
  .student-welcome {
    padding: 26px;
  }

  .welcome-illustration {
    width: 130px;
  }

  .illustration-circle {
    width: 100px;
    height: 100px;
    font-size: 50px;
  }
}

@media (max-width: 576px) {
  .welcome-content {
    min-height: auto;
  }

  .welcome-illustration {
    display: none;
  }

  .welcome-text h2 {
    font-size: 23px;
  }
}
</style>
