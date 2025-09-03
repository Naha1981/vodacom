# Use nginx for serving static files
FROM nginx:alpine

# Create app directory
WORKDIR /usr/share/nginx/html

# Remove default nginx files
RUN rm -rf ./*

# Copy the HTML dashboard
COPY . .

# Create nginx config for proper CORS and backend proxying
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose port 80
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]