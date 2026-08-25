terraform {
  backend "s3" {
    key = "argocd/terraform.tfstate"
  }
}