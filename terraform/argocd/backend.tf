terraform {
  backend "s3" {
    bucket  = "mlops-tfstate-967121792121"
    key     = "argocd/terraform.tfstate"
    region  = "eu-central-1"
  }
}