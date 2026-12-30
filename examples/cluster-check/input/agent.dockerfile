FROM node:latest
WORKDIR /app
COPY . .
RUN npm install && apt-get update && apt-get install -y curl ssh vim
CMD ["node", "agent.js"]
