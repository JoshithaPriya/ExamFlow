
<template>
  <header class="app-header">
    <div class="header-title">
      <h5>{{ pageTitle }}</h5>
      <p>Manage your examination activities</p>
    </div>

    <div class="header-actions">
      <div class="search-container">
        <div class="search-box">
          <i class="bi bi-search"></i>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search students or examiners..."
            @input="handleSearch"
            @focus="showResults = true"
          />
          <span v-if="searching" class="spinner-border spinner-border-sm"></span>
        </div>

        <div
          v-if="showResults && searchQuery.trim() && role.toLowerCase() === 'admin'"
          class="search-results"
        >
          <div v-if="searching" class="search-message">
            Searching...
          </div>

          <div v-else-if="searchError" class="search-message text-danger">
            {{ searchError }}
          </div>

          <div v-else-if="searchResults.length">
            <button
              v-for="user in searchResults"
              :key="user.user_id"
              type="button"
              class="search-result-item"
              @click="selectResult(user)"
            >
              <div class="result-avatar">
                {{ getInitials(user.full_name) }}
              </div>
              <div class="result-info">
                <strong>{{ user.full_name }}</strong>
                <small>{{ user.email }}</small>
              </div>
              <span class="result-role">{{ user.role }}</span>
            </button>
          </div>

          <div v-else class="search-message">
            No matching students or examiners found.
          </div>
        </div>
      </div>

      <button class="icon-button" aria-label="Notifications">
        <i class="bi bi-bell"></i>
      </button>

      <div class="profile">
        <div class="profile-avatar">
          <i class="bi bi-person-fill"></i>
        </div>
        <div class="profile-info">
          <span>Account</span>
          <small>{{ role }}</small>
        </div>
      </div>

      <button class="logout-button" @click="handleLogout">
        <i class="bi bi-box-arrow-right"></i>
        Logout
      </button>
    </div>

    <div
      v-if="selectedUser"
      class="modal-backdrop-custom"
      @click.self="selectedUser = null"
    >
      <div class="user-detail-modal">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h5 class="fw-bold mb-0">User Details</h5>
          <button
            class="btn-close"
            @click="selectedUser = null"
          ></button>
        </div>

        <div class="detail-row">
          <span>Name</span>
          <strong>{{ selectedUser.full_name }}</strong>
        </div>
        <div class="detail-row">
          <span>Email</span>
          <strong>{{ selectedUser.email }}</strong>
        </div>
        <div class="detail-row">
          <span>Role</span>
          <strong>{{ selectedUser.role }}</strong>
        </div>
        <div class="detail-row">
          <span>Contact</span>
          <strong>{{ selectedUser.contact_number || '—' }}</strong>
        </div>
        <div class="detail-row">
          <span>Status</span>
          <strong>{{ selectedUser.status || '—' }}</strong>
        </div>
      </div>
    </div>
  </header>
</template>

<script>
import { authStore } from '@/services/authStore'
import { searchRecords } from '@/services/adminService'

export default {
  name: 'AppHeader',

  props: {
    pageTitle: {
      type: String,
      default: 'Dashboard'
    },
    role: {
      type: String,
      default: 'Admin'
    }
  },

  data() {
    return {
      searchQuery: '',
      searchResults: [],
      searching: false,
      searchError: '',
      showResults: false,
      selectedUser: null,
      debounceTimer: null
    }
  },

  beforeUnmount() {
    clearTimeout(this.debounceTimer)
  },

  methods: {
    handleSearch() {
      clearTimeout(this.debounceTimer)
      this.searchResults = []
      this.searchError = ''

      if (
        this.role.toLowerCase() !== 'admin' ||
        !this.searchQuery.trim()
      ) {
        this.searching = false
        return
      }

      this.showResults = true
      this.searching = true

      this.debounceTimer = setTimeout(async () => {
        try {
          const response = await searchRecords(this.searchQuery.trim())
          this.searchResults = Array.isArray(response) ? response : []
        } catch (error) {
          this.searchError = error.message
        } finally {
          this.searching = false
        }
      }, 350)
    },

    getInitials(name) {
      return (name || '?')
        .trim()
        .split(/\s+/)
        .slice(0, 2)
        .map(part => part[0].toUpperCase())
        .join('')
    },

    selectResult(user) {
      this.selectedUser = user
      this.showResults = false
    },

    async handleLogout() {
      await authStore.logout()
      this.$router.push('/login')
    }
  }
}
</script>
<style scoped>
.app-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 28px;
}

.header-title h5 {
  font-weight: 700;
  margin: 0;
}

.header-title p {
  color: var(--text-muted);
  font-size: 12px;
  margin: 5px 0 0;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 18px;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 10px;
  background: rgba(255, 255, 255, 0.75);
  padding: 11px 16px;
  border-radius: 30px;
}

.search-box input {
  border: none;
  outline: none;
  background: transparent;
  width: 150px;
  font-size: 12px;
}

.icon-button {
  border: none;
  background: white;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  font-size: 18px;
}

.profile {
  display: flex;
  align-items: center;
  gap: 10px;
}

.profile-avatar {
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  background: var(--accent-yellow);
  border-radius: 50%;
  font-size: 19px;
}

.profile-info {
  display: flex;
  flex-direction: column;
  font-size: 12px;
  font-weight: 600;
}

.profile-info small {
  color: var(--text-muted);
  font-weight: 400;
}

.logout-button {
  display: flex;
  align-items: center;
  gap: 8px;
  border: none;
  background: var(--accent-yellow);
  color: #111827;
  padding: 11px 16px;
  border-radius: 25px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}

.logout-button:hover {
  background: #f5cc35;
}

@media (max-width: 768px) {
  .app-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .header-actions {
    width: 100%;
    justify-content: space-between;
    flex-wrap: wrap;
  }

  .search-box {
    flex: 1;
  }
}
</style>
