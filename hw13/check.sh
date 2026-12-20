set -euo pipefail
kind create cluster --name digits-ci --wait 120s
kind load docker-image --name digits-ci digits:local
kubectl create secret generic digits-key --from-literal=API_KEY=ci-only
kubectl apply -f hw10/basic.yaml
kubectl apply -f hw11/resources.yaml
helm lint hw14
helm upgrade --install chart-demo hw14 --wait --timeout 4m
for svc in basic configured chart-demo; do
 kubectl rollout status deployment/"$svc" --timeout=180s
 kubectl port-forward --address 127.0.0.1 svc/"$svc" 18080:80 &
 pid=$!
 trap 'kill "$pid" || true' EXIT
 curl -fsS --retry 12 --retry-connrefused --retry-delay 1 http://127.0.0.1:18080/health
 python hw13/probe.py "$svc"
 kill "$pid"
 wait "$pid" || true
 trap - EXIT
done
kubectl get deployments,svc,pvc
