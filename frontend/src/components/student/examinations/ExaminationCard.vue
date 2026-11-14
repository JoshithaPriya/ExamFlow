
<template>
  <div class="examination-card">
    <div class="card-top">
      <div class="exam-icon">
        <i class="bi bi-journal-bookmark-fill"></i>
      </div>

      <span :class="['status-badge', statusClass]">
        {{ formattedStatus }}
      </span>
    </div>

    <div class="exam-content">
      <span class="course-name">
        <i class="bi bi-book me-1"></i>
        {{ examination.courseName || 'Course not specified' }}
      </span>

      <h5>{{ examination.name || 'Untitled Examination' }}</h5>

      <p class="exam-description">
        {{ examination.description || 'No examination description available.' }}
      </p>
    </div>

    <div class="exam-details">
      <div class="detail-item">
        <i class="bi bi-calendar3"></i>
        <div>
          <span>Date</span>
          <strong>{{ formatDate(examination.examDate) }}</strong>
        </div>
      </div>

      <div class="detail-item">
        <i class="bi bi-clock"></i>
        <div>
          <span>Duration</span>
          <strong>
            {{ examination.duration || '—' }}
            {{ examination.duration ? 'minutes' : '' }}
          </strong>
        </div>
      </div>

      <div class="detail-item">
        <i class="bi bi-award"></i>
        <div>
          <span>Total Marks</span>
          <strong>{{ examination.totalMarks ?? '—' }}</strong>
        </div>
      </div>
    </div>

    <div class="card-footer">
      <router-link
        v-if="canBook"
        :to="{
         path: '/student/book-slot',
        query: {examinationId: examination.exam_id || examination.id}
        }"
        class="book-button"
      >
        View Available Slots
        <i class="bi bi-arrow-right ms-2"></i>
      </router-link>

      <button
        v-else
        type="button"
        class="book-button disabled-button"
        disabled
      >
        {{ formattedStatus }}
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ExaminationCard',

  props: {
    examination: {
      type: Object,
      required: true
    }
  },

  computed: {
    formattedStatus() {
      const status = (this.examination.status || 'upcoming')
        .replace(/_/g, ' ')

      return status.replace(/\b\w/g, character => character.toUpperCase())
    },

    statusClass() {
      const status = (this.examination.status || 'upcoming').toLowerCase()

      if (status === 'upcoming') return 'status-upcoming'
      if (status === 'ongoing') return 'status-ongoing'
      if (status === 'completed') return 'status-completed'
      if (status === 'closed') return 'status-closed'

      return 'status-default'
    },

    canBook() {
      const status = (this.examination.status || 'upcoming').toLowerCase()

      return (
        status === 'upcoming' &&
        this.examination.bookingOpen !== false &&
        (this.examination.exam_id || this.examination.id) != null
        
      )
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
    }
  }
}
</script>

<style scoped>
.examination-card {
  display: flex;
  flex-direction: column;
  min-height: 340px;
  padding: 22px;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: 20px;
  box-shadow: var(--card-shadow);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.examination-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 32px rgba(80, 50, 30, 0.12);
}

.card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 19px;
}

.exam-icon {
  width: 46px;
  height: 46px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  background: #fff1e7;
  color: var(--primary);
  font-size: 21px;
}

.status-badge {
  padding: 6px 12px;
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

.status-closed {
  background: #f1f1f1;
  color: #666666;
}

.status-default {
  background: #f1f1f1;
  color: #666666;
}

.exam-content {
  flex: 1;
}

.course-name {
  display: inline-block;
  margin-bottom: 9px;
  color: var(--primary);
  font-size: 11px;
  font-weight: 500;
}

.exam-content h5 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 9px;
  line-height: 1.5;
  overflow-wrap: anywhere;
}

.exam-description {
  color: var(--text-muted);
  font-size: 11px;
  line-height: 1.7;
  margin-bottom: 18px;
  overflow-wrap: anywhere;
}

.exam-details {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 15px 10px;
  padding: 17px 0;
  border-top: 1px solid #f5eee8;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 9px;
}

.detail-item > i {
  color: var(--primary);
  font-size: 16px;
}

.detail-item div {
  display: flex;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}

.detail-item span {
  color: var(--text-muted);
  font-size: 10px;
}

.detail-item strong {
  color: var(--text-dark);
  font-size: 11px;
  font-weight: 500;
  overflow-wrap: anywhere;
}

.card-footer {
  padding: 0;
  border: none;
  background: transparent;
}

.book-button {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  padding: 11px 15px;
  border: none;
  border-radius: 50px;
  background: var(--primary);
  color: #ffffff;
  font-size: 11px;
  font-weight: 500;
  text-decoration: none;
  transition: 0.2s ease;
}

.book-button:hover {
  background: #cf6120;
  color: #ffffff;
  transform: translateY(-2px);
}

.disabled-button {
  background: #eeeeee;
  color: #888888;
  cursor: not-allowed;
  transform: none;
}

.disabled-button:hover {
  background: #eeeeee;
  color: #888888;
  transform: none;
}

@media (max-width: 576px) {
  .examination-card {
    padding: 18px;
  }
}
</style>
