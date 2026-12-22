# Virtualization (AWS EC2) vs. Containerization (Docker)

In Phase 1, the same web application was deployed twice on `ap-southeast-2` (Sydney): first directly on an **Ubuntu 24.04 EC2 virtual machine** using Nginx, and second inside a **Docker container** (`nginx:alpine`).

| Feature | Virtual Machine (AWS EC2) | Container (Docker) |
| :--- | :--- | :--- |
| **Isolation Level** | Hardware-level (runs a full guest OS + kernel) | Process-level (shares the host Linux kernel) |
| **Size** | Several GBs (full Ubuntu OS) | ~40 MB (`nginx:alpine` image) |
| **Startup Time** | ~30–60 seconds to boot | Under 1 second |
| **Portability** | Tied to cloud AMI & manual `apt` setup | Runs identically anywhere Docker is installed |
| **Best Used For** | Strong OS isolation, running mixed OS workloads | Microservices, CI/CD pipelines, fast scaling |

## Screenshots
![phase1-ec2-nginx.png](../screenshots/phase1-ec2-nginx.png)

![phase1-docker-web.png](../screenshots/phase1-docker-web.png)

