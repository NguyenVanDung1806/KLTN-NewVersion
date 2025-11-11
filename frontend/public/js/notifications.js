/**
 * Toast Notifications System
 * Beautiful, non-intrusive notifications for user feedback
 */

const Notifications = {
    container: null,
    
    /**
     * Initialize notification container
     */
    init() {
        if (this.container) return;
        
        // Create container
        this.container = document.createElement('div');
        this.container.id = 'notification-container';
        this.container.className = 'fixed top-20 right-4 z-50 space-y-2';
        this.container.style.maxWidth = '400px';
        document.body.appendChild(this.container);
    },
    
    /**
     * Show a notification
     * @param {string} message - The message to display
     * @param {string} type - Type: success, error, warning, info
     * @param {number} duration - Duration in ms (0 = no auto-close)
     */
    show(message, type = 'info', duration = 5000) {
        this.init();
        
        const notification = document.createElement('div');
        notification.className = `transform transition-all duration-300 ease-out translate-x-full`;
        
        // Type-specific styles and icons
        const styles = {
            success: {
                bg: 'bg-green-50 border-green-500',
                text: 'text-green-800',
                icon: '✓',
                iconBg: 'bg-green-500'
            },
            error: {
                bg: 'bg-red-50 border-red-500',
                text: 'text-red-800',
                icon: '✕',
                iconBg: 'bg-red-500'
            },
            warning: {
                bg: 'bg-yellow-50 border-yellow-500',
                text: 'text-yellow-800',
                icon: '⚠',
                iconBg: 'bg-yellow-500'
            },
            info: {
                bg: 'bg-blue-50 border-blue-500',
                text: 'text-blue-800',
                icon: 'ℹ',
                iconBg: 'bg-blue-500'
            }
        };
        
        const style = styles[type] || styles.info;
        
        notification.innerHTML = `
            <div class="flex items-start p-4 rounded-lg shadow-lg border-l-4 ${style.bg} ${style.text} max-w-md">
                <div class="flex-shrink-0 w-8 h-8 ${style.iconBg} rounded-full flex items-center justify-center text-white font-bold mr-3">
                    ${style.icon}
                </div>
                <div class="flex-1 min-w-0">
                    <p class="text-sm font-medium break-words">${this.escapeHtml(message)}</p>
                </div>
                <button onclick="this.closest('div[class*=transform]').remove()" 
                        class="flex-shrink-0 ml-3 text-gray-400 hover:text-gray-600 transition-colors">
                    <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                        <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
                    </svg>
                </button>
            </div>
        `;
        
        this.container.appendChild(notification);
        
        // Slide in
        requestAnimationFrame(() => {
            notification.classList.remove('translate-x-full');
            notification.classList.add('translate-x-0');
        });
        
        // Auto-remove after duration
        if (duration > 0) {
            setTimeout(() => {
                this.remove(notification);
            }, duration);
        }
        
        return notification;
    },
    
    /**
     * Remove a notification with animation
     */
    remove(notification) {
        if (!notification || !notification.parentElement) return;
        
        notification.classList.add('translate-x-full', 'opacity-0');
        setTimeout(() => {
            if (notification.parentElement) {
                notification.remove();
            }
        }, 300);
    },
    
    /**
     * Shorthand methods
     */
    success(message, duration = 5000) {
        return this.show(message, 'success', duration);
    },
    
    error(message, duration = 7000) {
        return this.show(message, 'error', duration);
    },
    
    warning(message, duration = 6000) {
        return this.show(message, 'warning', duration);
    },
    
    info(message, duration = 5000) {
        return this.show(message, 'info', duration);
    },
    
    /**
     * Show a loading notification that must be manually dismissed
     */
    loading(message = 'Đang xử lý...') {
        return this.show(message + ' ⏳', 'info', 0);
    },
    
    /**
     * Clear all notifications
     */
    clear() {
        if (this.container) {
            this.container.innerHTML = '';
        }
    },
    
    /**
     * Escape HTML to prevent XSS
     */
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
};

// Make available globally
window.Notifications = Notifications;
