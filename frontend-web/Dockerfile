# ============================
# Stage 1 — Build React App
# ============================
FROM node:18-alpine AS build

WORKDIR /app

# Install dependencies
COPY package.json ./
RUN npm install --production=false

# Copy source
COPY src ./src
COPY public ./public

# Build optimized production bundle
RUN npm run build


# ============================
# Stage 2 — Serve with Nginx
# ============================
FROM nginx:1.25-alpine

# Remove default nginx config
RUN rm /etc/nginx/conf.d/default.conf

# Custom nginx config for SPA + low bandwidth
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy React build
COPY --from=build /app/build /usr/share/nginx/html

# Enable gzip + caching (handled in nginx.conf)
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
