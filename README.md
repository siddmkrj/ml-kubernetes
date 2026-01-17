# README

##  Point Docker to Minikube

```bash
eval $(minikube docker-env)
```

## Build image and re-deploy (always bump tag)

```bash
docker build -t ml-api:2.4 -f docker/Dockerfile .
kubectl apply -f k8s/deployment.yaml
```

## Port-forward

```bash
kubectl port-forward service/ml-api-service 7060:8001
```

## Test

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"text":"Capital of India is <mask>."}' \
  http://127.0.0.1:7060/fill-mask | jq
```

