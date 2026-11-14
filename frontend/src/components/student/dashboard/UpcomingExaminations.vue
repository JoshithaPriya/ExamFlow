
<template>
  <div class="upcoming-card">
    <div class="section-heading">
      <div>
        <h5>Upcoming Examinations</h5>
        <p>Keep track of your scheduled examinations.</p>
      </div>

      <router-link
        to="/student/examinations"
        class="view-all-link"
      >
        View All
        <i class="bi bi-arrow-right ms-1"></i>
      </router-link>
    </div>

    <div class="search-box">
      <i class="bi bi-search"></i>
      <input
        v-model="searchQuery"
        type="text"
        class="form-control"
        placeholder="Search examinations..."
        aria-label="Search upcoming examinations"
      />
    </div>

    <div v-if="filteredExaminations.length" class="examination-list">
      <div
        v-for="exam in filteredExaminations"
        :key="exam.id"
        class="examination-item"
      >
        <div class="exam-icon">
          <i class="bi bi-journal-text"></i>
        </div>

        <div class="exam-details">
          <h6>{{ exam.name }}</h6>
          <p>{{ exam.courseName || 'Course not specified' }}</p>

          <div class="exam-meta">
            <span>
              <i class="bi bi-calendar3 me-1"></i>
              {{ formatDate(exam.examDate) }}
            </span>

            <span>
              <i class="bi bi-clock me-1"></i>
              {{ exam.duration || '—' }} min
            </span>
          </div>
        </div>

        <span :class="['exam-status', statusClass(exam.status)]">
          {{ formatStatus(exam.status) }}
        </span>
      </div>
    </div>

    <div v-else class="empty-state">
      <div class="empty-icon">
        <i class="bi bi-calendar2-x"></i>
      </div>

      <h6>
        {{
          searchQuery
            ? 'No matching examinations'
            : 'No upcoming examinations'
        }}
      </h6>

      <p>
        {{
          searchQuery
            ? 'Try searching with a different examination name.'
            : 'Your upcoming examinations will appear here once they are available.'
        }}
      </p>

      <router-link
        v-if="!searchQuery"
        to="/student/examinations"
        class="browse-link"
      >
        Browse Examinations
        <i class="bi bi-arrow-right ms-1"></i>
      </router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: 'UpcomingExaminations',

  props: {
    examinations: {
      type: Array,
      default: () => []
    }
  },

  data() {
    return {
      searchQuery: ''
    }
  },

  computed: {
    filteredExaminations() {
      const query = this.searchQuery.trim().toLowerCase()

      if (!query) {
        return this.examinations
      }

      return this.examinations.filter(exam => {
        const name = (exam.name || '').toLowerCase()
        const courseName = (exam.courseName || '').toLowerCase()

        return name.includes(query) || courseName.includes(query)
      })
    }
  },

  methods: {
    formatDate(date) {
      if (!date) return '—'

      const parsedDate = new Date(`${date}T00:00:00`)

      if (Number.isNaN(parsedDate.getTime())) {
        return date
      }

      return parsedDate.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
      })
    },

    formatStatus(status) {
      if (!status) return 'Upcoming'

      return status
        .replace(/_/g, ' ')
        .replace(/\b\w/g, character => character.toUpperCase())
    },

    statusClass(status) {
      const value = (status || 'upcoming').toLowerCase()

      if (value === 'upcoming') return 'status-upcoming'
      if (value === 'ongoing') return 'status-ongoing'
      if (value === 'completed') return 'status-completed'

      return 'status-default'
    }
  }
}
</script>

<style scoped>
.upcoming-card {
  padding: 24px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 15px;
  margin-bottom: 20px;
}

.section-heading h5 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 5px;
}

.section-heading p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 0;
}

.view-all-link,
.browse-link {
  color: var(--primary);
  font-size: 11px;
  font-weight: 500;
  white-space: nowrap;
}

.view-all-link:hover,
.browse-link:hover {
  color: #cf6120;
}

.search-box {
  position: relative;
  margin-bottom: 16px;
}

.search-box i {
  position: absolute;
  left: 13px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
}

.search-box .form-control {
  padding: 10px 14px 10px 36px;
  border: 1px solid var(--border-color);
  border-radius: 50px;
  font-size: 12px;
}

.search-box .form-control:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.examination-list {
  display: flex;
  flex-direction: column;
}

.examination-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 17px 0;
  border-bottom: 1px solid #f5eee8;
}

.examination-item:last-child {
  border-bottom: none;
}

.exam-icon {
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 19px;
}

.exam-details {
  flex: 1;
  min-width: 0;
}

.exam-details h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 4px;
}

.exam-details p {
  color: var(--text-muted);
  font-size: 11px;
  margin-bottom: 7px;
}

.exam-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.exam-meta span {
  color: #888888;
  font-size: 10px;
}

.exam-status {
  flex-shrink: 0;
  padding: 6px 11px;
  border-radius: 50px;
  font-size: 10px;
  font-weight: 500;
}

.status-upcoming {
  background: #fff4df;
  color: #b7791f;
}

.status-ongoing {
  background: #e8efff;
  color: #3156a5;
}

.status-completed {
  background: #e8f6ed;
  color: #198754;
}

.status-default {
  background: #f1f1f1;
  color: #666666;
}

.empty-state {
  padding: 35px 15px;
  text-align: center;
}

.empty-icon {
  width: 55px;
  height: 55px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 14px;
  border-radius: 17px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 23px;
}

.empty-state h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 7px;
}

.empty-state p {
  max-width: 330px;
  margin: 0 auto 12px;
  color: var(--text-muted);
  font-size: 11px;
  line-height: 1.6;
}

@media (max-width: 576px) {
  .upcoming-card {
    padding: 17px;
  }

  .examination-item {
    flex-wrap: wrap;
  }

  .exam-status {
    margin-left: 58px;
  }
}
</style>
