# ===================================================================
# Multi-stage Dockerfile - IAgentek Talent Matcher Frontend
# ===================================================================

# --------------- Stage 1: Build ---------------
FROM node:20-alpine AS build

LABEL maintainer="IAgentek <devops@iagentek.com.mx>"
LABEL description="IAgentek Talent Matcher - Frontend"
LABEL version="1.0.0"

WORKDIR /app

# Copy package files first for layer caching
COPY package.json ./
COPY package-lock.json* ./

# Install dependencies
RUN if [ -f package-lock.json ]; then npm ci; else npm install; fi

# Copy source code
COPY . .

# Build for production
RUN npx ng build --configuration production

# --------------- Stage 2: Serve with Nginx ---------------
FROM nginx:alpine AS runtime

LABEL maintainer="IAgentek <devops@iagentek.com.mx>"
LABEL description="IAgentek Talent Matcher - Frontend"
LABEL version="1.0.0"

# Remove default nginx config
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom nginx config for SPA routing
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy built assets from build stage
# Angular 19 with application builder outputs to dist/<project>/browser
COPY --from=build /app/dist/frontend/browser /usr/share/nginx/html

# Expose port 80
EXPOSE 80

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD wget -qO- http://localhost:80/ || exit 1

# Nginx runs as non-root by default in nginx:alpine
CMD ["nginx", "-g", "daemon off;"]
