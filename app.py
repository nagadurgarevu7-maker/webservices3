
from flask import Flask

app = Flask(__name__)

PAGE_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Cloud Computing Matters</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 820px; margin: 2rem auto; padding: 0 1rem; line-height: 1.6; color: #1f2328; }
    table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
    th, td { border: 1px solid #d0d7de; padding: 0.5rem 0.75rem; text-align: left; }
    th { background: #f6f8fa; }
    details { margin: 0.75rem 0; padding: 0.5rem 0.75rem; border: 1px solid #d0d7de; border-radius: 6px; }
    summary { cursor: pointer; }
  </style>
</head>
<body>
  <h1>Cloud Computing Matters</h1>
  <p>A quick, structured reference covering the core concepts, trade-offs, and trends in cloud computing.</p>

  <h2>Quick Overview</h2>
  <table>
    <thead>
      <tr>
        <th>Area</th>
        <th>Core Focus</th>
        <th>Key Examples</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Models</strong></td>
        <td>Service &amp; deployment layers</td>
        <td>IaaS, PaaS, SaaS, Hybrid, Multicloud</td>
      </tr>
      <tr>
        <td><strong>Architecture</strong></td>
        <td>Compute, storage, networking</td>
        <td>VMs, Kubernetes, VPC, CDN</td>
      </tr>
      <tr>
        <td><strong>Reliability</strong></td>
        <td>Scaling &amp; fault tolerance</td>
        <td>Autoscaling, Multi-AZ, IaC, CI/CD</td>
      </tr>
      <tr>
        <td><strong>Security</strong></td>
        <td>Access, privacy &amp; governance</td>
        <td>IAM, MFA, Encryption, Audit logs</td>
      </tr>
      <tr>
        <td><strong>FinOps</strong></td>
        <td>Spend control &amp; trade-offs</td>
        <td>Right-sizing, Egress fees, Alerts</td>
      </tr>
      <tr>
        <td><strong>Trends</strong></td>
        <td>Modern cloud workloads</td>
        <td>Vector indexing, RAG, Edge/IoT</td>
      </tr>
    </tbody>
  </table>

  <details open>
    <summary><strong>1. Service &amp; Deployment Models</strong></summary>
    <ul>
      <li><strong>Service models:</strong> IaaS (virtual machines, storage, networks), PaaS (managed runtimes and dev platforms), and SaaS (ready-to-use apps).</li>
      <li><strong>Deployment models:</strong> Public, private, hybrid, multicloud (to reduce vendor lock-in), and sovereign clouds for national data rules.</li>
    </ul>
  </details>

  <details>
    <summary><strong>2. Core Architecture Building Blocks</strong></summary>
    <ul>
      <li><strong>Compute &amp; execution:</strong> VMs, containers/Kubernetes, and serverless functions.</li>
      <li><strong>Storage &amp; data:</strong> Object/block storage, managed databases, caching, and data deduplication/tiering.</li>
      <li><strong>Networking &amp; traffic:</strong> VPCs, DNS, load balancing, CDNs, and API gateways.</li>
      <li><strong>Observability:</strong> Metrics, logs, tracing, alerts, and health checks.</li>
    </ul>
  </details>

  <details>
    <summary><strong>3. Scaling, Reliability &amp; Delivery</strong></summary>
    <ul>
      <li><strong>Elasticity:</strong> Horizontal vs. vertical scaling and autoscaling for traffic spikes.</li>
      <li><strong>Resilience:</strong> Multi-AZ/multi-region failover, backups, disaster recovery, and SLAs.</li>
      <li><strong>Automation:</strong> Infrastructure as Code (IaC), CI/CD pipelines, and cloud-native deployments.</li>
    </ul>
  </details>

  <details>
    <summary><strong>4. Security, Privacy &amp; Governance</strong></summary>
    <ul>
      <li><strong>Identity &amp; access:</strong> IAM, least privilege, MFA, and service accounts.</li>
      <li><strong>Data protection:</strong> Encryption in transit/at rest, key management, and breach/leak prevention.</li>
      <li><strong>Compliance:</strong> Residency laws, audit logs, and shared-responsibility boundaries.</li>
    </ul>
  </details>

  <details>
    <summary><strong>5. Cost &amp; Operations (FinOps)</strong></summary>
    <ul>
      <li><strong>Spend control:</strong> Right-sizing, idle-resource cleanup, commitments/discounts, and anomaly alerts.</li>
      <li><strong>Hidden costs:</strong> Egress fees, cross-region traffic, snapshot retention, and managed-service overhead.</li>
      <li><strong>Operational trade-offs:</strong> Network dependency, latency, and team upskilling.</li>
    </ul>
  </details>

  <details>
    <summary><strong>6. High-Impact Use Cases &amp; Trends</strong></summary>
    <ul>
      <li><strong>AI &amp; analytics:</strong> Vector indexing, RAG pipelines, training/inference clusters, and big-data lakes.</li>
      <li><strong>Edge &amp; IoT:</strong> Low-latency processing closer to devices and intermittent networks.</li>
      <li><strong>Sustainability:</strong> Carbon-aware scheduling, hardware utilization, and power efficiency.</li>
    </ul>
  </details>
</body>
</html>
"""


@app.route("/")
def home():
    return PAGE_HTML


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
