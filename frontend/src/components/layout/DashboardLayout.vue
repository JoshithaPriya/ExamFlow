<template>
  <div class="dashboard-shell">
    <AppSidebar :role="role" />

    <main class="dashboard-main">
      <AppHeader :page-title="pageTitle" :role="role" />

      <section class="dashboard-content">
        <slot />
      </section>
    </main>
  </div>
</template>

<script>
import AppSidebar from './AppSidebar.vue'
import AppHeader from './AppHeader.vue'

export default {
  name: 'DashboardLayout',
  components: {
    AppSidebar,
    AppHeader
  },
  props: {
    pageTitle: {
      type: String,
      default: 'Dashboard'
    },
    role: {
      type: String,
      default: 'admin'
    }
  }
}
</script>

<style scoped>
.dashboard-shell {
  display: flex;
  gap: 24px;
  padding: 24px;
  min-height: 100vh;
}

.dashboard-main {
  flex: 1;
  min-width: 0;
  padding: 12px;
}

.dashboard-content {
  width: 100%;
}

@media (max-width: 768px) {
  .dashboard-shell {
    display: block;
    padding: 12px;
  }

  .dashboard-main {
    padding: 8px;
    padding-bottom: 90px;
  }
}
</style>