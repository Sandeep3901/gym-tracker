**🏋️‍♂️ GymTracker: Cloud-Native Occupancy Monitor**


<img width="666" height="777" alt="image" src="https://github.com/user-attachments/assets/c6ecafe3-2c65-4f17-9df9-bae515c1fc47" />




A full-stack, real-time gym occupancy tracking application deployed on a production-ready Amazon EKS (Kubernetes) cluster using Infrastructure as Code (Terraform) and GitOps-style deployment (Helm).

**🚀 The Mission**

The goal of this project was to move beyond "it works on my machine" and build a scalable, resilient infrastructure in the cloud that can handle real-time traffic from anywhere.

**🛠 Tech Stack & Architecture**

**1. Backend & Frontend**

Python (Flask): Chosen for its lightweight footprint and ease of handling real-time REST API requests.

HTML5/JavaScript: Provides a clean, responsive UI for users to view and log gym capacity updates instantly.

**2. Infrastructure as Code (IaC)**

Terraform: We use Terraform to manage AWS resources (VPC, EKS, ECR). This ensures that our infrastructure is version-controlled, repeatable, and avoids "Configuration Drift" by keeping the code as the single source of truth.

AWS EKS (Elastic Kubernetes Service): Provides a managed Kubernetes control plane (v1.31), removing the complexity of manual cluster management while offering high availability.

**3. Containerization & Registry**

Docker: Packages the Flask app into an immutable image, ensuring it runs exactly the same in production as it did during local testing.

Amazon ECR (Elastic Container Registry): A secure, private repository for our Docker images. It integrates natively with EKS for seamless image pulling.

**4. Orchestration & Networking**

Helm: Acts as the "package manager" for Kubernetes. It allows us to define, install, and upgrade the entire GymTracker application with a single command.

AWS Load Balancer: Automatically created by the Kubernetes Service to expose the app to the public internet via a single URL.

**🏗 Deployment Workflow**

**Infrastructure Provisioning:**

Initialize and apply Terraform configurations to build the EKS cluster and ECR repository.

Enable cluster_creator_admin_permissions and cluster_endpoint_public_access for remote management from a local terminal.

**Container Build:**

Build the Docker image and tag it for the specific ECR repository URI.

Authenticate the local Docker client to AWS ECR and push the image.

**Kubernetes Deployment:**

Update local kubeconfig to connect to the AWS cluster.

Deploy the Helm chart, which creates the Deployment (2 replicas for high availability) and the LoadBalancer Service.



