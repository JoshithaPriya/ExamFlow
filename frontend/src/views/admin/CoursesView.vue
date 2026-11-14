
<template>
  <DashboardLayout page-title="Course Management" role="admin">
    <div class="courses-page">
      <div class="page-heading">
        <div>
          <h4>Manage Courses</h4>
          <p>Create and manage courses offered for examinations.</p>
        </div>

        <button class="add-button" @click="openAddForm">
          <i class="bi bi-plus-lg"></i>
          Add Course
        </button>
      </div>

      <div v-if="loading" class="text-center py-4">
        Loading courses...
      </div>

      <div v-else-if="error" class="alert alert-danger">
        {{ error }}
        <button class="btn btn-sm btn-outline-danger ms-2" @click="loadCourses">
          Retry
        </button>
      </div>

      <CourseTable v-else :courses="courses" />

      <div v-if="notice" class="alert alert-success mt-3">
        {{ notice }}
      </div>

      <div v-if="showForm" class="modal-overlay" @click.self="closeForm">
        <div class="course-modal">
          <div class="modal-heading">
            <h5>Add New Course</h5>
            <button class="close-button" @click="closeForm">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>

          <CourseForm
            :loading="saving"
            @save="saveCourse"
            @cancel="closeForm"
          />

          <div v-if="formError" class="alert alert-danger mt-3 mb-0">
            {{ formError }}
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import CourseForm from '@/components/admin/courses/CourseForm.vue'
import CourseTable from '@/components/admin/courses/CourseTable.vue'
import { getCourses, createCourse } from '@/services/adminService'

export default {
  name: 'CoursesView',

  components: {
    DashboardLayout,
    CourseForm,
    CourseTable
  },

  data() {
    return {
      courses: [],
      showForm: false,
      loading: false,
      saving: false,
      error: '',
      formError: '',
      notice: ''
    }
  },

  created() {
    this.loadCourses()
  },

  methods: {
    async loadCourses() {
      this.loading = true
      this.error = ''

      try {
        const response = await getCourses()
        this.courses = Array.isArray(response) ? response : []
      } catch (err) {
        this.error = err.message || 'Failed to load courses.'
      } finally {
        this.loading = false
      }
    },

    openAddForm() {
      this.formError = ''
      this.notice = ''
      this.showForm = true
    },

    closeForm() {
      this.showForm = false
      this.formError = ''
    },

    async saveCourse(course) {
      this.saving = true
      this.formError = ''

      try {
        await createCourse(course)
        this.closeForm()
        this.notice = 'Course created successfully.'
        await this.loadCourses()
      } catch (err) {
        this.formError = err.message || 'Failed to create course.'
      } finally {
        this.saving = false
      }
    }
  }
}
</script>

<style scoped>
.courses-page {
  width: 100%;
}

.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.page-heading h4 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 6px;
}

.page-heading p {
  color: var(--text-muted);
  font-size: 12px;
  margin: 0;
}

.add-button {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 11px 20px;
  border: none;
  border-radius: 30px;
  background: var(--primary);
  color: white;
  font-size: 12px;
  font-weight: 600;
}

.add-button:hover {
  background: #cf6120;
}

.modal-overlay {
  position: fixed;
  inset: 0;
  z-index: 1100;
  display: grid;
  place-items: center;
  padding: 20px;
  background: rgba(17, 24, 39, 0.4);
}

.course-modal {
  width: 100%;
  max-width: 520px;
  padding: 26px;
  background: white;
  border-radius: 22px;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
}

.modal-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.modal-heading h5 {
  font-weight: 700;
  font-size: 17px;
}

.close-button {
  border: none;
  background: transparent;
  font-size: 18px;
}

@media (max-width: 576px) {
  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
