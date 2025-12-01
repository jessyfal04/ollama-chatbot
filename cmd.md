# Pull and Run the docker image
docker pull ollama/ollama
docker run -d --name ollama -p 11434:11434 ollama/ollama

# Check available models and install llama3.3
curl http://localhost:11434/v1/models
curl -X POST -H "Content-Type: application/json" -d '{"model":"llama3.2:1b"}' http://localhost:11434/api/pull
curl -X DELETE -H "Content-Type: application/json" -d '{"model":"llama3.2"}' http://localhost:11434/api/delete

# It's on https://ollama.jessyfal04.dev/
