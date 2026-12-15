FROM node:24-slim
WORKDIR /app
ENV NODE_ENV=production HOST=0.0.0.0 PORT=8080 DB_PATH=/data/app.db
# No npm dependencies, so nothing to install. The pages are committed (npm run build keeps them current).
COPY package.json server.js ./
COPY server ./server
COPY index.html login.html register.html account.html ./
COPY css ./css
COPY js ./js
COPY topics ./topics
EXPOSE 8080
CMD ["node", "--disable-warning=ExperimentalWarning", "server.js"]
