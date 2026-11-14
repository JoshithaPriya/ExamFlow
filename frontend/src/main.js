import { createApp } from "vue";
import App from "./App.vue";
import router from "./router";

// Bootstrap styles and icons
import "bootstrap/dist/css/bootstrap.min.css";
import "bootstrap-icons/font/bootstrap-icons.css";
import "bootstrap/dist/js/bootstrap.bundle.min.js";

// Project styles
import "./assets/styles/variables.css";
import "./assets/styles/global.css";
import "./assets/styles/auth.css";
import "./assets/styles/dashboard.css";

// Create and mount the Vue application
createApp(App).use(router).mount("#app");
