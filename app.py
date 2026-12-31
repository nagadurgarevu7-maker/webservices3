from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return '# Cloud Computing Matters

A quick, structured reference covering the core concepts, trade-offs, and trends in cloud computing.

## Quick Overview

| Area | Core Focus | Key Examples |
| :--- | :--- | :--- |
| **Models** | Service & deployment layers | IaaS, PaaS, SaaS, Hybrid, Multicloud |
| **Architecture** | Compute, storage, networking | VMs, Kubernetes, VPC, CDN |
| **Reliability** | Scaling & fault tolerance | Autoscaling, Multi-AZ, IaC, CI/CD |
| **Security** | Access, privacy & governance | IAM, MFA, Encryption, Audit logs |
| **FinOps** | Spend control & trade-offs | Right-sizing, Egress fees, Alerts |
| **Trends** | Modern cloud workloads | Vector indexing, RAG, Edge/IoT |

<details open>
<summary><strong>1. Service & Deployment Models</strong></summary>

- **Service models:** IaaS (virtual machines, storage, networks), PaaS (managed runtimes and dev platforms), and SaaS (ready-to-use apps).
- **Deployment models:** Public, private, hybrid, multicloud (to reduce vendor lock-in), and sovereign clouds for national data rules.

</details>

<details>
<summary><strong>2. Core Architecture Building Blocks</strong></summary>

- **Compute & execution:** VMs, containers/Kubernetes, and serverless functions.
- **Storage & data:** Object/block storage, managed databases, caching, and data deduplication/tiering.
- **Networking & traffic:** VPCs, DNS, load balancing, CDNs, and API gateways.
- **Observability:** Metrics, logs, tracing, alerts, and health checks.

</details>

<details>
<summary><strong>3. Scaling, Reliability & Delivery</strong></summary>

- **Elasticity:** Horizontal vs. vertical scaling and autoscaling for traffic spikes.
- **Resilience:** Multi-AZ/multi-region failover, backups, disaster recovery, and SLAs.
- **Automation:** Infrastructure as Code (IaC), CI/CD pipelines, and cloud-native deployments.

</details>

<details>
<summary><strong>4. Security, Privacy & Governance</strong></summary>

- **Identity & access:** IAM, least privilege, MFA, and service accounts.
- **Data protection:** Encryption in transit/at rest, key management, and breach/leak prevention.
- **Compliance:** Residency laws, audit logs, and shared-responsibility boundaries.

</details>

<details>
<summary><strong>5. Cost & Operations (FinOps)</strong></summary>

- **Spend control:** Right-sizing, idle-resource cleanup, commitments/discounts, and anomaly alerts.
- **Hidden costs:** Egress fees, cross-region traffic, snapshot retention, and managed-service overhead.
- **Operational trade-offs:** Network dependency, latency, and team upskilling.

</details>

<details>
<summary><strong>6. High-Impact Use Cases & Trends</strong></summary>

- **AI & analytics:** Vector indexing, RAG pipelines, training/inference clusters, and big-data lakes.
- **Edge & IoT:** Low-latency processing closer to devices and intermittent networks.
- **Sustainability:** Carbon-aware scheduling, hardware utilization, and power efficiency.

</details>
'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
