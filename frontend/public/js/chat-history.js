/**
 * Chat History Management
 * Handles conversation loading, switching, and management
 */

const ChatHistory = {
    /**
     * Load all conversations for the current user
     * @returns {Promise<Array>} Array of conversations
     */
    async loadConversations() {
        try {
            const response = await Auth.fetch('/api/v1/conversations', {
                method: 'GET'
            });
            
            if (!response.ok) {
                throw new Error('Failed to load conversations');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Error loading conversations:', error);
            return [];
        }
    },

    /**
     * Load a specific conversation with all messages
     * @param {number} conversationId - The conversation ID
     * @returns {Promise<Object>} Conversation with messages
     */
    async loadConversation(conversationId) {
        try {
            const response = await Auth.fetch(`/api/v1/conversations/${conversationId}`, {
                method: 'GET'
            });
            
            if (!response.ok) {
                throw new Error('Failed to load conversation');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Error loading conversation:', error);
            return null;
        }
    },

    /**
     * Create a new conversation
     * @param {string} title - Conversation title
     * @param {string} description - Optional description
     * @returns {Promise<Object>} Created conversation
     */
    async createConversation(title, description = '') {
        try {
            const response = await Auth.fetch('/api/v1/conversations', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    title: title,
                    description: description
                })
            });
            
            if (!response.ok) {
                throw new Error('Failed to create conversation');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Error creating conversation:', error);
            return null;
        }
    },

    /**
     * Update conversation title or description
     * @param {number} conversationId - The conversation ID
     * @param {Object} updates - Object with title and/or description
     * @returns {Promise<Object>} Updated conversation
     */
    async updateConversation(conversationId, updates) {
        try {
            const response = await Auth.fetch(`/api/v1/conversations/${conversationId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(updates)
            });
            
            if (!response.ok) {
                throw new Error('Failed to update conversation');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Error updating conversation:', error);
            return null;
        }
    },

    /**
     * Delete a conversation
     * @param {number} conversationId - The conversation ID
     * @returns {Promise<boolean>} Success status
     */
    async deleteConversation(conversationId) {
        try {
            const response = await Auth.fetch(`/api/v1/conversations/${conversationId}`, {
                method: 'DELETE'
            });
            
            return response.ok;
        } catch (error) {
            console.error('Error deleting conversation:', error);
            return false;
        }
    },

    /**
     * Format date for display
     * @param {string} dateString - ISO date string
     * @returns {string} Formatted date
     */
    formatDate(dateString) {
        const date = new Date(dateString);
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMs / 3600000);
        const diffDays = Math.floor(diffMs / 86400000);

        if (diffMins < 1) return 'Vừa xong';
        if (diffMins < 60) return `${diffMins} phút trước`;
        if (diffHours < 24) return `${diffHours} giờ trước`;
        if (diffDays < 7) return `${diffDays} ngày trước`;
        
        return date.toLocaleDateString('vi-VN', {
            day: '2-digit',
            month: '2-digit',
            year: 'numeric'
        });
    },

    /**
     * Generate a title from first message content
     * @param {string} content - Message content
     * @returns {string} Generated title
     */
    generateTitle(content) {
        // Take first 50 characters and add ellipsis if longer
        const maxLength = 50;
        if (content.length <= maxLength) {
            return content;
        }
        return content.substring(0, maxLength).trim() + '...';
    }
};

// Make available globally
window.ChatHistory = ChatHistory;
