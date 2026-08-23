# AWS VPC and EKS Infrastructure with Terraform

Цей репозиторій містить модульну інфраструктуру для розгортання мережі (VPC) та Kubernetes-кластера (EKS) в AWS з використанням окремих конфігурацій та `terraform_remote_state`.

## Структура проєкту

```text
eks-vpc-cluster/
├── vpc/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── terraform.tf
│   └── backend.tf
├── eks/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── terraform.tf
│   ├── backend.tf
│   └── data.tf
└── README.md
```

## Архітектурні особливості та Node Groups

### 1. Мережева ізоляція (VPC):

- Використано офіційний модуль terraform-aws-modules/vpc/aws.

- Публічні підмережі містять Internet Gateway та NAT Gateway.

- Приватні підмережі призначені для EKS Control Plane та Worker Nodes.

- Стан мережі експортується у віддалений S3 backend (vpc/terraform.tfstate).

### 2. Кластер EKS та Node Groups:

- Використано офіційний модуль terraform-aws-modules/eks/aws (v20+).

- Отримання ID підмереж та VPC реалізовано через data.terraform_remote_state.vpc.

- cpu-nodes (t3.medium): робоча група для загальносистемних компонентів та CPU-навантажень.

- gpu-nodes (t3.large): виділена група для ML-workload ізоляції з taint workload=gpu:NoSchedule (у навчальному середовищі використано тип t3.large для мінімізації витрат замість дорогих GPU-інстансів g4dn).

## Інструкція з розгортання

### 1. Розгортання VPC

```bash
cd vpc
terraform init
terraform apply -auto-approve
```

### 2. Розгортання EKS Cluster

```bash
cd ../eks
terraform init
terraform apply -auto-approve
```

### 3. Підключення та перевірка через kubectl

```bash
aws eks --region eu-central-1 update-kubeconfig --name mlops-eks-cluster
kubectl get nodes -o wide
Підтвердження працездатності (Скріншоти)
```

## Підтвердження працездатності (Скріншоти)

### 1. Успішне створення VPC та експорт Outputs

![VPC](screenshots/vpc_applied.png)

### 2. Успішне створення EKS Кластера

![EKS](screenshots/eks-vpc-cluster.png)

### 3. Перевірка доступності Worker Nodes у статусі Ready

![Nodes](screenshots/kubectl_nodes.png)

Видалення інфраструктури (Cleanup)
Увага: Для коректного очищення ресурсів порядок видалення має бути строго зворотним: спочатку видаляється EKS, потім VPC.

## 1. Видалення EKS

```bash
cd eks
terraform destroy -auto-approve
```

## 2. Видалення VPC

```bash
cd ../vpc
terraform destroy -auto-approve
```
