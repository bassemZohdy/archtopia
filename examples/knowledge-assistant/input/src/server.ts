import { createServer } from "node:http";

const server = createServer((request, response) => {
  if (request.method === "POST" && request.url === "/ask") {
    response.writeHead(501).end("Not yet");
    return;
  }
  response.writeHead(404).end();
});

server.listen(8080);
