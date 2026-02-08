import argparse
import sys
from deploy import AWSDeployer

def main():
    parser = argparse.ArgumentParser(description="CloudPress-Auto: WordPress Deployment on AWS")
    parser.add_index = True
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Init command
    init_parser = subparsers.add_parser("init", help="Initialize the project with deployment templates")
    
    # Deploy command
    deploy_parser = subparsers.add_parser("deploy", help="Configure and trigger AWS deployment")
    deploy_parser.add_argument("--env", type=str, default="dev", help="Deployment environment (dev/prod)")
    deploy_parser.add_argument("--region", type=str, default="us-east-1", help="AWS region")
    
    args = parser.parse_args()
    
    deployer = AWSDeployer()
    
    if args.command == "init":
        deployer.initialize_templates()
    elif args.command == "deploy":
        deployer.configure_deployment(args.env, args.region)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
