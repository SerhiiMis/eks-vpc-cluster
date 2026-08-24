# GitOps Deployment with Argo CD and Terraform on AWS EKS

Цей проєкт реалізує автоматизоване розгортання Argo CD в AWS EKS за допомогою Terraform (Helm-провайдер) та налаштування GitOps-пайплайну за допомогою Argo CD `ApplicationSet`.

## Репозиторій маніфестів GitOps

- **GitOps Repository:** [https://github.com/SerhiiMis/goit-argo](https://github.com/SerhiiMis/goit-argo)

---

## Структура проєкту

```text
eks-vpc-cluster/
├── vpc/                    # Terraform конфігурація AWS VPC
├── eks/                    # Terraform конфігурація EKS Cluster та Node Groups
├── terraform/
│   └── argocd/
│       ├── main.tf         # Helm release Argo CD та ApplicationSet
│       ├── variables.tf
│       ├── provider.tf
│       ├── outputs.tf
│       ├── terraform.tf
│       ├── backend.tf
│       └── values/
│           └── argocd-values.yaml
├── screenshots/
│   ├── argocd_pods.png
│   ├── argocd_applications.png
│   ├── argocd_ui.png
│   └── nginx_browser.png
└── README.md
```

## Інструкція запуску

### 1. Розгортання Argo CD через Terraform

```bash
cd terraform/argocd
terraform init
terraform apply -auto-approve
```

### 2. Перевірка статусу Pod-ів Argo CD

```bash
kubectl get pods -n infra-tools
```

### 3. Доступ до Argo CD UI

#### 1. Отримання пароля адміністратора admin:

```bash
kubectl -n infra-tools get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d
```

#### 2. Прокидання порту сервісу:

```bash
kubectl port-forward svc/argo-cd-argocd-server -n infra-tools 8080:443
```

#### 3. Вхід: https://localhost:8080 (User: admin).

### 4. Перевірка GitOps-деплою (ApplicationSet та demo-nginx)

```bash
# Перевірка згенерованих Applications
kubectl get applications -n infra-tools

# Перевірка ресурсів у namespace application
kubectl get deploy,pods -n application
```

### 5. Перевірка роботи демо-застосунку

```bash
kubectl -n application port-forward deployment/demo-nginx 8081:80
```

## Відкрийте http://localhost:8081 у браузері для перегляду сторінки Nginx.

## Підтвердження працездатності (Скріншоти)

### 1. Pod-и Argo CD у namespace infra-tools

![Pods](screenshots/argocd_pods.png)

### 2. Згенеровані Argo CD Applications та поди demo-nginx

![Applications](screenshots/argocd_applications.png)

### 3. Вебінтерфейс Argo CD UI (Статус Synced / Healthy)

![UI](screenshots/argocd_ui.png)

### 4. Демо-застосунок Nginx, відкритий через port-forward (localhost:8081)

![Nginx](screenshots/nginx_browser.png)

Видалення інфраструктури (Cleanup)
Для уникнення зайвих витрат в AWS видаляйте інфраструктуру у зворотному порядку:

```bash
# 1. Видалення Argo CD
cd terraform/argocd
terraform destroy -auto-approve

# 2. Видалення EKS
cd ../../eks
terraform destroy -auto-approve

# 3. Видалення VPC
cd ../vpc
terraform destroy -auto-approve
```
