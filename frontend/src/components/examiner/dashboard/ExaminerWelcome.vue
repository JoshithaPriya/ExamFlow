
<template>
  <div class="welcome-banner">
    <div class="welcome-content">
      <div class="welcome-label">
        <i class="bi bi-mortarboard-fill me-2"></i>
        EXAMINER PORTAL
      </div>

      <h3>Welcome back!</h3>

      <p>
        Manage your assigned examinations, examination slots,
        and student evaluations from one place.
      </p>
    </div>

    <div class="welcome-illustration">
      <div class="illustration-circle">
        <i class="bi bi-person-workspace"></i>
      </div>
      <div class="illustration-decoration decoration-one"></div>
      <div class="illustration-decoration decoration-two"></div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ExaminerWelcome'
}
</script>

<style scoped>
.welcome-banner {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 190px;
  padding: 30px 36px;
  overflow: hidden;
  border-radius: 22px;
  background: linear-gradient(110deg, #fff0d9, #ffe0bd);
  box-shadow: var(--card-shadow);
}

.welcome-content {
  position: relative;
  z-index: 2;
  max-width: 520px;
}

.welcome-label {
  margin-bottom: 12px;
  color: var(--primary);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1.2px;
}

.welcome-content h3 {
  margin-bottom: 10px;
  color: var(--text-dark);
  font-size: 26px;
  font-weight: 700;
}

.welcome-content p {
  max-width: 460px;
  margin-bottom: 0;
  color: #78695d;
  font-size: 13px;
  line-height: 1.8;
}

.welcome-illustration {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 170px;
  height: 140px;
  flex-shrink: 0;
}

.illustration-circle {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 105px;
  height: 105px;
  border: 8px solid rgba(255, 255, 255, 0.55);
  border-radius: 50%;
  background: var(--primary);
  color: #fff;
  font-size: 43px;
  box-shadow: 0 12px 25px rgba(232, 116, 42, 0.2);
}

.illustration-decoration {
  position: absolute;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.45);
}

.decoration-one {
  top: 4px;
  right: 10px;
  width: 30px;
  height: 30px;
}

.decoration-two {
  bottom: 2px;
  left: 5px;
  width: 19px;
  height: 19px;
}

@media (max-width: 576px) {
  .welcome-banner {
    min-height: 160px;
    padding: 24px;
  }

  .welcome-content h3 {
    font-size: 21px;
  }

  .welcome-content p {
    font-size: 12px;
  }

  .welcome-illustration {
    width: 80px;
  }

  .illustration-circle {
    width: 65px;
    height: 65px;
    border-width: 5px;
    font-size: 27px;
  }
}
</style>
