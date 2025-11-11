/**
 * Keyboard Shortcuts
 * Enhance UX with keyboard navigation
 */

const KeyboardShortcuts = {
    shortcuts: {},
    enabled: true,
    
    /**
     * Initialize keyboard shortcuts
     */
    init() {
        document.addEventListener('keydown', (e) => {
            if (!this.enabled) return;
            
            // Don't trigger shortcuts when typing in inputs
            if (e.target.tagName === 'INPUT' || 
                e.target.tagName === 'TEXTAREA' || 
                e.target.isContentEditable) {
                
                // Except for Escape key
                if (e.key !== 'Escape') return;
            }
            
            const key = this.getKeyString(e);
            const handler = this.shortcuts[key];
            
            if (handler) {
                e.preventDefault();
                handler(e);
            }
        });
        
        console.log('⌨️ Keyboard shortcuts initialized');
    },
    
    /**
     * Get normalized key string from event
     */
    getKeyString(e) {
        const parts = [];
        if (e.ctrlKey || e.metaKey) parts.push('Ctrl');
        if (e.altKey) parts.push('Alt');
        if (e.shiftKey) parts.push('Shift');
        
        // Normalize key name
        let key = e.key;
        if (key === ' ') key = 'Space';
        if (key.length === 1) key = key.toUpperCase();
        
        parts.push(key);
        return parts.join('+');
    },
    
    /**
     * Register a keyboard shortcut
     * @param {string} keys - e.g., "Ctrl+N", "Escape", "/"
     * @param {Function} handler - Callback function
     */
    register(keys, handler) {
        this.shortcuts[keys] = handler;
    },
    
    /**
     * Unregister a keyboard shortcut
     */
    unregister(keys) {
        delete this.shortcuts[keys];
    },
    
    /**
     * Enable keyboard shortcuts
     */
    enable() {
        this.enabled = true;
    },
    
    /**
     * Disable keyboard shortcuts
     */
    disable() {
        this.enabled = false;
    },
    
    /**
     * Get list of registered shortcuts
     */
    list() {
        return Object.keys(this.shortcuts);
    }
};

// Common shortcuts helper
const ChatbotShortcuts = {
    /**
     * Initialize chatbot-specific shortcuts
     */
    init(chatComponent) {
        if (!chatComponent) return;
        
        // Ctrl/Cmd + N: New conversation
        KeyboardShortcuts.register('Ctrl+N', () => {
            if (typeof chatComponent.createNewConversation === 'function') {
                chatComponent.createNewConversation();
                Notifications.info('Cuộc trò chuyện mới');
            }
        });
        
        // Ctrl/Cmd + K: Focus search/input
        KeyboardShortcuts.register('Ctrl+K', () => {
            const input = document.querySelector('input[type="text"]');
            if (input) {
                input.focus();
                input.select();
            }
        });
        
        // Escape: Clear input or close modals
        KeyboardShortcuts.register('Escape', () => {
            const input = document.querySelector('input[type="text"]');
            if (input && input === document.activeElement) {
                input.value = '';
                input.blur();
            }
            
            // Close user menu if open
            if (chatComponent.userMenuOpen) {
                chatComponent.userMenuOpen = false;
            }
        });
        
        // / : Focus input (like Slack/Discord)
        KeyboardShortcuts.register('/', () => {
            const input = document.querySelector('input[type="text"]');
            if (input && input !== document.activeElement) {
                input.focus();
            }
        });
        
        // Ctrl/Cmd + B: Toggle sidebar
        KeyboardShortcuts.register('Ctrl+B', () => {
            if (chatComponent.isAuthenticated) {
                chatComponent.showSidebar = !chatComponent.showSidebar;
                Notifications.info(
                    chatComponent.showSidebar ? 'Hiện thanh bên' : 'Ẩn thanh bên',
                    2000
                );
            }
        });
        
        console.log('⌨️ Chatbot shortcuts registered');
    },
    
    /**
     * Show shortcuts help
     */
    showHelp() {
        const shortcuts = [
            { keys: 'Ctrl + N', desc: 'Tạo cuộc trò chuyện mới' },
            { keys: 'Ctrl + K', desc: 'Focus vào ô nhập tin nhắn' },
            { keys: 'Ctrl + B', desc: 'Ẩn/hiện thanh bên' },
            { keys: '/', desc: 'Focus vào ô nhập' },
            { keys: 'Escape', desc: 'Xóa nội dung hoặc đóng menu' },
            { keys: 'Enter', desc: 'Gửi tin nhắn' }
        ];
        
        const helpText = shortcuts
            .map(s => `${s.keys}: ${s.desc}`)
            .join('\n');
        
        alert('⌨️ Phím tắt:\n\n' + helpText);
    }
};

// Make available globally
window.KeyboardShortcuts = KeyboardShortcuts;
window.ChatbotShortcuts = ChatbotShortcuts;

// Auto-initialize
KeyboardShortcuts.init();
