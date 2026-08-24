variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "eu-central-1"
}

variable "cluster_name" {
  description = "Name of the existing EKS cluster"
  type        = string
  default     = "mlops-eks-cluster"
}

variable "argocd_namespace" {
  description = "Namespace to install Argo CD"
  type        = string
  default     = "infra-tools"
}

variable "gitops_repo_url" {
  description = "Git repository URL with Kubernetes manifests"
  type        = string
  default     = "https://github.com/SerhiiMis/goit-argo.git"
}