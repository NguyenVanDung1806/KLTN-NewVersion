/**
 * Frontend Configuration
 * Configure backend API URL based on environment
 */

const config = {
    // Backend API URL
    API_URL: window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
        ? 'http://localhost:8000'  // Development
        : 'http://backend:8000',    // Production (Docker)
    
    // API endpoints
    endpoints: {
        diagnose: '/api/v1/diagnose',
        chat: '/api/v1/chat',
        chatSuggestions: '/api/v1/chat/suggestions',
        weather: '/api/v1/forecast',
        weatherCities: '/api/v1/cities',
        diseases: '/api/v1/diseases',
        health: '/health'
    },
    
    // Get full API URL
    getApiUrl: function(endpoint) {
        return this.API_URL + endpoint;
    }
};

// Make config globally available
window.APP_CONFIG = config;
