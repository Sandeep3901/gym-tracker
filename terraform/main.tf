terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Create the ECR Repository for the Docker Images
resource "aws_ecr_repository" "gym_tracker_repo" {
  name                 = "gym-tracker"
  image_tag_mutability = "MUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }
}

# Provision a basic EKS Cluster (using the official AWS module)
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 20.0" 

  cluster_name    = "gym-tracker-cluster"
  
  # --- CHANGE THIS TO 1.31 ---
  cluster_version = "1.31" 

  # --- ENSURE THESE PERMISSIONS ARE ENABLED ---
  enable_cluster_creator_admin_permissions = true

  cluster_endpoint_public_access  = true
  cluster_endpoint_private_access = true
  cluster_endpoint_public_access_cidrs = ["0.0.0.0/0"]

  vpc_id                   = "vpc-0f6ef57270aa726e1" 
  subnet_ids               = ["subnet-0325863d23489d960", "subnet-0e11a506230d10ca5"] 
  
  eks_managed_node_groups = {
    default = {
      min_size     = 1
      max_size     = 2
      desired_size = 1
      instance_types = ["t3.medium"]
      iam_role_additional_policies = {
      AmazonEC2ContainerRegistryReadOnly = "arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly"
    }
    }
  }
}