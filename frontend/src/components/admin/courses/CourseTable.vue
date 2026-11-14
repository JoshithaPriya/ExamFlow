
<template>
  <div class="course-table">
    <div class="table-header">
      <div>
        <h5>Course List</h5>
        <p>View available courses</p>
      </div>

      <div class="search-box">
        <i class="bi bi-search"></i>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search courses..."
        />
      </div>
    </div>

    <div class="table-responsive">
      <table class="table align-middle">
        <thead>
          <tr>
            <th>Course Name</th>
            <th>Course Code</th>
            <th>Description</th>
          </tr>
        </thead>

        <tbody v-if="filteredCourses.length">
          <tr v-for="course in filteredCourses" :key="course.course_id">
            <td>{{ course.course_name }}</td>
            <td>{{ course.course_code }}</td>
            <td>{{ course.description || '—' }}</td>
          </tr>
        </tbody>
      </table>

      <div v-if="filteredCourses.length === 0" class="empty-state">
        <i class="bi bi-journal-bookmark"></i>
        <h6>No courses available</h6>
        <p>
          {{ searchQuery
            ? 'No courses match your search.'
            : 'Courses will appear here once they are added.' }}
        </p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'CourseTable',

  props: {
    courses: {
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
    filteredCourses() {
      const query = this.searchQuery.trim().toLowerCase()

      if (!query) {
        return this.courses
      }

      return this.courses.filter(course =>
        (course.course_name || '').toLowerCase().includes(query) ||
        (course.course_code || '').toLowerCase().includes(query)
      )
    }
  }
}
</script>

<style scoped>
.course-table {
  background: white;
  padding: 24px;
  border: 1px solid var(--border-color);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.table-header h5 {
  font-size: 16px;
  font-weight: 700;
  margin-bottom: 5px;
}

.table-header p {
  font-size: 11px;
  color: var(--text-muted);
  margin: 0;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  background: #fff8f2;
  border-radius: 25px;
}

.search-box input {
  width: 170px;
  border: none;
  outline: none;
  background: transparent;
  font-size: 12px;
}

.table {
  font-size: 12px;
}

.table thead th {
  color: var(--text-muted);
  font-weight: 600;
  border-bottom-color: var(--border-color);
  white-space: nowrap;
}

.table tbody td {
  padding-top: 16px;
  padding-bottom: 16px;
}

.empty-state {
  padding: 45px 15px;
  text-align: center;
}

.empty-state > i {
  font-size: 30px;
  color: var(--primary);
}

.empty-state h6 {
  margin-top: 12px;
  font-weight: 600;
  font-size: 13px;
}

.empty-state p {
  color: var(--text-muted);
  font-size: 11px;
  margin: 0;
}

@media (max-width: 768px) {
  .table-header {
    align-items: stretch;
    flex-direction: column;
  }

  .search-box input {
    width: 100%;
  }
}
</style>
