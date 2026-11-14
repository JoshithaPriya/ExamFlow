<template>
  <aside class="app-sidebar">
    <div class="sidebar-logo">
      <div class="logo-icon">
        <i class="bi bi-mortarboard-fill"></i>
      </div>
      <span>ExamFlow</span>
    </div>

   <nav class="sidebar-navigation">
  <router-link
    v-for="item in navigationItems"
    :key="item.path"
    :to="item.path"
    class="sidebar-link"
    active-class="active"
  >
    <i :class="['bi', item.icon]"></i>
    <span>{{ item.label }}</span>
  </router-link>
</nav>

    <div class="sidebar-footer">
      <span>Examination Portal</span>
    </div>
  </aside>
</template>

<script>
export default {
  name: 'AppSidebar',
  props: {
    role: {
      type: String,
      default: 'admin'
    }
  },
  computed: {
  navigationItems() {
    const navigation = {
      admin: [
        { label: 'Dashboard', icon: 'bi-grid', path: '/admin/dashboard' },
        { label: 'Courses', icon: 'bi-book', path: '/admin/courses' },
        { label: 'Examinations', icon: 'bi-journal-text', path: '/admin/examinations' },
        { label: 'Examiners', icon: 'bi-people', path: '/admin/examiners' },
        { label: 'Rubrics', icon: 'bi-clipboard-check', path: '/admin/rubrics' },
        { label: 'Bookings', icon: 'bi-calendar-check', path: '/admin/bookings' },
        { label: 'Results', icon: 'bi-award', path: '/admin/results' }
      ],
      examiner: [
        { label: 'Dashboard', icon: 'bi-grid', path: '/examiner/dashboard' },
        { label: 'Examinations', icon: 'bi-journal-text', path: '/examiner/examinations' },
        { label: 'My Slots', icon: 'bi-calendar', path: '/examiner/slots' },
        { label: 'Students', icon: 'bi-people', path: '/examiner/students' },
        { label: 'Evaluations', icon: 'bi-clipboard-check', path: '/examiner/evaluations' }
      ],
      student: [
        { label: 'Dashboard', icon: 'bi-grid', path: '/student/dashboard' },
        { label: 'Examinations', icon: 'bi-journal-text', path: '/student/examinations' },
        { label: 'My Bookings', icon: 'bi-calendar-check', path: '/student/bookings' },
        { label: 'History', icon: 'bi-clock-history', path: '/student/history' },
        { label: 'Results', icon: 'bi-award', path: '/student/results' }
      ]
    }

    return navigation[this.role] || navigation.admin
  }
},
}
</script>

<style scoped>
.app-sidebar {
  width: 110px;
  min-height: calc(100vh - 48px);
  padding: 24px 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: rgba(255, 255, 255, 0.55);
  backdrop-filter: blur(18px);
  border: 1px solid rgba(255, 255, 255, 0.7);
  border-radius: 28px;
  box-shadow: var(--card-shadow);
}

.sidebar-logo {
  text-align: center;
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 40px;
}

.logo-icon {
  font-size: 25px;
  color: var(--primary);
  margin-bottom: 6px;
}

.sidebar-navigation {
  display: flex;
  flex-direction: column;
  gap: 18px;
  width: 100%;
}

.sidebar-footer {
  margin-top: auto;
  font-size: 9px;
  color: var(--text-muted);
  text-align: center;
}

@media (max-width: 768px) {
  .app-sidebar {
    width: auto;
    min-height: auto;
    position: fixed;
    bottom: 12px;
    left: 12px;
    right: 12px;
    z-index: 1000;
    flex-direction: row;
    justify-content: center;
  }

  .sidebar-logo,
  .sidebar-footer {
    display: none;
  }

  .sidebar-navigation {
    flex-direction: row;
    justify-content: space-around;
  }
}

.sidebar-link {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 12px 5px;
  color: var(--text-muted);
  border-radius: 16px;
  font-size: 10px;
  transition: 0.2s ease;
}

.sidebar-link i {
  font-size: 21px;
}

.sidebar-link:hover {
  color: var(--primary);
  background: rgba(232, 116, 42, 0.08);
}

.sidebar-link.active {
  background: var(--text-dark);
  color: white;
}

.sidebar-link span {
  text-align: center;
}

@media (max-width: 768px) {
  .sidebar-link {
    flex: 1;
    font-size: 9px;
    padding: 9px 2px;
  }

  .sidebar-link i {
    font-size: 19px;
  }
}
</style>