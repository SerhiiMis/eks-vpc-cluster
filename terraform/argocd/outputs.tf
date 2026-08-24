output "argocd_server_service" {
  description = "Argo CD Server Service name"
  value       = "argo-cd-argocd-server"
}

output "argocd_namespace" {
  description = "Argo CD Namespace"
  value       = var.argocd_namespace
}

output "gitops_repo" {
  description = "GitOps Repository URL"
  value       = var.gitops_repo_url
}