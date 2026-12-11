<p align="center">
  <a href="https://rclaye.github.io/">
    <img src="assets/repo-banner.svg" alt="Richard Claye — Senior Cloud & Platform Engineer" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://rclaye.github.io/"><strong>Live Portfolio (rclaye.github.io)</strong></a> ·
  <a href="https://rclaye.github.io/clixx.html"><strong>Clixx Platform Case Study</strong></a> ·
  <a href="https://rclaye.github.io/docs/clixx/"><strong>Platform Docs & ADRs</strong></a> ·
  <a href="https://rclaye.github.io/writing/ecs-vs-kubernetes.html"><strong>ECS vs. Kubernetes Article</strong></a> ·
  <a href="https://www.linkedin.com/in/richard-claye-293477445"><strong>LinkedIn</strong></a>
</p>

---

## Featured Engineering Case Studies

| # | Project | Focus & Stack | Case Study | Repository |
| :- | :--- | :--- | :--- | :--- |
| **01** | **Clixx Platform Evolution** | Three-generation AWS platform evolution (EC2 → ECS → Kubernetes) with S3 state isolation, Jenkins governance gates, and rehearsed RDS snapshot recovery | [Case Study](https://rclaye.github.io/clixx.html) · [Docs](https://rclaye.github.io/docs/clixx/) | [`CliXX_k8_Pipeline`](https://github.com/Rclaye/CliXX_k8_Pipeline) |
| **02** | **Kubernetes on AWS Pipeline** | Self-managed `kubeadm` cluster on EC2, Kustomize overlays (`dev`/`staging`/`prod`), HPA (`3→20`), and `kube-prometheus-stack` observability | [Case Study](https://rclaye.github.io/kubernetes.html) | [`CliXX_k8_Pipeline`](https://github.com/Rclaye/CliXX_k8_Pipeline) |
| **03** | **Clixx on Amazon ECS** | Packer-baked ECS host AMI (`clixx-ami-N`), Terraform multi-account deployment, EC2 capacity provider, and NLB | [Case Study](https://rclaye.github.io/ecs.html) | [`CLIXX_ECS_PIPELINE`](https://github.com/Rclaye/CLIXX_ECS_PIPELINE) |
| **04** | **Golden AMI Pipeline** | Packer image build, cross-account AMI/snapshot sharing, Terraform validation stack, and Amazon Inspector vulnerability assessment | [Case Study](https://rclaye.github.io/golden-ami.html) | [`CLIXX-AMI-BUILD`](https://github.com/Rclaye/CLIXX-AMI-BUILD) |
| **05** | **Container Image Pipeline** | SonarQube quality gate, Docker build, Ansible-restored test RDS validation, and approval-gated push to Amazon ECR | [Case Study](https://rclaye.github.io/image-pipeline.html) | *Private* |
| **06** | **Multi-AZ Network Architecture** | Reusable 12-subnet, 6-tier Terraform VPC with per-AZ NAT gateways and fault-isolated private routing | [Case Study](https://rclaye.github.io/networking.html) | [`instances/vpc.tf`](https://github.com/Rclaye/CLIXX_ECS_PIPELINE/blob/main/instances/vpc.tf) |
| **07** | **Sorted Vintage AIOps Platform** *(WIP)* | Five-service marketplace on Kubernetes reconciled via Argo CD & Kyverno, instrumented with OpenTelemetry/Prometheus/Loki/Tempo against a labeled Failure Lab | *In Progress* | [`sorted-vintage-infra`](https://github.com/Rclaye/sorted-vintage-infra) |

---

## Engineering Write-Ups

- **[ECS or Kubernetes? What running the same app on both taught me](https://rclaye.github.io/writing/ecs-vs-kubernetes.html)** — Holding the container image, RDS snapshot, 12-subnet VPC, and Jenkins pipeline constant across Amazon ECS and a self-built `kubeadm` cluster to measure what changes in operational ownership, lines of code, and failure modes.

---

## Local Development

Zero build step — static HTML, CSS (`styles.css`), and vanilla JS (`site.js`):

```bash
python3 -m http.server 8124
# Open http://localhost:8124
```

