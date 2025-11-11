/**
 * Authentication utilities for frontend
 * Handles JWT token storage, user state, and API calls
 */

const AUTH_CONFIG = {
    API_URL: 'http://localhost:8000',
    TOKEN_KEY: 'nongtri_token',
    USER_KEY: 'nongtri_user'
};

// Token Management
const Auth = {
    /**
     * Save JWT token to localStorage
     */
    saveToken(token) {
        localStorage.setItem(AUTH_CONFIG.TOKEN_KEY, token);
    },

    /**
     * Get JWT token from localStorage
     */
    getToken() {
        return localStorage.getItem(AUTH_CONFIG.TOKEN_KEY);
    },

    /**
     * Remove JWT token from localStorage
     */
    removeToken() {
        localStorage.removeItem(AUTH_CONFIG.TOKEN_KEY);
    },

    /**
     * Save user data to localStorage
     */
    saveUser(user) {
        localStorage.setItem(AUTH_CONFIG.USER_KEY, JSON.stringify(user));
    },

    /**
     * Get user data from localStorage
     */
    getUser() {
        const userData = localStorage.getItem(AUTH_CONFIG.USER_KEY);
        return userData ? JSON.parse(userData) : null;
    },

    /**
     * Remove user data from localStorage
     */
    removeUser() {
        localStorage.removeItem(AUTH_CONFIG.USER_KEY);
    },

    /**
     * Check if user is authenticated
     */
    isAuthenticated() {
        return !!this.getToken();
    },

    /**
     * Get authorization header for API requests
     */
    getAuthHeader() {
        const token = this.getToken();
        return token ? { 'Authorization': `Bearer ${token}` } : {};
    },

    /**
     * Register new user
     */
    async register(email, username, password, fullName = null, phone = null) {
        try {
            const response = await fetch(`${AUTH_CONFIG.API_URL}/api/v1/auth/register`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    email,
                    username,
                    password,
                    full_name: fullName,
                    phone
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || 'Registration failed');
            }

            // Save token and user data
            this.saveToken(data.access_token);
            this.saveUser(data.user);

            return { success: true, user: data.user };

        } catch (error) {
            return { success: false, error: error.message };
        }
    },

    /**
     * Login user
     */
    async login(email, password) {
        try {
            const response = await fetch(`${AUTH_CONFIG.API_URL}/api/v1/auth/login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || 'Login failed');
            }

            // Save token and user data
            this.saveToken(data.access_token);
            this.saveUser(data.user);

            return { success: true, user: data.user };

        } catch (error) {
            return { success: false, error: error.message };
        }
    },

    /**
     * Logout user
     */
    logout() {
        this.removeToken();
        this.removeUser();
        window.location.href = '/';
    },

    /**
     * Get current user from API (verify token)
     */
    async getCurrentUser() {
        try {
            const response = await fetch(`${AUTH_CONFIG.API_URL}/api/v1/auth/me`, {
                headers: {
                    ...this.getAuthHeader()
                }
            });

            if (!response.ok) {
                // Token invalid, clear auth data
                this.removeToken();
                this.removeUser();
                return null;
            }

            const user = await response.json();
            this.saveUser(user);
            return user;

        } catch (error) {
            console.error('Error getting current user:', error);
            return null;
        }
    },

    /**
     * Make authenticated API request
     */
    async fetch(url, options = {}) {
        const headers = {
            ...options.headers,
            ...this.getAuthHeader()
        };

        const response = await fetch(url, {
            ...options,
            headers
        });

        // If unauthorized, clear auth and redirect to login
        if (response.status === 401) {
            this.logout();
            window.location.href = '/login';
        }

        return response;
    }
};

// Make Auth available globally
window.Auth = Auth;
