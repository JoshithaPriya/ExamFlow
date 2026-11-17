import { reactive } from "vue";
import { getCurrentUser, logoutUser } from "./authService";

export const authStore = reactive({
  user: null,
  checked: false,
  loading: false,

  get isLoggedIn() {
    return !!this.user;
  },

  get role() {
    return this.user?.role || null;
  },

  async checkSession() {
    if (this.checked) return this.user;

    this.loading = true;

    try {
      const response = await getCurrentUser();
      this.user = response.user || null;
    } catch (error) {
      this.user = null;
    } finally {
      this.checked = true;
      this.loading = false;
    }

    return this.user;
  },

  setUser(user) {
    this.user = user;
    this.checked = true;
  },

  async logout() {
    try {
      await logoutUser();
    } finally {
      this.user = null;
      this.checked = true;
    }
  },
});
