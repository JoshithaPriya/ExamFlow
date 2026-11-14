
<template>
  <DashboardLayout
    role="student"
    title="Examinations"
    description="Browse examinations and find available booking slots."
  >
    <div class="examinations-page">
      <div class="page-heading">
        <div>
          <h4>Explore Examinations</h4>
          <p>
            Find your examinations, check their details, and view available slots.
          </p>
        </div>

        <div class="exam-count">
          <i class="bi bi-journal-bookmark me-2"></i>
          {{ filteredExaminations.length }} Examinations
        </div>
      </div>

      <ExaminationFilters
        v-model:search-query="searchQuery"
        v-model:selected-course="selectedCourse"
        v-model:selected-status="selectedStatus"
        :courses="courses"
      />

      <div v-if="filteredExaminations.length" class="examination-grid">
        <ExaminationCard
          v-for="examination in filteredExaminations"
          :key="examination.id"
          :examination="examination"
        />
      </div>

      <div v-else class="empty-state">
        <div class="empty-icon">
          <i class="bi bi-journal-x"></i>
        </div>

        <h5>
          {{
            hasActiveFilters
              ? 'No matching examinations found'
              : 'No examinations available'
          }}
        </h5>

        <p>
          {{
            hasActiveFilters
              ? 'Try changing your search or filter selections.'
              : 'Examinations published by the administrator will appear here.'
          }}
        </p>

        <button
          v-if="hasActiveFilters"
          type="button"
          class="reset-button"
          @click="resetFilters"
        >
          <i class="bi bi-arrow-counterclockwise me-2"></i>
          Clear Filters
        </button>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import ExaminationFilters from '@/components/student/examinations/ExaminationFilters.vue'
import ExaminationCard from '@/components/student/examinations/ExaminationCard.vue'

export default {
  name: 'StudentExaminationsView',

  components: {
    DashboardLayout,
    ExaminationFilters,
    ExaminationCard
  },

  data() {
    return {
      examinations: [],
      courses: [],

      searchQuery: '',
      selectedCourse: 'all',
      selectedStatus: 'all'
    }
  },

  computed: {
    filteredExaminations() {
      let result = [...this.examinations]

      if (this.searchQuery.trim()) {
        const query = this.searchQuery.trim().toLowerCase()

        result = result.filter(examination => {
          const name = (examination.name || '').toLowerCase()
          const courseName = (examination.courseName || '').toLowerCase()
          const description = (examination.description || '').toLowerCase()

          return (
            name.includes(query) ||
            courseName.includes(query) ||
            description.includes(query)
          )
        })
      }

      if (this.selectedCourse !== 'all') {
        result = result.filter(examination =>
          String(examination.courseId) === this.selectedCourse
        )
      }

      if (this.selectedStatus !== 'all') {
        result = result.filter(examination =>
          (examination.status || '').toLowerCase() === this.selectedStatus
        )
      }

      return result
    },

    hasActiveFilters() {
      return (
        this.searchQuery.trim() !== '' ||
        this.selectedCourse !== 'all' ||
        this.selectedStatus !== 'all'
      )
    }
  },

  methods: {
    resetFilters() {
      this.searchQuery = ''
      this.selectedCourse = 'all'
      this.selectedStatus = 'all'
    }
  }
}
</script>

<style scoped>
.examinations-page {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
}

.page-heading h4 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 6px;
}

.page-heading p {
  color: var(--text-muted);
  font-size: 13px;
  margin-bottom: 0;
}

.exam-count {
  padding: 10px 16px;
  border-radius: 50px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 12px;
  font-weight: 500;
  white-space: nowrap;
}

.examination-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
  align-items: stretch;
}

.empty-state {
  padding: 60px 20px;
  text-align: center;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
}

.empty-icon {
  width: 65px;
  height: 65px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 18px;
  border-radius: 20px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 28px;
}

.empty-state h5 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 9px;
}

.empty-state p {
  color: var(--text-muted);
  font-size: 12px;
  margin-bottom: 18px;
}

.reset-button {
  border: none;
  border-radius: 50px;
  padding: 10px 20px;
  background: var(--primary);
  color: #ffffff;
  font-size: 12px;
  transition: 0.2s ease;
}

.reset-button:hover {
  background: #cf6120;
  transform: translateY(-2px);
}

@media (max-width: 1100px) {
  .examination-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 650px) {
  .examination-grid {
    grid-template-columns: 1fr;
  }

  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
