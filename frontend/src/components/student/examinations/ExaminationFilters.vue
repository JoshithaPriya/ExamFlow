
<template>
  <div class="examination-filters">
    <div class="filter-search">
      <i class="bi bi-search"></i>
      <input
        :value="searchQuery"
        type="text"
        class="form-control"
        placeholder="Search examinations..."
        aria-label="Search examinations"
        @input="$emit('update:searchQuery', $event.target.value)"
      />
    </div>

    <div class="filter-select">
      <i class="bi bi-book"></i>
      <select
        :value="selectedCourse"
        class="form-select"
        aria-label="Filter by course"
        @change="$emit('update:selectedCourse', $event.target.value)"
      >
        <option value="all">All Courses</option>

        <option
          v-for="course in courses"
          :key="course.id"
          :value="String(course.id)"
        >
          {{ course.name }}
        </option>
      </select>
    </div>

    <div class="filter-select">
      <i class="bi bi-funnel"></i>
      <select
        :value="selectedStatus"
        class="form-select"
        aria-label="Filter by examination status"
        @change="$emit('update:selectedStatus', $event.target.value)"
      >
        <option value="all">All Statuses</option>
        <option value="upcoming">Upcoming</option>
        <option value="ongoing">Ongoing</option>
        <option value="completed">Completed</option>
      </select>
    </div>

    <button
      type="button"
      class="reset-button"
      @click="resetFilters"
    >
      <i class="bi bi-arrow-counterclockwise me-1"></i>
      Reset
    </button>
  </div>
</template>

<script>
export default {
  name: 'ExaminationFilters',

  props: {
    searchQuery: {
      type: String,
      default: ''
    },

    selectedCourse: {
      type: String,
      default: 'all'
    },

    selectedStatus: {
      type: String,
      default: 'all'
    },

    courses: {
      type: Array,
      default: () => []
    }
  },

  emits: [
    'update:searchQuery',
    'update:selectedCourse',
    'update:selectedStatus'
  ],

  methods: {
    resetFilters() {
      this.$emit('update:searchQuery', '')
      this.$emit('update:selectedCourse', 'all')
      this.$emit('update:selectedStatus', 'all')
    }
  }
}
</script>

<style scoped>
.examination-filters {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  padding: 18px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--card-shadow);
}

.filter-search,
.filter-select {
  position: relative;
}

.filter-search {
  flex: 1;
  min-width: 220px;
}

.filter-select {
  width: 190px;
}

.filter-search > i,
.filter-select > i {
  position: absolute;
  left: 13px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  font-size: 14px;
  pointer-events: none;
  z-index: 1;
}

.filter-search .form-control,
.filter-select .form-select {
  width: 100%;
  min-height: 42px;
  padding: 10px 13px 10px 36px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  background-color: #ffffff;
  color: var(--text-dark);
  font-size: 12px;
}

.filter-search .form-control:focus,
.filter-select .form-select:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(232, 116, 42, 0.1);
}

.reset-button {
  min-height: 42px;
  padding: 9px 15px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  background: #fff8f2;
  color: var(--primary);
  font-size: 12px;
  font-weight: 500;
  transition: 0.2s ease;
}

.reset-button:hover {
  background: #fff0e4;
  border-color: var(--primary);
}

@media (max-width: 768px) {
  .filter-search {
    flex-basis: 100%;
  }

  .filter-select {
    flex: 1;
    min-width: 150px;
  }
}

@media (max-width: 480px) {
  .examination-filters {
    padding: 14px;
  }

  .filter-select {
    flex-basis: 100%;
    width: 100%;
  }

  .reset-button {
    width: 100%;
  }
}
</style>
