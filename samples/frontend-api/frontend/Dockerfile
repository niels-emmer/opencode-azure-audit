FROM nginx:1.27-alpine

RUN addgroup -S app && adduser -S app -G app
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html /usr/share/nginx/html/index.html

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 CMD wget -qO- http://127.0.0.1:8081/health || exit 1

USER app
EXPOSE 8081
