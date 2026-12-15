(() => {
    "use strict";

    const key = "bqp-theme";
    const root = document.documentElement;

    function restoreTheme() {
        let saved;
        try {
            if (!window.localStorage) {
                console.warn("Browser storage is disabled. Theme changes only apply to this page.");
                return;
            }
            saved = window.localStorage.getItem(key);
        } catch (error) {
            if (error.name !== "SecurityError") throw error;
            console.warn("Cannot read the saved BQP theme", error);
            return;
        }
        root.style.colorScheme = saved === "light" || saved === "dark" ? saved : "";
    }

    // Apply the saved choice before the first paint.
    restoreTheme();

    document.addEventListener("DOMContentLoaded", () => {
        const picker = document.querySelector(".theme-picker");
        const options = picker.querySelectorAll("input");

        function syncPicker() {
            const mode = root.style.colorScheme || "system";
            for (const option of options) option.checked = option.value === mode;
        }

        picker.addEventListener("change", event => {
            const mode = event.target.value;
            root.style.colorScheme = mode === "system" ? "" : mode;
            try {
                if (!window.localStorage) return;
                if (mode === "system") window.localStorage.removeItem(key);
                else window.localStorage.setItem(key, mode);
            } catch (error) {
                if (error.name !== "SecurityError" && error.name !== "QuotaExceededError") throw error;
                console.warn("Cannot save the BQP theme for future visits", error);
            }
        });

        window.addEventListener("pageshow", event => {
            if (event.persisted) restoreTheme();
            syncPicker();
        });
        window.addEventListener("storage", event => {
            if (event.key === key || event.key === null) {
                restoreTheme();
                syncPicker();
            }
        });

        syncPicker();
        picker.hidden = false;
    });
})();
