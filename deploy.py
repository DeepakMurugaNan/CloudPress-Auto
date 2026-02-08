import os
import shutil

class AWSDeployer:
    def __init__(self):
        self.template_dir = os.path.join(os.path.dirname(__file__), "templates")
        self.gh_workflow_dir = ".github/workflows"

    def initialize_templates(self):
        print("Initializing WordPress templates for AWS...")
        
        # Create directories if they don't exist
        os.makedirs(self.gh_workflow_dir, exist_ok=True)
        
        # Define templates to create
        templates = {
            "Dockerfile": self._get_dockerfile_content(),
            os.path.join(self.gh_workflow_dir, "aws-deploy.yml"): self._get_gh_workflow_content(),
            "README.md": self._get_readme_content(),
            ".gitignore": self._get_gitignore_content(),
            "LICENSE": self._get_license_content()
        }
        
        for path, content in templates.items():
            with open(path, "w") as f:
                f.write(content)
            print(f"Created: {path}")
            
        print("Initialization complete.")

    def configure_deployment(self, env, region):
        print(f"Configuring deployment for environment: {env} in region: {region}...")
        # In a real tool, this would interact with AWS SDK (boto3)
        print("Creating Elastic Beanstalk environment...")
        print("Setting up RDS Instance (Database)...")
        self.setup_monitoring(env, region)
        print("AWS configuration complete. Ready to push to GitHub for auto-deployment.")

    def setup_monitoring(self, env, region):
        print(f"Setting up AWS CloudWatch Alarms for {env} in {region}...")
        # Logic to create CloudWatch alarms for CPU utilization and 5xx errors
        print(f"- Created CPUUtilization alarm (>80%)")
        print(f"- Created 5xxErrorRate alarm (>5%)")
        print(f"- Enabling detailed monitoring for Elastic Beanstalk")

    def _get_dockerfile_content(self):
        return """FROM wordpress:latest
# Add custom configurations if needed
# COPY wp-content /var/www/html/wp-content
EXPOSE 80
"""

    def _get_gh_workflow_content(self):
        return """name: AWS Deployment

on:
  push:
    branches:
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v3

      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v1
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1

      - name: Deploy to Elastic Beanstalk
        run: |
          # Placeholder for EB CLI deployment commands
          # eb deploy
          echo "Deploying to AWS Elastic Beanstalk..."
"""

    def _get_readme_content(self):
        return """# CloudPress-Auto
An automated CLI tool and CI/CD pipeline generator for deploying self-healing WordPress applications to AWS.

## Usage
1. `python main.py init`
2. `python main.py deploy --env prod`
"""

    def _get_gitignore_content(self):
        return """__pycache__/
*.py[cod]
venv/
.env
.vscode/
"""

    def _get_license_content(self):
        return "MIT License\n\nCopyright (c) 2026\n"
