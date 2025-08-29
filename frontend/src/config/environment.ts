/**
 * Environment Configuration for React Blog Application
 * 
 * This module provides utilities for managing environment variables
 * and configuration settings in the React frontend.
 */

export interface EnvironmentConfig {
  // API Configuration
  apiUrl: string;
  apiTimeout: number;
  
  // Application Settings
  environment: 'development' | 'staging' | 'production';
  debug: boolean;
  
  // Third-party Services
  tinymceApiKey: string;
  googleAnalyticsId?: string;
  sentryDsn?: string;
  
  // Feature Flags
  enableAnalytics: boolean;
  enableErrorTracking: boolean;
  enableServiceWorker: boolean;
  
  // UI Settings
  defaultTheme: 'light' | 'dark' | 'auto';
  enableDarkMode: boolean;
  
  // Performance Settings
  enableLazyLoading: boolean;
  imageOptimization: boolean;
  
  // Development Settings
  enableDevTools: boolean;
  enableHotReload: boolean;
}

/**
 * Get environment variable with fallback
 * In React, only variables prefixed with REACT_APP_ are available
 */
function getEnvVar(key: string, defaultValue: string = ''): string {
  // Access environment variables through window object for React
  const env = (window as any)?.env || {};
  
  // For build-time environment variables, they are injected by Create React App
  // We'll use a fallback approach that works in both development and production
  if (env[key]) {
    return env[key];
  }
  
  // Fallback to checking if the variable was injected at build time
  // This is a workaround for TypeScript in React environments
  const globalEnv = (globalThis as any)?.process?.env || {};
  return globalEnv[key] || defaultValue;
}

/**
 * Get boolean environment variable
 */
function getBooleanEnvVar(key: string, defaultValue: boolean = false): boolean {
  const value = getEnvVar(key);
  if (!value) return defaultValue;
  return value.toLowerCase() === 'true' || value === '1';
}

/**
 * Get numeric environment variable
 */
function getNumericEnvVar(key: string, defaultValue: number = 0): number {
  const value = getEnvVar(key);
  if (!value) return defaultValue;
  const parsed = parseInt(value, 10);
  return isNaN(parsed) ? defaultValue : parsed;
}

/**
 * Determine the current environment
 */
function getCurrentEnvironment(): 'development' | 'staging' | 'production' {
  const nodeEnv = getEnvVar('NODE_ENV');
  const customEnv = getEnvVar('REACT_APP_ENVIRONMENT');
  
  if (customEnv === 'staging') return 'staging';
  if (customEnv === 'production' || nodeEnv === 'production') return 'production';
  return 'development';
}

/**
 * Validate required environment variables
 */
function validateEnvironment(): void {
  const requiredVars = [
    'REACT_APP_API_URL'
  ];
  
  const missing = requiredVars.filter(varName => !getEnvVar(varName));
  
  if (missing.length > 0) {
    console.error('Missing required environment variables:', missing);
    if (getCurrentEnvironment() === 'production') {
      throw new Error(`Missing required environment variables: ${missing.join(', ')}`);
    }
  }
}

/**
 * Create environment configuration object
 */
function createEnvironmentConfig(): EnvironmentConfig {
  const environment = getCurrentEnvironment();
  const isDevelopment = environment === 'development';
  const isProduction = environment === 'production';
  
  return {
    // API Configuration
    apiUrl: getEnvVar('REACT_APP_API_URL', 'http://localhost:8000/api'),
    apiTimeout: getNumericEnvVar('REACT_APP_API_TIMEOUT', 10000),
    
    // Application Settings
    environment,
    debug: getBooleanEnvVar('REACT_APP_DEBUG', isDevelopment),
    
    // Third-party Services
    tinymceApiKey: getEnvVar('REACT_APP_TINYMCE_API_KEY', 'no-api-key'),
    googleAnalyticsId: getEnvVar('REACT_APP_GOOGLE_ANALYTICS_ID'),
    sentryDsn: getEnvVar('REACT_APP_SENTRY_DSN'),
    
    // Feature Flags
    enableAnalytics: getBooleanEnvVar('REACT_APP_ENABLE_ANALYTICS', isProduction),
    enableErrorTracking: getBooleanEnvVar('REACT_APP_ENABLE_ERROR_TRACKING', isProduction),
    enableServiceWorker: getBooleanEnvVar('REACT_APP_ENABLE_SERVICE_WORKER', isProduction),
    
    // UI Settings
    defaultTheme: (getEnvVar('REACT_APP_DEFAULT_THEME', 'auto') as 'light' | 'dark' | 'auto'),
    enableDarkMode: getBooleanEnvVar('REACT_APP_ENABLE_DARK_MODE', true),
    
    // Performance Settings
    enableLazyLoading: getBooleanEnvVar('REACT_APP_ENABLE_LAZY_LOADING', true),
    imageOptimization: getBooleanEnvVar('REACT_APP_IMAGE_OPTIMIZATION', true),
    
    // Development Settings
    enableDevTools: getBooleanEnvVar('REACT_APP_ENABLE_DEV_TOOLS', isDevelopment),
    enableHotReload: getBooleanEnvVar('REACT_APP_ENABLE_HOT_RELOAD', isDevelopment),
  };
}

// Validate environment on module load
validateEnvironment();

// Export the configuration object
export const config: EnvironmentConfig = createEnvironmentConfig();

// Export utility functions
export {
  getEnvVar,
  getBooleanEnvVar,
  getNumericEnvVar,
  getCurrentEnvironment,
  validateEnvironment
};

// Development helpers
if (config.debug) {
  console.group('🔧 Environment Configuration');
  console.log('Environment:', config.environment);
  console.log('API URL:', config.apiUrl);
  console.log('Debug Mode:', config.debug);
  console.log('TinyMCE API Key:', config.tinymceApiKey ? '✅ Set' : '❌ Missing');
  console.log('Google Analytics:', config.googleAnalyticsId ? '✅ Set' : '❌ Not configured');
  console.log('Sentry DSN:', config.sentryDsn ? '✅ Set' : '❌ Not configured');
  console.groupEnd();
}

// Type guard for environment checks
export const isDevelopment = config.environment === 'development';
export const isStaging = config.environment === 'staging';
export const isProduction = config.environment === 'production';

// Default export
export default config;