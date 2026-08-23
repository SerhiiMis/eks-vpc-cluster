data "terraform_remote_state" "vpc" {
  backend = "s3"
  config = {
    bucket  = var.s3_bucket
    key     = "vpc/terraform.tfstate"
    region  = var.aws_region
    profile = var.aws_profile
  }
}