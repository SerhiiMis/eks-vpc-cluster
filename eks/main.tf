module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 20.0"

  cluster_name    = var.cluster_name
  cluster_version = var.cluster_version

  cluster_endpoint_public_access = true

  vpc_id                   = data.terraform_remote_state.vpc.outputs.vpc_id
  subnet_ids               = data.terraform_remote_state.vpc.outputs.private_subnets
  control_plane_subnet_ids = data.terraform_remote_state.vpc.outputs.private_subnets

  # Gives current IAM identity administrator permissions in EKS
  enable_cluster_creator_admin_permissions = true

  eks_managed_node_groups = {
    # General CPU workloads
    cpu-nodes = {
      name           = "cpu-node-group"
      instance_types = ["t3.medium"]

      min_size     = 1
      max_size     = 3
      desired_size = 2

      labels = {
        role = "cpu-worker"
      }
    }

    # GPU / Workload Isolation nodes (t3.large/medium used for cost-effective simulation)
    gpu-nodes = {
      name           = "gpu-node-group"
      instance_types = ["t3.large"]

      min_size     = 1
      max_size     = 2
      desired_size = 1

      labels = {
        role         = "gpu-worker"
        workloadType = "heavy-inference"
      }

      taints = {
        dedicated = {
          key    = "workload"
          value  = "gpu"
          effect = "NO_SCHEDULE"
        }
      }
    }
  }

  tags = {
    Environment = "mlops-dev"
    ManagedBy   = "Terraform"
  }
}