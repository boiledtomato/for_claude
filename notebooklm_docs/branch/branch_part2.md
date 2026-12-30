# Zscaler Help — Branch / Cellular / Cloud Connector (part 2)

Source: https://help.zscaler.com / help.zscaler.com
Generated: 2026-12-28 10:19 UTC
Articles in this file: 98

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/deployment-templates-branch-connector-app-connector","lastmod":"2026-11-30T20:06Z","nid":"1444481"} -->
## Deployment Templates for Branch Connector & App Connector

- Source: https://help.zscaler.com/zero-trust-cloud/deployment-templates-branch-connector-app-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Virtual Devices > Deployment Templates for Branch Connector & App Connector
- Last modified: 2026-11-30T20:06Z
- Summary: Information about the Zscaler Branch Connector Deployment templates on GitHub.

Infrastructure as Code (IaC) deployment templates are available in [GitHub](https://github.com/zscaler) to assist in the deployment of Zscaler Branch Connector or Branch Connector & App Connector in VMware ESXi or Linux KVM. IaC deployment templates are not available for Branch Connector deployment on Hyper-V platforms.

Downloading a Branch Connector image or a Branch Connector & App Connector image is one of the tasks you must complete before deployment. To learn more, see [Downloading Branch Connector Images](https://help.zscaler.com/cloud-branch-connector/downloading-branch-connector-images).

## VMware ESXi Deployment Templates

You can use the following deployment templates for VMware ESXi:

- [Terraform](https://github.com/zscaler/terraform-esxi-branch-connector-modules): Use this repository to create the deployment resources required to deploy and operate Branch Connector or Branch Connector & App Connector.
  - Starter Deployment Template
  - Starter Deployment Template with High-Availability
  - Starter Deployment Template with App Connector
  - Starter Deployment Template with App Connector and High-Availability

Use the Starter Deployment Template (bc) to deploy your Branch Connector. The following resources are created:

- Zscaler Branch Connector virtual machine (VM)
- Key pair for SSH access
- Management interface
- Service interface

Use the Starter Deployment Template with High Availability (bc_ha) to deploy your Branch Connector with high availability. The following resources are created:

- Two Zscaler Branch Connector VMs
- Key pair for SSH access
- Two Management interfaces
- Two Service interfaces

Use the Starter Deployment Template with App Connector (bc_ac) to deploy your Branch Connector & App Connector. The following resources are created:

- Zscaler Branch Connector VM
- Key Pair for SSH access
- Management interface
- Service interface
- Control interface
- App Connector provisioning key

Use the Starter Deployment Template with App Connector and High Availability (bc_ha_ac) to deploy your Branch Connector & App Connector with high availability. The following resources are created:

- Two Zscaler Branch Connector VMs
- Key pair for SSH access
- Two Management interfaces
- Two Service interfaces
- Two Control interfaces
- App Connector provisioning key

## Linux Deployment Templates

You can use the following deployment templates for Linux:

- [Terraform](https://github.com/zscaler/terraform-libvirt-branch-connector-modules): Use this repository to create the deployment resources required to deploy and operate Branch Connector or Branch Connector & App Connector.
  - Starter Deployment Template
  - Starter Deployment Template with High-Availability
  - Starter Deployment Template with App Connector
  - Starter Deployment Template with App Connector and High-Availability

Use the Starter Deployment Template (bc) to deploy your Branch Connector. The following resources are created:

- Zscaler Branch Connector VM
- Key pair for SSH access
- Management interface
- Service interface
- Cloud-init provisioning ISO
- KVM storage volume

Use the Starter Deployment Template with High Availability (bc_ha) to deploy your Branch Connector with high availability. The following resources are created:

- Two Zscaler Branch Connector VMs
- Key pair for SSH access
- Two Management interfaces
- Two Service interfaces
- Two Cloud-init provisioning ISOs
- Two KVM storage volumes

Use the Starter Deployment Template with App Connector (bc_ac) to deploy your Branch Connector & App Connector. The following resources are created:

- Zscaler Branch Connector VM
- Key pair for SSH access
- Management interface
- Service interface
- Control interface
- Cloud-init provisioning ISO
- KVM storage volume
- App Connector provisioning key

Use the Starter Deployment Template with App Connector and High Availability (bc_ha_ac) to deploy your Branch Connector & App Connector with high availability. The following resources are created:

- Two Zscaler Branch Connector VMs
- Key pair for SSH access
- Two Management interfaces
- Two Service interfaces
- Two Control interfaces
- Two Cloud-init provisioning ISOs
- Two KVM storage volumes
- App Connector provisioning key
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/deployment-templates-zscaler-cloud-connector","lastmod":"2026-12-08T20:06Z","nid":"1443361"} -->
## Deployment Templates for Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/deployment-templates-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Deployment Templates for Zscaler Cloud Connector
- Last modified: 2026-12-08T20:06Z
- Summary: Information about the Zscaler Cloud Connector deployment templates on GitHub.

Infrastructure as Code (IaC) deployment templates are available in [GitHub](https://github.com/zscaler) to assist in the deployment of Zscaler Cloud Connector in Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform (GCP). AWS deployment templates are available in CloudFormation and Terraform repositories. Azure and GCP deployment templates are available in Terraform repositories. Links to the repositories are included in this article and in the Zscaler Admin Console (**Zero Trust Cloud** > **Cloud Connector** > **Deployment Templates**).

When deploying a Cloud Connector, only deploy an autoscaling group (ASG) with an ASG template or a non-ASG with a non-ASG template. Additionally, if you provision a non-ASG URL for a Cloud Connector and try to configure a Cloud Connector in ASG mode, Cloud Connector rejects the deployment.

## AWS Deployment Templates

When you deploy Cloud Connector with AWS, Instance Metadata Service Version 2 (IMDSv2) is enforced by default. To learn more about IMDSv2, refer to the [AWS documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html).

### AWS CloudFormation Templates

Before deploying your Cloud Connectors using CloudFormation, you must upload the Pre-Deployment Template to the AWS CloudFormation console and deploy the Pre-Deployment Template stack. If there is an existing Pre-Deployment Template stack that is out of date, you must update and replace the existing template. To learn more about updating an AWS CloudFormation stack, refer to the [AWS documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html).

Use the templates in the [CloudFormation](https://github.com/zscaler/cloud-native-aws-cloud-connector-deploy) repository to create the deployment resources you need to deploy and operate Cloud Connector in an existing virtual private cloud (VPC). To learn more about the steps for deploying Cloud Connector using a CloudFormation template, see [Deploying Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-cloud-connector-amazon-web-services).

The following table lists the templates you need for standard and advanced deployments.

| Standard Deployment (No Autoscaling) | Advanced Deployment (Autoscaling) |
| --- | --- |
| Pre-Deployment Template; Starter Deployment Template; Add-on Template with Gateway Load Balancer (GWLB) (optional); (Optional) Add-on Template with Private Access (ZPA) | Pre-Deployment Template; Starter Deployment Template with Autoscaling and Gateway Load Balancer (GWLB); Add-on Template with Private Access (optional) |

- Pre-Deployment Template
- Starter Deployment Template
- Add-on Template with Gateway Load Balancer (GWLB)
- Add-on Template with Private Access
- Starter Deployment Template with Autoscaling and GWLB

### AWS Terraform Templates

Use the templates in the [Terraform](https://github.com/zscaler/terraform-aws-cloud-connector-modules) repository to create the deployment resources required to deploy and operate Cloud Connector in a new or existing VPC.

- Basic Deployment Templates
- Deployment Templates with Gateway Load Balancer (GWLB)
- Deployment Templates with Autoscaling

- Starter Deployment Template
- Starter Deployment Template with Private Access

- Starter Deployment Template with GWLB
- Starter Deployment Template with GWLB and Private Access
- Custom Deployment Template with GWLB

- Starter Deployment Template with Autoscaling and GWLB
- Starter Deployment Template with Autoscaling, GWLB, and Private Access
- Custom Deployment Template with Autoscaling and GWLB

Use the Pre-Deployment Template (zs_cc_cf_template_zscc_macro) to create the pre-deployment resources you need to deploy and operate Cloud Connector in an existing VPC. This template creates the following resources:

- AWS CloudFormation macro
- AWS Lambda function
- Identity and Access Management (IAM) role to access the AWS Secrets Manager
- Permissions for invoking Lambda

- See Resource Logs

```
AWS::CloudFormation::Macro 
AWS::IAM::Role
AWS::Lambda::Function 
AWS::Lambda::Permission
```

Use the Starter Deployment Template (zs_cc_cf_template_simple) to create the resources you need to deploy and operate Cloud Connector in an existing VPC. The template creates the following resources:

- Instance Profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- AWS Lambda function
- EC2 instance
- Security group for Management interface
- Security group for Service Interface
- Service Network Interface
- Network Interface Attachment

After you upload the template to the AWS CloudFormation console, you must define the following parameters:

- VPC ID
- Availability zone of the subnets
- Subnet ID of Cloud Connector
- Cloud Connector instance key pair
- Cloud Connector instance type (small, medium, or large)
- Cloud Connector VM AWS EC2 instance type
- Cloud Connector provisioning URL
- Secrets Manager secret name (optional)
- EBS encryption enablement
- HTTP monitor probe port (optional)

Ensure that you define the HTTP Monitor Probe Port parameter to check the liveliness of the designated Cloud Connectors and to achieve high availability.

- See Resource Logs

```
AWS::EC2::KeyPair::KeyName
AWS::EC2::VPC::Id
AWS::EC2::Subnet::Id
AWS::EC2::SecurityGroup
AWS::EC2::NetworkInterface
AWS::IAM::ManagedPolicy
AWS::IAM::Role
AWS::IAM::InstanceProfile
AWS::EC2::LaunchTemplate
AWS::EC2::Instance
AWS::EC2::NetworkInterfaceAttachment
```

Use the Add-on Template with Private Access (zs_cc_cf_template_zpa_r53) to create the resources you need to enable the Private Access DNS resolver capability on the Cloud Connector in an existing VPC. The template creates the following resources:

- Outbound Route 53 resolver
- Security group
- IAM role to access the AWS Secrets Manager
- AWS Lambda function to retrieve the EC2 instance properties
- Up to 10 Resolver rules, one per domain

After you upload the template to the AWS CloudFormation console, you must define the following parameters:

- Your Zscaler Cloud name
- Your Private Access Cloud name
- VPC ID
- Outbound Resolver endpoints subnets
- Resolver target IPs
- Domain name(s) for Private Access application(s)

- See Resource Logs

```
AWS::CloudFormation::CustomResource
AWS::EC2::SecurityGroup
AWS::IAM::Role
AWS::Lambda::Function
AWS::Route53Resolver::ResolverEndpoint
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRule
AWS::Route53Resolver::ResolverRuleAssociation
```

Use the Add-on Template with GWLB (zs_cc_cf_template_gwlb) to load balance traffic across multiple Cloud Connectors. The template creates the following resources:

- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC endpoints

After you upload the template to the AWS CloudFormation console, you must define the following parameters:

- ZS CC instance IDs
- ZS CC instance HTTP probe port

Ensure that you define the HTTP Monitor Probe Port parameter to check the liveliness of the designated Cloud Connectors and to achieve high availability.

- GWLB target failover rebalance strategy
- GWLB flow stickiness strategy
- Enable cross-zone load balancing

With cross-zone load balancing, the Gateway Load Balancer distributes requests evenly across the Cloud Connector instances in all enabled Availability Zones. If you disable cross-zone load balancing, the Gateway Load Balancer distributes requests evenly across the Cloud Connector instances in the workload's Availability Zone only. Traffic forwarding across Availability Zones is subject to additional AWS charges.

- See Resource Logs

```
AWS::ElasticLoadBalancingV2::LoadBalancer
AWS::ElasticLoadBalancingV2::Listener
AWS::ElasticLoadBalancingV2::TargetGroup
AWS::EC2::VPCEndpointService
AWS::EC2::VPCEndpoint
AWS::EC2::VPCEndpoint
```

Before uploading this template to the AWS CloudFormation console, you must create a new Amazon Simple Storage Service (S3) bucket and upload the [Cloud Connector Lambda ZIP file](https://github.com/zscaler/terraform-aws-cloud-connector-modules/blob/main/modules/terraform-zscc-asg-lambda-aws/zscaler_cc_lambda_service.zip). To learn more about Amazon S3, see [Amazon S3 bucket for autoscaling prerequisites](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services#S3).

Use the Starter Deployment Template with Autoscaling and GWLB (zs_cc_cf_template_asg_gwlb) to create the resources you need to deploy and operate Cloud Connector with autoscaling in an existing VPC.

To enable autoscaling, contact Zscaler Support.

The template creates the following resources:

- Launch template
- Autoscaling group
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- EC2 Instance
- Management network interface
- Service network interface
- Security group for management interface
- Security group for service interface
- Network interface attachment
- Lambda function
- Log group
- EventBridge rules
- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC endpoints

After you upload the template to the AWS CloudFormation console, you must define the following parameters:

- VPC ID
- Availability Zone to deploy Cloud Connector and GWLB/VPC endpoints
- Subnet ID for the Cloud Connector Autoscaling Group
- (Optional) Cloud Connector AMI
- Cloud Connector instance key pair
- (Optional) Existing IAM role to use for Cloud Connector
- (Optional) Cloud Connector management interface security group
- (Optional) Cloud Connector service interface security group
- AWS Secrets Manager secret name
- Cloud Connector instance size

Currently, only **small** instance types are supported for Cloud Connector.

- Cloud Connector VM AWS EC2 instance type
- Cloud Connector provisioning URL
- HTTP monitor probe port

Ensure that you define the HTTP monitor probe port parameter to check the liveliness of the designated Cloud Connectors and to achieve high availability.

- EBS encryption enablement
- Lambda S3 bucket name
- Lambda S3 key
- Autoscaling group minimum size
- Autoscaling group maximum size
- Autoscaling group reuse instances on scale-in
- Autoscaling group target CPU utilization value
- Autoscaling group warm pool enabled
- Autoscaling group warm pool state
- Autoscaling group warm pool minimum size
- Autoscaling group warm pool max group prepared capacity
- Log group retention
- GWLB target failover rebalance strategy
- GWLB flow stickiness strategy
- Enable cross-zone load balancing
- VPC endpoint subnets to create VPC endpoints in (one per Availability Zone)
- VPC endpoint service principals
- Require acceptance for newly created VPC endpoints

- See Resource Logs

```
AWS::EC2::VPC::Id
AWS::EC2::KeyPair::KeyName
AWS::EC2::Image::Id
AWS::EC2::SecurityGroup
AWS::IAM::ManagedPolicy
AWS::IAM::Role
AWS::IAM::InstanceProfile
AWS::EC2::LaunchTemplate
AWS::AutoScaling::AutoScalingGroup
AWS::AutoScaling::ScalingPolicy
AWS::AutoScaling::WarmPool
AWS::Logs::LogGroup
AWS::Lambda::Function
AWS::Events::Rule
AWS::Lambda::Permission
AWS::ElasticLoadBalancingV2::LoadBalancer
AWS::ElasticLoadBalancingV2::TargetGroup
AWS::ElasticLoadBalancingV2::Listener
AWS::EC2::VPCEndpointService
AWS::EC2::VPCEndpointServicePermissions
AWS::EC2::VPCEndpoint
```

Use the Starter Deployment Template (base_1cc) to deploy your Cloud Connector in a new VPC. The template creates the following resources:

- VPC
- Cloud Connector subnet
- Public subnet
- Private subnet
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, SSM, Workload Tags)
- Elastic IP address associated with NAT gateway
- Cloud Connector VM
- AWS Lambda function to retrieve the EC2 instance properties
- Linux bastion host
- Linux workload server
- Internet gateway
- NAT gateway
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Route tables for routing the workload traffic through the Cloud Connector

- See Resource Logs

```
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_partition.bastion_current_partition
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_iam.data.aws_iam_policy_document.instance_assume_role_policy
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[0]
module.cc_vm.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_vm.data.aws_kms_alias.current_kms_arn[0]
module.cc_vm.aws_instance.cc_vm[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[0]
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.aws_eip.eip[0]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_vpc.vpc[0]
module.workload.data.aws_partition.workload_current_partition
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.data.local_sensitive_file.zscaler_root_cert
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
```

Use the Starter Deployment Template with Private Access (base_1cc_zpa) to deploy your Cloud Connector in a new VPC. The template creates the following resources:

- VPC
- Cloud Connector Subnet
- Public Subnet
- Private Subnet
- Key Pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- Elastic IP address associated with NAT Gateway
- Cloud Connector VM
- Route 53 subnet, Resolver rules, and outbound endpoints
- Linux bastion host
- Linux workload server
- Internet gateway
- NAT gateway
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Route tables for routing the workload traffic through the Cloud Connector

- See Resource Logs

```
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_partition.bastion_current_partition
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_security_group.outbound_endpoint_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_outbound_endpoint_tcp_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_outbound_endpoint_udp_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_outbound_endpoint_tcp_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_outbound_endpoint_udp_all[0]
module.cc_vm.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_vm.data.aws_kms_alias.current_kms_arn[0]
module.cc_vm.aws_instance.cc_vm[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[0]
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.aws_eip.eip[0]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.route53_rt[0]
module.network.aws_route_table.route53_rt[1]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.route53_rt_asssociation[0]
module.network.aws_route_table_association.route53_rt_asssociation[1]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.route53_subnet[0]
module.network.aws_subnet.route53_subnet[1]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_vpc.vpc[0]
module.route53.aws_route53_resolver_endpoint.zpa_r53_ep
module.route53.aws_route53_resolver_rule.fwd_to_cc["appseg1"]
module.route53.aws_route53_resolver_rule.fwd_to_cc["appseg2"]
module.route53.aws_route53_resolver_rule.system["ZS-FreeBSD"]
module.route53.aws_route53_resolver_rule.system["ZS-NTP"]
module.route53.aws_route53_resolver_rule.system["ZS-ZPABeta"]
module.route53.aws_route53_resolver_rule.system["ZS-ZPAGov"]
module.route53.aws_route53_resolver_rule.system["ZS-Zpath"]
module.route53.aws_route53_resolver_rule.system["ZS-ZsCloud"]
module.route53.aws_route53_resolver_rule.system["ZS-ZsNet"]
module.route53.aws_route53_resolver_rule.system["ZS-Zscaler"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerBeta"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerGov"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerOne"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerThree"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerTwo"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-FreeBSD"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-NTP"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPABeta"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPAGov"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zpath"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsCloud"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsNet"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zscaler"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerBeta"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerGov"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerOne"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerThree"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerTwo"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg1"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg2"]
module.workload.data.aws_partition.workload_current_partition
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.data.local_sensitive_file.zscaler_root_cert
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
```

Use the Starter Deployment Template with Gateway Load Balancer (base_cc_gwlb) to deploy your Cloud Connector in a new VPC. The template creates the following resources:

- VPC
- Gateway Load Balancer
- Cloud Connector subnet
- Public subnet
- Private subnet
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- Elastic IP address associated with NAT gateway
- Two Cloud Connector VMs
- Route 53 subnet, Resolver rules, and outbound endpoints
- Linux bastion host
- Linux workload server
- Internet gateway
- NAT gateway
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Route tables for routing the workload traffic through the Cloud Connector and for rerouting traffic to the second Cloud Connector

- See Resource Logs

```
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_partition.bastion_current_partition
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_iam.data.aws_iam_policy_document.cc_autoscale_lifecycle_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_get_secrets_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_metrics_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_session_manager_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_tags_policy_document
module.cc_iam.data.aws_iam_policy_document.instance_assume_role_policy
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[1]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[2]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[3]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[1]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[2]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[3]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[1]
module.cc_iam.aws_iam_policy.cc_metrics_policy[2]
module.cc_iam.aws_iam_policy.cc_metrics_policy[3]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[1]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[2]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[3]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[1]
module.cc_iam.aws_iam_role.cc_node_iam_role[2]
module.cc_iam.aws_iam_role.cc_node_iam_role[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[3]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_mgmt_sg[1]
module.cc_sg.aws_security_group.cc_mgmt_sg[2]
module.cc_sg.aws_security_group.cc_mgmt_sg[3]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[1]
module.cc_sg.aws_security_group.cc_service_sg[2]
module.cc_sg.aws_security_group.cc_service_sg[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[3]
module.cc_vm.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_vm.data.aws_kms_alias.current_kms_arn[0]
module.cc_vm.aws_instance.cc_vm[0]
module.cc_vm.aws_instance.cc_vm[1]
module.cc_vm.aws_instance.cc_vm[2]
module.cc_vm.aws_instance.cc_vm[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[3]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[0]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[1]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[2]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[3]
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.data.aws_partition.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service[0]
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table.workload_rt[1]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_route_table_association.workload_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_subnet.workload_subnet[1]
module.network.aws_vpc.vpc[0]
module.workload.data.aws_partition.workload_current_partition
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.data.local_sensitive_file.zscaler_root_cert
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_instance.server_host[1]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
```

Use the Starter Deployment Template with Gateway Load Balancer and Private Access (base_cc_gwlb_zpa) to deploy your Cloud Connector in a new VPC and to load balance traffic across multiple Cloud Connectors. Route 53 endpoints direct DNS resolver capability for Private Access. The template creates the following resources:

- VPC
- Gateway Load Balancer
- Cloud Connector subnet
- Public subnet
- Private subnet
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- Elastic IP address associated with NAT gateway
- Two Cloud Connector VMs
- Linux bastion host
- Linux workload server
- Internet gateway
- NAT gateway
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Route tables for routing the workload traffic through the Cloud Connector and for rerouting traffic to the second Cloud Connector
- Route 53 subnet, Resolver rules, and outbound endpoints

- See Resource Logs

```
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_partition.bastion_current_partition
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[1]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[2]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[3]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[1]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[2]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[3]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[1]
module.cc_iam.aws_iam_policy.cc_metrics_policy[2]
module.cc_iam.aws_iam_policy.cc_metrics_policy[3]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[1]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[2]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[3]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[1]
module.cc_iam.aws_iam_role.cc_node_iam_role[2]
module.cc_iam.aws_iam_role.cc_node_iam_role[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[3]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_mgmt_sg[1]
module.cc_sg.aws_security_group.cc_mgmt_sg[2]
module.cc_sg.aws_security_group.cc_mgmt_sg[3]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[1]
module.cc_sg.aws_security_group.cc_service_sg[2]
module.cc_sg.aws_security_group.cc_service_sg[3]
module.cc_sg.aws_security_group.outbound_endpoint_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_outbound_endpoint_tcp_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_outbound_endpoint_udp_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_outbound_endpoint_tcp_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_outbound_endpoint_udp_all[0]
module.cc_vm.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_vm.data.aws_kms_alias.current_kms_arn[0]
module.cc_vm.aws_instance.cc_vm[0]
module.cc_vm.aws_instance.cc_vm[1]
module.cc_vm.aws_instance.cc_vm[2]
module.cc_vm.aws_instance.cc_vm[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[3]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[0]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[1]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[2]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[3]
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.data.aws_partition.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service[0]
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.route53_rt[0]
module.network.aws_route_table.route53_rt[1]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table.workload_rt[1]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_route_table_association.route53_rt_asssociation[0]
module.network.aws_route_table_association.route53_rt_asssociation[1]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_route_table_association.workload_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_subnet.route53_subnet[0]
module.network.aws_subnet.route53_subnet[1]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_subnet.workload_subnet[1]
module.network.aws_vpc.vpc[0]
module.route53.aws_route53_resolver_endpoint.zpa_r53_ep
module.route53.aws_route53_resolver_rule.fwd_to_cc["appseg1"]
module.route53.aws_route53_resolver_rule.fwd_to_cc["appseg2"]
module.route53.aws_route53_resolver_rule.system["ZS-FreeBSD"]
module.route53.aws_route53_resolver_rule.system["ZS-NTP"]
module.route53.aws_route53_resolver_rule.system["ZS-ZPABeta"]
module.route53.aws_route53_resolver_rule.system["ZS-ZPAGov"]
module.route53.aws_route53_resolver_rule.system["ZS-Zpath"]
module.route53.aws_route53_resolver_rule.system["ZS-ZsCloud"]
module.route53.aws_route53_resolver_rule.system["ZS-ZsNet"]
module.route53.aws_route53_resolver_rule.system["ZS-Zscaler"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerBeta"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerGov"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerOne"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerThree"]
module.route53.aws_route53_resolver_rule.system["ZS-ZscalerTwo"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-FreeBSD"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-NTP"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPABeta"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPAGov"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zpath"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsCloud"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsNet"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zscaler"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerBeta"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerGov"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerOne"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerThree"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerTwo"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg1"]
module.route53.aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg2"]
module.workload.data.aws_partition.workload_current_partition
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.data.local_sensitive_file.zscaler_root_cert
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_instance.server_host[1]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
```

Use the Starter Deployment Template with Autoscaling and Gateway Load Balancer (base_cc_gwlb_asg) to deploy your Cloud Connector in a new VPC.

To enable autoscaling, contact Zscaler Support.

The template creates the following resources:

- VPC
- Cloud Connector subnet
- Public subnet
- Private subnet
- Internet gateway
- NAT gateway
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- IAM policy for lifecycle actions
- IAM policy for CloudWatch metrics
- IAM policy for Lambda logs
- CloudWatch EventBridge rules for Lambda
- Cloudwatch log group
- Elastic IP address associated with NAT gateway
- Cloud Connector appliance
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC endpoints
- Linux bastion EC2 with automatic public IP
- Linux bastion IAM role
- Linux bastion security group
- Linux workload EC2 in a private subnet
- Linux workload IAM role
- Linux workload security group
- Linux workload route table sending default route next-hop VPC endpoint
- Launch template
- Autoscaling group
- Lambda function
- Lambda permissions
- [Optional] SNS topic for email alerts

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.asg_lambda.data.aws_iam_policy_document.lambda_autoscale_lifecycle_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_get_secrets_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_logs_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_metrics_policy_document
module.asg_lambda.data.aws_secretsmanager_secret.lambda_secret_name
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_instance_termination_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_lifecycle_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_scheduler_event_rule
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_instance_termination_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_lifecycle_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_scheduler_event_target
module.asg_lambda.aws_cloudwatch_log_group.asg_cloudwatch_log_group
module.asg_lambda.aws_iam_policy.lambda_autoscale_lifecycle_policy
module.asg_lambda.aws_iam_policy.lambda_get_secrets_policy
module.asg_lambda.aws_iam_policy.lambda_logs_policy
module.asg_lambda.aws_iam_policy.lambda_metrics_policy
module.asg_lambda.aws_iam_role.asg_lambda_iam_role
module.asg_lambda.aws_iam_role_policy_attachment.lambda_autoscale_lifecycle_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_get_secrets_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_logs_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_metrics_attachment
module.asg_lambda.aws_lambda_function.asg_lambda_function
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_instance_termination_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_lifecycle_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_scheduler_event_permission
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_asg.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_asg.data.aws_kms_alias.current_kms_arn[0]
module.cc_asg.data.aws_sns_topic.cc_asg_topic_selected[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[1]
module.cc_asg.aws_autoscaling_group.cc_asg[0]
module.cc_asg.aws_autoscaling_group.cc_asg[1]
module.cc_asg.aws_autoscaling_notification.cc_asg_notifications[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[1]
module.cc_asg.aws_launch_template.cc_launch_template[0]
module.cc_asg.aws_sns_topic.cc_asg_topic[0]
module.cc_asg.aws_sns_topic_subscription.cc_asg_topic_email_subscription[0]
module.cc_iam.data.aws_iam_policy_document.cc_autoscale_lifecycle_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_get_secrets_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_metrics_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_session_manager_policy_document
module.cc_iam.data.aws_iam_policy_document.instance_assume_role_policy
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_policy.cc_autoscale_lifecycle_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_autoscale_lifecycle_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table.workload_rt[1]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_route_table_association.workload_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_subnet.workload_subnet[1]
module.network.aws_vpc.vpc[0]
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_instance.server_host[1]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
```

Use the Starter Deployment Template with Autoscaling, GWLB, and Private Access (base_cc_gwlb_asg_zpa) to deploy your Cloud Connector in a new VPC.

To enable autoscaling, contact Zscaler Support.

The template creates the following resources:

- VPC
- Cloud Connector subnet
- Public subnet
- Private subnet
- Internet gateway
- NAT gateway
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- IAM policy for lifecycle actions
- IAM policy for CloudWatch metrics
- IAM policy for Lambda logs
- CloudWatch EventBridge rules for Lambda
- CloudWatch log group
- Elastic IP address associated with NAT gateway
- Cloud Connector appliance
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC rndpoints
- Linux bastion EC2 with automatic public IP
- Linux bastion IAM role
- Linux bastion security group
- Linux workload EC2 in private subnet
- Linux workload IAM role
- Linux workload security group
- Linux workload route table sending default route next-hop VPC endpoint
- Launch template
- Autoscaling group
- Lambda function
- Lambda permissions
- (Optional) SNS topic for email alerts
- (Optional) Route 53 outbound endpoints
- (Optional) Route 53 Resolver rules
- (Optional) Route 53 security group
- (Optional) Route 53 subnet

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.asg_lambda.data.aws_iam_policy_document.lambda_autoscale_lifecycle_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_get_secrets_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_logs_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_metrics_policy_document
module.asg_lambda.data.aws_secretsmanager_secret.lambda_secret_name
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_instance_termination_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_lifecycle_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_scheduler_event_rule
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_instance_termination_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_lifecycle_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_scheduler_event_target
module.asg_lambda.aws_cloudwatch_log_group.asg_cloudwatch_log_group
module.asg_lambda.aws_iam_policy.lambda_autoscale_lifecycle_policy
module.asg_lambda.aws_iam_policy.lambda_get_secrets_policy
module.asg_lambda.aws_iam_policy.lambda_logs_policy
module.asg_lambda.aws_iam_policy.lambda_metrics_policy
module.asg_lambda.aws_iam_role.asg_lambda_iam_role
module.asg_lambda.aws_iam_role_policy_attachment.lambda_autoscale_lifecycle_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_get_secrets_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_logs_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_metrics_attachment
module.asg_lambda.aws_lambda_function.asg_lambda_function
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_instance_termination_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_lifecycle_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_scheduler_event_permission
module.bastion.data.aws_iam_policy_document.bastion_instance_assume_role_policy
module.bastion.data.aws_ssm_parameter.amazon_linux_latest
module.bastion.data.aws_vpc.selected
module.bastion.aws_iam_instance_profile.bastion_host_profile
module.bastion.aws_iam_role.bastion_iam_role
module.bastion.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.bastion.aws_instance.bastion
module.bastion.aws_security_group.bastion
module.bastion.aws_security_group_rule.internet
module.bastion.aws_security_group_rule.intranet
module.bastion.aws_security_group_rule.ssh
module.cc_asg.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_asg.data.aws_kms_alias.current_kms_arn[0]
module.cc_asg.data.aws_sns_topic.cc_asg_topic_selected[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[1]
module.cc_asg.aws_autoscaling_group.cc_asg[0]
module.cc_asg.aws_autoscaling_group.cc_asg[1]
module.cc_asg.aws_autoscaling_notification.cc_asg_notifications[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[1]
module.cc_asg.aws_launch_template.cc_launch_template[0]
module.cc_asg.aws_sns_topic.cc_asg_topic[0]
module.cc_asg.aws_sns_topic_subscription.cc_asg_topic_email_subscription[0]
module.cc_iam.data.aws_iam_policy_document.cc_autoscale_lifecycle_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_get_secrets_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_metrics_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_session_manager_policy_document
module.cc_iam.data.aws_iam_policy_document.instance_assume_role_policy
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_policy.cc_autoscale_lifecycle_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_autoscale_lifecycle_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table.workload_rt[0]
module.network.aws_route_table.workload_rt[1]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_route_table_association.workload_rt_association[0]
module.network.aws_route_table_association.workload_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_subnet.workload_subnet[0]
module.network.aws_subnet.workload_subnet[1]
module.network.aws_vpc.vpc[0]
module.workload.data.aws_ssm_parameter.amazon_linux_latest
module.workload.data.aws_vpc.selected
module.workload.aws_iam_instance_profile.server_host_profile
module.workload.aws_iam_role.node_iam_role
module.workload.aws_iam_role_policy_attachment.ssm_managed_instance_core
module.workload.aws_instance.server_host[0]
module.workload.aws_instance.server_host[1]
module.workload.aws_security_group.node_sg
module.workload.aws_security_group_rule.server_node_ingress_self
module.workload.aws_security_group_rule.server_node_ingress_ssh
module.route53[0].data.aws_security_group.selected
module.route53[0].aws_route53_resolver_endpoint.zpa_r53_ep
module.route53[0].aws_route53_resolver_rule.fwd_to_cc["appseg1"]
module.route53[0].aws_route53_resolver_rule.system["ZS-FreeBSD"]
module.route53[0].aws_route53_resolver_rule.system["ZS-NTP"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZPABeta"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZPAGov"]
module.route53[0].aws_route53_resolver_rule.system["ZS-Zpath"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZsCloud"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZsNet"]
module.route53[0].aws_route53_resolver_rule.system["ZS-Zscaler"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerBeta"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerGov"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerOne"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerThree"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerTwo"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-FreeBSD"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-NTP"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPABeta"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPAGov"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zpath"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsCloud"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsNet"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zscaler"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerBeta"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerGov"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerOne"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerThree"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerTwo"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg1"]
```

Use the Custom Deployment Template with Gateway Load Balancer (cc_gwlb) to deploy your Cloud Connector in a new or existing VPC. The template creates the following resources:

- VPC
- Cloud Connector subnet
- Public subnet
- Private subnet
- Internet gateway
- NAT gateway
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- Elastic IP address associated with NAT gateway
- Cloud Connector appliance
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC endpoints
- (Optional) Route 53 outbound endpoints
- (Optional) Route 53 Resolver rules
- (Optional) Route 53 security group
- (Optional) Route 53 subnet

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[1]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[2]
module.cc_iam.aws_iam_instance_profile.cc_host_profile[3]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[1]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[2]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[3]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[1]
module.cc_iam.aws_iam_policy.cc_metrics_policy[2]
module.cc_iam.aws_iam_policy.cc_metrics_policy[3]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[1]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[2]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[3]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[1]
module.cc_iam.aws_iam_role.cc_node_iam_role[2]
module.cc_iam.aws_iam_role.cc_node_iam_role[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[3]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[1]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[2]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[3]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_mgmt_sg[1]
module.cc_sg.aws_security_group.cc_mgmt_sg[2]
module.cc_sg.aws_security_group.cc_mgmt_sg[3]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[1]
module.cc_sg.aws_security_group.cc_service_sg[2]
module.cc_sg.aws_security_group.cc_service_sg[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_12002[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[3]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[1]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[2]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_all[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[3]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[1]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[2]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_https_local[3]
module.cc_vm.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_vm.data.aws_kms_alias.current_kms_arn[0]
module.cc_vm.aws_instance.cc_vm[0]
module.cc_vm.aws_instance.cc_vm[1]
module.cc_vm.aws_instance.cc_vm[2]
module.cc_vm.aws_instance.cc_vm[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_0[3]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[0]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[1]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[2]
module.cc_vm.aws_network_interface.cc_vm_nic_index_1[3]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[0]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[1]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[2]
module.gwlb.aws_lb_target_group_attachment.gwlb_target_group_attachment[3]
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.data.aws_partition.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service[0]
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_vpc.vpc[0]
```

Use the Custom Deployment Template with Autoscaling and Gateway Load Balancer (cc_gwlb_asg) to deploy your Cloud Connector in a new or existing VPC.

To enable autoscaling, contact Zscaler Support.

The template creates the following resources:

- VPC
- Cloud Connector subnet
- Public subnet
- Private subnet
- Internet gateway
- NAT gateway
- Key pair for SSH access
- Instance profile with IAM role and required policy permissions (Secrets Manager, Systems Manager [SSM], Workload Tags)
- IAM policy for lifecycle actions
- IAM policy for CloudWatch metrics
- IAM policy for Lambda logs
- CloudWatch EventBridge rules for Lambda
- CloudWatch log group
- Elastic IP address associated with NAT gateway
- Cloud Connector appliance
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Gateway Load Balancer
- Listener
- Target group
- VPC endpoint service
- VPC endpoints
- Launch template
- Autoscaling group
- Lambda function
- Lambda permissions
- (Optional) SNS topic for email alerts
- (Optional) Route 53 outbound endpoints
- (Optional) Route 53 Resolver rules
- (Optional) Route 53 security group
- (Optional) Route 53 subnet

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.aws_ami.cloudconnector
aws_key_pair.deployer
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.asg_lambda.data.aws_iam_policy_document.lambda_autoscale_lifecycle_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_get_secrets_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_logs_policy_document
module.asg_lambda.data.aws_iam_policy_document.lambda_metrics_policy_document
module.asg_lambda.data.aws_secretsmanager_secret.lambda_secret_name
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_instance_termination_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_lifecycle_event_rule
module.asg_lambda.aws_cloudwatch_event_rule.asg_cloudwatch_scheduler_event_rule
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_instance_termination_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_lifecycle_event_target
module.asg_lambda.aws_cloudwatch_event_target.asg_cloudwatch_scheduler_event_target
module.asg_lambda.aws_cloudwatch_log_group.asg_cloudwatch_log_group
module.asg_lambda.aws_iam_policy.lambda_autoscale_lifecycle_policy
module.asg_lambda.aws_iam_policy.lambda_get_secrets_policy
module.asg_lambda.aws_iam_policy.lambda_logs_policy
module.asg_lambda.aws_iam_policy.lambda_metrics_policy
module.asg_lambda.aws_iam_role.asg_lambda_iam_role
module.asg_lambda.aws_iam_role_policy_attachment.lambda_autoscale_lifecycle_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_get_secrets_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_logs_attachment
module.asg_lambda.aws_iam_role_policy_attachment.lambda_metrics_attachment
module.asg_lambda.aws_lambda_function.asg_lambda_function
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_instance_termination_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_lifecycle_permission
module.asg_lambda.aws_lambda_permission.asg_cloudwatch_scheduler_event_permission
module.cc_asg.data.aws_ebs_default_kms_key.current_kms_key[0]
module.cc_asg.data.aws_kms_alias.current_kms_arn[0]
module.cc_asg.data.aws_sns_topic.cc_asg_topic_selected[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[0]
module.cc_asg.aws_autoscaling_attachment.cc_asg_attachment_gwlb[1]
module.cc_asg.aws_autoscaling_group.cc_asg[0]
module.cc_asg.aws_autoscaling_group.cc_asg[1]
module.cc_asg.aws_autoscaling_notification.cc_asg_notifications[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[0]
module.cc_asg.aws_autoscaling_policy.cc_asg_cpu_utilization_policy[1]
module.cc_asg.aws_launch_template.cc_launch_template[0]
module.cc_asg.aws_sns_topic.cc_asg_topic[0]
module.cc_asg.aws_sns_topic_subscription.cc_asg_topic_email_subscription[0]
module.cc_iam.data.aws_iam_policy_document.cc_autoscale_lifecycle_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_get_secrets_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_metrics_policy_document
module.cc_iam.data.aws_iam_policy_document.cc_session_manager_policy_document
module.cc_iam.data.aws_iam_policy_document.instance_assume_role_policy
module.cc_iam.data.aws_secretsmanager_secret.cc_secret_name
module.cc_iam.aws_iam_instance_profile.cc_host_profile[0]
module.cc_iam.aws_iam_policy.cc_autoscale_lifecycle_policy[0]
module.cc_iam.aws_iam_policy.cc_get_secrets_policy[0]
module.cc_iam.aws_iam_policy.cc_metrics_policy[0]
module.cc_iam.aws_iam_policy.cc_session_manager_policy[0]
module.cc_iam.aws_iam_role.cc_node_iam_role[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_autoscale_lifecycle_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_get_secrets_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_metrics_attachment[0]
module.cc_iam.aws_iam_role_policy_attachment.cc_session_manager_attachment[0]
module.cc_sg.data.aws_vpc.selected
module.cc_sg.aws_security_group.cc_mgmt_sg[0]
module.cc_sg.aws_security_group.cc_service_sg[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_mgmt_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_all[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_tcp_443[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_123[0]
module.cc_sg.aws_vpc_security_group_egress_rule.egress_cc_service_udp_443[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.cc_mgmt_ingress_ssh[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_geneve[0]
module.cc_sg.aws_vpc_security_group_ingress_rule.ingress_cc_service_health_check[0]
module.gwlb.aws_lb.gwlb
module.gwlb.aws_lb_listener.gwlb_listener
module.gwlb.aws_lb_target_group.gwlb_target_group
module.gwlb_endpoint.data.aws_caller_identity.current
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[0]
module.gwlb_endpoint.aws_vpc_endpoint.gwlb_vpce[1]
module.gwlb_endpoint.aws_vpc_endpoint_service.gwlb_vpce_service
module.network.data.aws_availability_zones.available
module.network.data.aws_internet_gateway.igw_selected
module.network.data.aws_nat_gateway.ngw_selected[0]
module.network.data.aws_nat_gateway.ngw_selected[1]
module.network.data.aws_subnet.cc_subnet_selected[0]
module.network.data.aws_subnet.cc_subnet_selected[1]
module.network.aws_eip.eip[0]
module.network.aws_eip.eip[1]
module.network.aws_internet_gateway.igw[0]
module.network.aws_nat_gateway.ngw[0]
module.network.aws_nat_gateway.ngw[1]
module.network.aws_route_table.cc_rt[0]
module.network.aws_route_table.cc_rt[1]
module.network.aws_route_table.public_rt[0]
module.network.aws_route_table_association.cc_rt_asssociation[0]
module.network.aws_route_table_association.cc_rt_asssociation[1]
module.network.aws_route_table_association.public_rt_association[0]
module.network.aws_route_table_association.public_rt_association[1]
module.network.aws_subnet.cc_subnet[0]
module.network.aws_subnet.cc_subnet[1]
module.network.aws_subnet.public_subnet[0]
module.network.aws_subnet.public_subnet[1]
module.network.aws_vpc.vpc[0]
module.route53[0].data.aws_security_group.selected
module.route53[0].aws_route53_resolver_endpoint.zpa_r53_ep
module.route53[0].aws_route53_resolver_rule.fwd_to_cc["appseg1"]
module.route53[0].aws_route53_resolver_rule.system["ZS-FreeBSD"]
module.route53[0].aws_route53_resolver_rule.system["ZS-NTP"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZPABeta"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZPAGov"]
module.route53[0].aws_route53_resolver_rule.system["ZS-Zpath"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZsCloud"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZsNet"]
module.route53[0].aws_route53_resolver_rule.system["ZS-Zscaler"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerBeta"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerGov"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerOne"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerThree"]
module.route53[0].aws_route53_resolver_rule.system["ZS-ZscalerTwo"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-FreeBSD"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-NTP"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPABeta"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZPAGov"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zpath"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsCloud"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZsNet"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-Zscaler"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerBeta"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerGov"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerOne"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerThree"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_system["ZS-ZscalerTwo"]
module.route53[0].aws_route53_resolver_rule_association.r53_rule_association_to_cc["appseg1"]
```

## Azure Deployment Templates

This section describes the resources created when deploying Cloud Connector using a Terraform script. To learn more about deploying Cloud Connector in the Azure Marketplace, refer to [Deploying Cloud Connector with Microsoft Azure](https://help.zscaler.com/cloud-branch-connector/deploying-cloud-connector-microsoft-azure).

Use the templates in the [Terraform](https://github.com/zscaler/terraform-azurerm-cloud-connector-modules) repository to create the deployment resources required to deploy and operate Cloud Connector in a new or existing VPC.

- Basic Deployment Templates
- Deployment Templates with Load Balancer
- Deployment Templates with Virtual Machine Scale Sets (VMSS)
- Standalone Template

- Starter Deployment Template
- Starter Deployment Template with Private Access

- Starter Deployment Template with Load Balancer
- Starter Deployment Template with Load Balancer and Private Access
- Custom Deployment Template with Load Balancer

- Starter Deployment Template with VMSS and Load Balancer
- Starter Deployment Template with VMSS, Load Balancer, and Private Access
- Custom Deployment Template with VMSS and Load Balancer

Use the Starter Deployment Template (base_1cc) to deploy your Cloud Connector in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnet
- Ubuntu server bastion host
- Route tables for routing the workload traffic through the Cloud Connector
- Virtual network
- Bastion subnet
- Workload subnet
- Ubuntu server workload
- Public IP address for bastion host
- Local key pair for SSH access
- Cloud Connector VM
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- NAT gateway
- Public IP address associated with NAT gateway

- See Resource Logs

```
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vm.azurerm_availability_set.cc_availability_set[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[0]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[0]
module.cc_vm.azurerm_network_interface.cc_service_nic[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Starter Deployment Template with Private Access (base_1cc_zpa) to deploy your Cloud Connector in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Virtual network
- Cloud Connector subnet
- Bastion subnet
- Workload subnet
- NAT gateway
- Public IP Address associated with NAT gateway
- CentOS server workload
- Route tables for routing the workload traffic through the Cloud Connector
- Network security group for workload
- CentOS server bastion host
- Public IP address for bastion host
- Network security group for bastion host
- Cloud Connector VM
- Management interface
- Service interface network
- Network security group for management interface
- Network security group for service interface
- Local key pair for SSH access
- Azure private DNS Resolver virtual network link
- Azure private DNS subnet
- Azure private DNS Resolver
- Azure private DNS Resolver forwarding ruleset
- Azure private DNS Resolver outbound endpoint

- See Resource Logs

```
azurerm_private_dns_resolver_virtual_network_link.dns_vnet_link
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vm.azurerm_availability_set.cc_availability_set[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[0]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[0]
module.cc_vm.azurerm_network_interface.cc_service_nic[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.private_dns_rt[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.private_dns_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.private_dns_rt_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.private_dns.azurerm_private_dns_resolver.dns_resolver
module.private_dns.azurerm_private_dns_resolver_dns_forwarding_ruleset.dns_forwarding_ruleset
module.private_dns.azurerm_private_dns_resolver_forwarding_rule.dns_forwarding_rule["appseg1"]
module.private_dns.azurerm_private_dns_resolver_forwarding_rule.dns_forwarding_rule["appseg2"]
module.private_dns.azurerm_private_dns_resolver_outbound_endpoint.dns_outbound_endpoint
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Starter Deployment Template with Load Balancer (base_cc_lb) to deploy your Cloud Connectors in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnet
- Ubuntu server bastion host
- Route tables for routing the workload traffic through the Cloud Connector
- Virtual network
- Bastion subnet
- Workload subnet
- Ubuntu server workload
- Public IP address for bastion host
- Local key pair for SSH access
- Two Cloud Connector VMs
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- NAT gateway
- Public IP address associated with NAT gateway
- Azure Load Balancer to monitor events triggering a failover

- See Resource Logs

```
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_lb.azurerm_lb.cc_lb
module.cc_lb.azurerm_lb_backend_address_pool.cc_lb_backend_pool
module.cc_lb.azurerm_lb_probe.cc_lb_probe
module.cc_lb.azurerm_lb_rule.cc_lb_rule
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[1]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[1]
module.cc_vm.azurerm_availability_set.cc_availability_set[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[1]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[0]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[1]
module.cc_vm.azurerm_network_interface.cc_service_nic[0]
module.cc_vm.azurerm_network_interface.cc_service_nic[1]
module.cc_vm.azurerm_network_interface_backend_address_pool_association.cc_vm_service_nic_lb_association[0]
module.cc_vm.azurerm_network_interface_backend_address_pool_association.cc_vm_service_nic_lb_association[1]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[1]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[1]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Starter Deployment Template with Load Balancer and Private Access (base_cc_lb_zpa) to deploy your Cloud Connectors in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Virtual network
- Cloud Connector subnet
- Bastion subnet
- Workload subnet
- NAT gateway
- Public IP address associated with NAT gateway
- CentOS server workload
- Route tables for routing the workload traffic through the Cloud Connector
- Network security group for workload
- CentOS server bastion host
- Public IP address for bastion host
- Network security group for bastion host
- Cloud Connector VMs
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Local key pair for SSH access
- Azure Private DNS Resolver virtual network link
- Azure Private DNS subnet
- Azure Private DNS Resolver forwarding ruleset
- Azure Private DNS Resolver outbound endpoint
- Azure Load Balancer rules
- Azure Load Balancer backend address pool
- Azure Load Balancer health probe

- See Resource Logs

```
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vm.azurerm_availability_set.cc_availability_set[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[0]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[0]
module.cc_vm.azurerm_network_interface.cc_service_nic[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Custom Deployment Template with Load Balancer (cc_lb) to deploy your Cloud Connector in a new or existing resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnet
- Virtual network
- Two Cloud Connector VMs
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- Local key pair for SSH access
- NAT gateway
- Public IP address associated with NAT gateway
- Azure Load Balancer to monitor events triggering a failover

- See Resource Logs

```
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_lb.azurerm_lb.cc_lb
module.cc_lb.azurerm_lb_backend_address_pool.cc_lb_backend_pool
module.cc_lb.azurerm_lb_probe.cc_lb_probe
module.cc_lb.azurerm_lb_rule.cc_lb_rule
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[1]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[1]
module.cc_vm.azurerm_availability_set.cc_availability_set[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[0]
module.cc_vm.azurerm_linux_virtual_machine.cc_vm[1]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[0]
module.cc_vm.azurerm_network_interface.cc_mgmt_nic[1]
module.cc_vm.azurerm_network_interface.cc_service_nic[0] 
module.cc_vm.azurerm_network_interface.cc_service_nic[1]
module.cc_vm.azurerm_network_interface_backend_address_pool_association.cc_vm_service_nic_lb_association[0]
module.cc_vm.azurerm_network_interface_backend_address_pool_association.cc_vm_service_nic_lb_association[1]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_mgmt_nic_association[1]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[0]
module.cc_vm.azurerm_network_interface_security_group_association.cc_service_nic_association[1]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_virtual_network.vnet[0]
```

Use the Starter Deployment Template with VMSS and Load Balancer (base_cc_vmss) to deploy your Cloud Connector in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnets (one per zone)
- Ubuntu server bastion host
- Route tables for routing the workload traffic through the Cloud Connector
- Virtual network
- Bastion subnet
- Workload subnet
- Ubuntu server workload
- Public IP address for bastion host
- Local key pair for SSH access
- Cloud Connector Scale Set (one per zone)
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- NAT gateway (one per zone)
- Public IP address associated with NAT gateway (one per zone)
- Azure Load Balancer
- Azure Function App
- Storage account
- Log analytics workspace
- Virtual Machine Scale Set settings (one per zone)

- See Resource Logs

```
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_functionapp.data.azurerm_subscription.current
module.cc_functionapp.azurerm_application_insights.vmss_orchestration_app_insights
module.cc_functionapp.azurerm_linux_function_app.vmss_orchestration_app_with_manual_sync[0]
module.cc_functionapp.azurerm_log_analytics_workspace.vmss_orchestration_log_analytics_workspace[0]
module.cc_functionapp.azurerm_service_plan.vmss_orchestration_app_service_plan
module.cc_functionapp.azurerm_storage_account.cc_function_storage_account[0]
module.cc_functionapp.azurerm_storage_blob.cc_function_storage_blob[0]
module.cc_functionapp.azurerm_storage_container.cc_function_storage_container[0]
module.cc_identity.data.azurerm_user_assigned_identity.function_app_identity_selected[0]
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_lb.azurerm_lb.cc_lb
module.cc_lb.azurerm_lb_backend_address_pool.cc_lb_backend_pool
module.cc_lb.azurerm_lb_probe.cc_lb_probe
module.cc_lb.azurerm_lb_rule.cc_lb_rule
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vmss.azurerm_monitor_autoscale_setting.vmss_autoscale_setting[0]
module.cc_vmss.azurerm_orchestrated_virtual_machine_scale_set.cc_vmss[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Starter Deployment Template with VMSS, Load Balancer, and Private Access (base_cc_vmss_zpa) to deploy your Cloud Connector in a new resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnets (one per zone)
- Ubuntu server bastion host
- Route tables for routing the workload traffic through the Cloud Connector.
- Virtual network
- Bastion subnet
- Workload subnet
- Ubuntu server workload
- Public IP address for bastion host
- Local key pair for SSH access
- Cloud Connector Scale Set (one per zone)
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- NAT gateway (one per zone)
- Public IP address associated with NAT gateway (one per zone)
- Azure Load Balancer
- Azure Function App
- Storage account
- Log Analytics workspace
- Virtual Machine Scale Set settings (one per zone)
- Azure Private DNS Resolver virtual network link
- Azure Private DNS subnet
- Azure Private DNS Resolver Forwarding ruleset
- Azure Private DNS Resolver outbound endpoint

- See Resource Logs

```
azurerm_private_dns_resolver_virtual_network_link.dns_vnet_link
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.azurerm_linux_virtual_machine.bastion_vm
module.bastion.azurerm_network_interface.bastion_nic
module.bastion.azurerm_network_interface_security_group_association.bastion_nic_association
module.bastion.azurerm_network_security_group.bastion_nsg
module.bastion.azurerm_public_ip.bastion_pip
module.cc_functionapp.data.azurerm_subscription.current
module.cc_functionapp.data.local_file.manual_sync_exist_status[0]
module.cc_functionapp.azurerm_application_insights.vmss_orchestration_app_insights
module.cc_functionapp.azurerm_linux_function_app.vmss_orchestration_app_with_manual_sync[0]
module.cc_functionapp.azurerm_log_analytics_workspace.vmss_orchestration_log_analytics_workspace[0]
module.cc_functionapp.azurerm_service_plan.vmss_orchestration_app_service_plan
module.cc_functionapp.azurerm_storage_account.cc_function_storage_account[0]
module.cc_functionapp.azurerm_storage_blob.cc_function_storage_blob[0]
module.cc_functionapp.azurerm_storage_container.cc_function_storage_container[0]
module.cc_identity.data.azurerm_user_assigned_identity.function_app_identity_selected[0]
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_lb.azurerm_lb.cc_lb
module.cc_lb.azurerm_lb_backend_address_pool.cc_lb_backend_pool
module.cc_lb.azurerm_lb_probe.cc_lb_probe
module.cc_lb.azurerm_lb_rule.cc_lb_rule
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vmss.azurerm_monitor_autoscale_setting.vmss_autoscale_setting[0]
module.cc_vmss.azurerm_orchestrated_virtual_machine_scale_set.cc_vmss[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_route_table.private_dns_rt[0]
module.network.azurerm_route_table.workload_rt[0]
module.network.azurerm_subnet.bastion_subnet[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet.private_dns_subnet[0]
module.network.azurerm_subnet.workload_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_subnet_route_table_association.private_dns_rt_association[0]
module.network.azurerm_subnet_route_table_association.workload_rt_association[0]
module.network.azurerm_virtual_network.vnet[0]
module.private_dns.azurerm_private_dns_resolver.dns_resolver
module.private_dns.azurerm_private_dns_resolver_dns_forwarding_ruleset.dns_forwarding_ruleset
module.private_dns.azurerm_private_dns_resolver_forwarding_rule.dns_forwarding_rule["appseg1"]
module.private_dns.azurerm_private_dns_resolver_forwarding_rule.dns_forwarding_rule["appseg2"]
module.private_dns.azurerm_private_dns_resolver_outbound_endpoint.dns_outbound_endpoint
module.workload.azurerm_linux_virtual_machine.workload_vm[0]
module.workload.azurerm_network_interface.workload_nic[0]
module.workload.azurerm_network_interface_security_group_association.workload_nic_association[0]
module.workload.azurerm_network_security_group.workload_nsg[0]
```

Use the Custom Deployment Template with VMSS and Load Balancer (cc_vmss) to deploy your Cloud Connector in a new or existing resource group and virtual network. The template creates the following resources:

- Resource group
- Cloud Connector subnets (one per zone)
- Virtual network
- Local key pair for SSH access
- Cloud Connector Scale Set (one per zone)
- Management interface
- Service interface
- Network security group for management interface
- Network security group for service interface
- NAT gateway (one per zone)
- Public IP address associated with NAT gateway (one per zone)
- Azure Load Balancer
- Azure Function App
- Storage account
- Log Analytics workspace
- Virtual Machine Scale Set settings (one per zone)

- See Resource Logs

```
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key will be created
module.cc_functionapp.data.azurerm_subscription.current
module.cc_functionapp.data.local_file.manual_sync_exist_status[0]
module.cc_functionapp.azurerm_application_insights.vmss_orchestration_app_insights
module.cc_functionapp.azurerm_linux_function_app.vmss_orchestration_app_with_manual_sync[0]
module.cc_functionapp.azurerm_log_analytics_workspace.vmss_orchestration_log_analytics_workspace[0]
module.cc_functionapp.azurerm_service_plan.vmss_orchestration_app_service_plan
module.cc_functionapp.azurerm_storage_account.cc_function_storage_account[0]
module.cc_functionapp.azurerm_storage_blob.cc_function_storage_blob[0]
module.cc_functionapp.azurerm_storage_container.cc_function_storage_container[0]
module.cc_identity.data.azurerm_user_assigned_identity.function_app_identity_selected[0]
module.cc_identity.data.azurerm_user_assigned_identity.selected
module.cc_lb.azurerm_lb.cc_lb
module.cc_lb.azurerm_lb_backend_address_pool.cc_lb_backend_pool
module.cc_lb.azurerm_lb_probe.cc_lb_probe
module.cc_lb.azurerm_lb_rule.cc_lb_rule
module.cc_nsg.azurerm_network_security_group.cc_mgmt_nsg[0]
module.cc_nsg.azurerm_network_security_group.cc_service_nsg[0]
module.cc_vmss.azurerm_monitor_autoscale_setting.vmss_autoscale_setting[0]
module.cc_vmss.azurerm_orchestrated_virtual_machine_scale_set.cc_vmss[0]
module.network.data.azurerm_subnet.cc_subnet_selected[0]
module.network.azurerm_nat_gateway.ngw[0]
module.network.azurerm_nat_gateway_public_ip_association.ngw_association[0]
module.network.azurerm_public_ip.pip[0]
module.network.azurerm_resource_group.rg[0]
module.network.azurerm_subnet.cc_subnet[0]
module.network.azurerm_subnet_nat_gateway_association.cc_subnet_nat_association[0]
module.network.azurerm_virtual_network.vnet[0]
```

Standalone Zscaler Tags (ZTags) Enablement Template

Use the Standalone Tags (ZTags) Enablement Template (ztags_standalone) to deploy an Azure Event Grid system topic and partner destination event subscription in a new or existing resource group. This template enables the Zscaler service to send and receive event notifications for add, delete, or change operations on a new resource in a designated source subscription. This template does not provision any Cloud Connector resources because the ZTags feature that depends on it assumes the resources already exist. The template creates the following resources:

- Resource group
- Event Grid system topic
- Event subscription

- See Resource Logs

```
module.ztags.azurerm_resource_group.zs_tags_rg[0]
module.ztags.azapi_resource.zs_system_topic
module.ztags.azapi_resource.zs_event_subscription
```

## GCP Deployment Templates

This section describes the resources created when deploying Cloud Connector using a Terraform script. To learn more, see [Deploying](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform) [Cloud Connector on the Google Cloud Platform](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform).

Use the templates in the [Terraform](https://github.com/zscaler/terraform-gcp-cloud-connector-modules) repository to create the deployment resources required to deploy and operate Cloud Connector in a new or existing VPC.

- Basic Deployment Templates
- Deployment Templates with Load Balancer
- Deployment Templates with Managed Instance Group (MIG) Autoscaling

- Starter Deployment Template
- Starter Deployment Template with Private Access

- Starter Deployment Template with Internal Load Balancer
- Starter Deployment Template with Internal Load Balancer and Private Access
- Custom Deployment Template with Internal Load Balancer

- Starter Deployment Template with MIG Autoscaling and Internal Load Balancer
- Starter Deployment Template with MIG Autoscaling, Internal Load Balancer, and Private Access
- Custom Deployment Template with MIG Autoscaling and Internal Load Balancer

Use the Starter Deployment Template (base_1cc) to deploy your Cloud Connector in a new VPC network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload subnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop Cloud Connector service interface
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG)
- Service interface on service VPC
- Management interface on management VPC
- User-managed service account attached to Cloud Connector VM with IAM access to either GCP Secret Manager or HashiCorp Vault, depending on the authentication method you chose

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_vm.data.google_compute_instance.cc_vm_instances[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.google_secret_manager_secret_iam_member.member
module.iam_service_account.google_service_account.service_account_ccvm
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host
module.workload.google_service_account.service_account_workload
```

Use the Starter Deployment Template with Private Access (base_1cc_zpa) to deploy your Cloud Connector in a new VPC Network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload subnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop Cloud Connector service interface
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG)
- Service interface on service VPC
- Management interface on management VPC
- User-managed service account attached to Cloud Connector VM with IAM access to either GCP Secret Manager or HashiCorp Vault, depending on the authentication method you chose
- Cloud DNS VPC firewall rules
- Cloud DNS managed DNS forward zones

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
data.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_vm.data.google_compute_instance.cc_vm_instances[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.google_secret_manager_secret_iam_member.member
module.iam_service_account.google_service_account.service_account_ccvm
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host
module.workload.google_service_account.service_account_workload
module.cloud_dns.google_compute_firewall.allow_cloud_dns[0]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg1"]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg2"]
```

Use the Starter Deployment Template with Internal Load Balancer (base_cc_ilb) to deploy your Cloud Connectors in a new VPC Network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload subnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop Internal Load Balancer front-end IP
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG)
- Service interface on service VPC
- Management interface on management VPC
- User-managed service account attached to Cloud Connector VM with IAM access to either GCP Secret Manager or HashiCorp Vault, depending on the authentication method you chose
- Standard passthrough internal Load Balancer
- Regional backend service for internal Load Balancer
- Compute health checks from internal Load Balancer
- Compute forwarding rule for internal Load Balancer
- Load Balancer VPC firewall rules

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
ata.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_vm.data.google_compute_instance.cc_vm_instances[0]
module.cc_vm.data.google_compute_instance.cc_vm_instances[1]
module.cc_vm.data.google_compute_instance.cc_vm_instances[2]
module.cc_vm.data.google_compute_instance.cc_vm_instances[3]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.google_secret_manager_secret_iam_member.member
module.iam_service_account.google_service_account.service_account_ccvm
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host
module.workload.google_service_account.service_account_workload
```

Use the Starter Deployment Template with Load Balancer and Private Access (base_cc_ilb_zpa) to deploy your Cloud Connectors in a new VPC Network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload dubnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop Internal Load Balancer front-end IP
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG)
- Service interface on service VPC
- Management interface on management VPC
- User-managed service account attached to Cloud Connector VM with IAM access to either GCP Secret Manager or HashiCorp Vault, depending on the authentication method you chose
- Standard passthrough Internal Load Balancer
- Regional backend service for Internal Load Balancer
- Compute health checks from Internal Load Balancer
- Compute forwarding rule for Internal Load Balancer
- Load Balancer VPC firewall Rules
- Cloud DNS VPC firewall Rules
- Cloud DNS-managed DNS forward zones

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
ata.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_vm.data.google_compute_instance.cc_vm_instances[0]
module.cc_vm.data.google_compute_instance.cc_vm_instances[1]
module.cc_vm.data.google_compute_instance.cc_vm_instances[2]
module.cc_vm.data.google_compute_instance.cc_vm_instances[3]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.google_secret_manager_secret_iam_member.member
module.iam_service_account.google_service_account.service_account_ccvm
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host
module.workload.google_service_account.service_account_workload
module.cloud_dns.google_compute_firewall.allow_cloud_dns[0]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg1"]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg2"]
```

Use the Custom Deployment Template with Load Balancer (cc_ilb) to deploy your Cloud Connector in a new or existing VPC Network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC touter
- Service VPC NAT
- Service VPC service dubnet
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG)
- Service interface on service VPC
- Management interface on management VPC
- User-managed service account attached to Cloud Connector VM with IAM access to either GCP Secret Manager or HashiCorp Vault, depending on the authentication method you chose
- Standard passthrough Internal Load Balancer
- Regional backend service for Internal Load Balancer
- Compute health checks from Internal Load Balancer
- Compute forwarding rule for Internal Load Balancer
- Load Balancer VPC firewall rules
- (Optional) Cloud DNS VPC firewall rules
- (Optional) Cloud DNS-managed DNS forward zones

- See Resource Logs

```
[0]-[1] indicates default values where two duplicate/like resources (like cloud connectors) would be created
ata.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_vm.data.google_compute_instance.cc_vm_instances[0]
module.cc_vm.data.google_compute_instance.cc_vm_instances[1]
module.cc_vm.data.google_compute_instance.cc_vm_instances[2]
module.cc_vm.data.google_compute_instance.cc_vm_instances[3]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.google_secret_manager_secret_iam_member.member
module.iam_service_account.google_service_account.service_account_ccvm
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host
module.workload.google_service_account.service_account_workload
module.cloud_dns.google_compute_firewall.allow_cloud_dns[0]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg1"]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg2"]
```

Use the Starter Deployment Template with Autoscaling and Internal Load Balancer (base_cc_asg) to deploy your Cloud Connectors in a new VPC network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload subnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop Internal Load Balancer front-end IP address
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG) for autoscaling
- Service interface on service VPC
- Management interface on management VPC
- Service account attached to each Cloud Connector VM with the following IAM roles:
  - Secret Manager Secret Accessor (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Monitoring Metric Writer
- Standard passthrough internal load balancer
- Regional backend service for internal load balancer
- Compute health checks from internal load balancer
- Compute forwarding rule for internal load balancer
- Load Balancer VPC firewall rules
- Compute Autoscaler Policy
- Cloud Function (Health Monitor)
- Cloud Function (Resource Sync)
- Cloud Scheduler Job (Health Monitor)
- Cloud Scheduler Job (Resource Sync)
- Storage bucket containing Zscaler Cloud Function ZIP file
- Service account attached to both Cloud Functions with IAM access to the following roles:
  - Secret Manager Secret Accessor (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Compute Instance Admin (v1)
  - Monitoring Viewer
  - Logs Writer
  - Cloud Run Invoker

- See Resource Logs

```
data.google_compute_image.zs_cc_img[0]
data.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_cloud_function.google_cloud_scheduler_job.health_monitor[0]
module.cc_cloud_function.google_cloud_scheduler_job.resource_sync[0]
module.cc_cloud_function.google_cloudfunctions2_function.health_monitor_function
module.cc_cloud_function.google_cloudfunctions2_function.resource_sync_function
module.cc_cloud_function.google_project_iam_member.cloud_function_instance_admin[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_logging_writer[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_monitoring_viewer[0]
module.cc_cloud_function.google_project_iam_member.cloud_run_invoker[0]
module.cc_cloud_function.google_secret_manager_secret_iam_member.cloud_run_secrets_accessor[0]
module.cc_cloud_function.google_service_account.service_account_function[0]
module.cc_cloud_function.google_storage_bucket.cc_storage_bucket[0]
module.cc_cloud_function.google_storage_bucket_object.upload_cloud_function_zip_object[0]
module.cc_cloud_function.time_sleep.wait_60s
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_autoscaler.cc_asg[0]
module.cc_vm.google_compute_autoscaler.cc_asg[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.data.google_project.project
module.iam_service_account.google_project_iam_member.monitoring_writer[0]
module.iam_service_account.google_secret_manager_secret_iam_member.member[0]
module.iam_service_account.google_service_account.service_account_ccvm[0]
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host[0]
module.workload.google_compute_instance.server_host[1]
module.workload.google_service_account.service_account_workload
```

Use the Deployment Template with Autoscaling, Internal Load Balancer, and Private Access (base_cc_asg_zpa) to deploy your Cloud Connector in a new or existing VPC network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Service VPC workload subnet
- Workload compute instance
- Workload service account
- Workload VPC firewall rules
- Workload tagged default route next-hop internal load balancer front-end IP address
- Bastion compute instance
- Bastion service account
- Bastion VPC firewall rules
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG) for autoscaling
- Service interface on service VPC
- Management interface on management VPC
- Service account attached to each Cloud Connector VM with the following IAM roles:
  - Secret Manager Secret Accessor (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Monitoring Metric Writer
- Standard passthrough internal load balancer
- Regional backend service for internal load balancer
- Compute health checks from internal load balancer
- Compute forwarding rule for internal load balancer
- Load Balancer VPC firewall rules
- Compute Autoscaler Policy
- Cloud Function (Health Monitor)
- Cloud Function (Resource Sync)
- Cloud Scheduler Job (Health Monitor)
- Cloud Scheduler Job (Resource Sync)
- Storage bucket containing Zscaler Cloud Function ZIP file
- Service account attached to both Cloud Functions with IAM access to the following roles:
  - Secret Manager Secret Accesso**r** (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Compute Instance Admin (v1)
  - Monitoring Viewer
  - Logs Writer
  - Cloud Run Invoker
- Cloud DNS VPC firewall rules
- Cloud DNS-managed DNS forward zones

- See Resource Logs

```
data.google_compute_image.zs_cc_img[0]
data.google_compute_zones.available
google_compute_route.route_to_cc_vm
local_file.private_key
local_file.ssh_config
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.bastion.google_compute_firewall.ssh_internet_ingress
module.bastion.google_compute_instance.bastion
module.bastion.google_service_account.service_account_bastion
module.cc_cloud_function.google_cloud_scheduler_job.health_monitor[0]
module.cc_cloud_function.google_cloud_scheduler_job.resource_sync[0]
module.cc_cloud_function.google_cloudfunctions2_function.health_monitor_function
module.cc_cloud_function.google_cloudfunctions2_function.resource_sync_function
module.cc_cloud_function.google_project_iam_member.cloud_function_instance_admin[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_logging_writer[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_monitoring_viewer[0]
module.cc_cloud_function.google_project_iam_member.cloud_run_invoker[0]
module.cc_cloud_function.google_secret_manager_secret_iam_member.cloud_run_secrets_accessor[0]
module.cc_cloud_function.google_service_account.service_account_function[0]
module.cc_cloud_function.google_storage_bucket.cc_storage_bucket[0]
module.cc_cloud_function.google_storage_bucket_object.upload_cloud_function_zip_object[0]
module.cc_cloud_function.time_sleep.wait_60s
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_autoscaler.cc_asg[0]
module.cc_vm.google_compute_autoscaler.cc_asg[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.cloud_dns.google_compute_firewall.allow_cloud_dns[0]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg1"]
module.cloud_dns.google_dns_managed_zone.dns_forward_zone["appseg2"]
module.iam_service_account.data.google_project.project
module.iam_service_account.google_project_iam_member.monitoring_writer[0]
module.iam_service_account.google_secret_manager_secret_iam_member.member[0]
module.iam_service_account.google_service_account.service_account_ccvm[0]
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_network_peering.management_to_service[0]
module.network.google_compute_network_peering.service_to_management[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.mgmt_vpc_subnet_bastion[0]
module.network.google_compute_subnetwork.service_subnet[0]
module.network.google_compute_subnetwork.vpc_subnet_workload[0]
module.workload.google_compute_firewall.ssh_intranet_workload
module.workload.google_compute_instance.server_host[0]
module.workload.google_compute_instance.server_host[1]
module.workload.google_service_account.service_account_workload
```

Use the Custom Deployment Template with Autoscaling and Internal Load Balancer (cc_asg) to deploy your Cloud Connector in a new or existing VPC network. The template creates the following resources:

- Instance key pair for SSH access
- Management VPC network
- Management VPC router
- Management VPC NAT
- Management VPC management subnet
- Management VPC <> Service VPC peering
- Service VPC network
- Service VPC router
- Service VPC NAT
- Service VPC service subnet
- Cloud Connector instance template
- Cloud Connector Managed Instance Group (MIG) for autoscaling
- Service interface on service VPC
- Management interface on management VPC
- Service account attached to each Cloud Connector VM with the following IAM roles:
  - Secret Manager Secret Accessor (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Monitoring Metric Writer
- Standard passthrough internal load balancer
- Regional backend service for internal load balancer
- Compute health checks from internal load balancer
- Compute forwarding rule for internal load balancer
- Load Balancer VPC firewall rules
- Compute Autoscaler Policy
- Cloud Function (Health Monitor)
- Cloud Function (Resource Sync)
- Cloud Scheduler Job (Health Monitor)
- Cloud Scheduler Job (Resource Sync)
- Storage bucket containing Cloud Function ZIP file
- Service account attached to both Cloud Functions with IAM access to the following roles:
  - Secret Manager Secret Accessor (for GCP Secret Manager) or Service Account Token Creator (for HashiCorp Vault)
  - Compute Instance Admin (v1)
  - Monitoring Viewer
  - Logs Writer
  - Cloud Run Invoker
- (Optional Cloud DNS VPC firewall rules
- (Optional) Cloud DNS-managed DNS forward zones

- See Resource Logs

```
data.google_compute_image.zs_cc_img[0]
data.google_compute_zones.available
local_file.private_key
local_file.testbed
local_file.user_data_file
random_string.suffix
tls_private_key.key
module.cc_cloud_function.google_cloud_scheduler_job.health_monitor[0]
module.cc_cloud_function.google_cloud_scheduler_job.resource_sync[0]
module.cc_cloud_function.google_cloudfunctions2_function.health_monitor_function
module.cc_cloud_function.google_cloudfunctions2_function.resource_sync_function
module.cc_cloud_function.google_project_iam_member.cloud_function_instance_admin[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_logging_writer[0]
module.cc_cloud_function.google_project_iam_member.cloud_function_monitoring_viewer[0]
module.cc_cloud_function.google_project_iam_member.cloud_run_invoker[0]
module.cc_cloud_function.google_secret_manager_secret_iam_member.cloud_run_secrets_accessor[0]
module.cc_cloud_function.google_service_account.service_account_function[0]
module.cc_cloud_function.google_storage_bucket.cc_storage_bucket[0]
module.cc_cloud_function.google_storage_bucket_object.upload_cloud_function_zip_object[0]
module.cc_cloud_function.time_sleep.wait_60s
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[0]
module.cc_vm.data.google_compute_instance_group.cc_instance_groups[1]
module.cc_vm.google_compute_autoscaler.cc_asg[0]
module.cc_vm.google_compute_autoscaler.cc_asg[1]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[0]
module.cc_vm.google_compute_instance_group_manager.cc_instance_group_manager[1]
module.cc_vm.google_compute_instance_template.cc_instance_template
module.cc_vm.time_sleep.wait_60_seconds
module.iam_service_account.data.google_project.project
module.iam_service_account.google_project_iam_member.monitoring_writer[0]
module.iam_service_account.google_secret_manager_secret_iam_member.member[0]
module.iam_service_account.google_service_account.service_account_ccvm[0]
module.ilb.google_compute_address.ilb_ip_address
module.ilb.google_compute_firewall.allow_cc_health_check
module.ilb.google_compute_forwarding_rule.ilb_forwarding
module.ilb.google_compute_health_check.cc_health_check
module.ilb.google_compute_region_backend_service.backend_service
module.network.google_compute_firewall.default_service
module.network.google_compute_firewall.ssh_intranet_cc_mgmt
module.network.google_compute_network.mgmt_vpc_network[0]
module.network.google_compute_network.service_vpc_network[0]
module.network.google_compute_router.mgmt_vpc_router[0]
module.network.google_compute_router.service_vpc_router[0]
module.network.google_compute_router_nat.mgmt_vpc_nat_gateway[0]
module.network.google_compute_router_nat.service_vpc_nat_gateway[0]
module.network.google_compute_subnetwork.mgmt_subnet[0]
module.network.google_compute_subnetwork.service_subnet[0]
```
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/dns-insights-logs-columns","lastmod":"2026-12-23T03:13Z","nid":"1420671"} -->
## DNS Insights Logs: Columns

- Source: https://help.zscaler.com/zero-trust-cloud/dns-insights-logs-columns
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > DNS Insights Logs: Columns
- Last modified: 2026-12-23T03:13Z
- Summary: Information on the different columns in the DNS Insights Logs page in the Zscaler Admin Console.

You can customize your DNS logs by using column fields. To learn more about logs, see [About Insights Logs.](https://help.zscaler.com/cloud-branch-connector/about-insights-logs)

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **DNS Insights**. Click the **Logs**tab, located in the top-left corner of the page. You can view the following DNS Insights Logs columns:

- **Action**: The action taken on the DNS request.
- **AWS Account ID**: The Amazon Web Services (AWS) account ID associated with your Cloud Connector.
- **AWS Availability Zone**: The availability zone where Cloud Connector for AWS is deployed.
- **AWS Region**: The location of your AWS cloud account.
- **Azure Availability Zone**: The availability zone where Cloud Connector for Azure is deployed.
- **Azure Region**: The location of your Azure cloud account.
- **Azure Subscription ID**: The Azure subscription ID associated with your Cloud Connector.
- **Connector Group**: The name of the Cloud Connector group.
- **Connector VM**: The Cloud Connector virtual machine.
- **DNS Error Status**: The error status returned in the DNS response.
- **DNS Gateway Flag**: The DNS gateway flag.
- **DNS Gateway Name**: The name of the DNS gateway.
- **DNS Request Type**: The type of DNS request.
- **Endpoint/Interface**: The endpoint or interface type.
- **Event Time**: The date and time of the transaction.
- **Forwarding Type**: The type of traffic forwarding mechanism for this session.
- **GCP Availability Zone**: The availability zone where Cloud Connector for GCP is deployed.
- **GCP Region**: The location of your GCP cloud account.
- **GCP Project ID**: The GCP project ID associated with your Cloud Connector.
- **In Bytes**: Inbound transaction bytes to Cloud Connector.
- **Location**: The name of the location from which the DNS request was initiated.
- **Log Time**: The date and time the transaction was logged.
- **Out Bytes**: Outbound transaction bytes to Cloud Connector.
- **Platform**: The hypervisor or the cloud platform associated with the DNS insights.
- **Protocol Type**: The IP protocol type.
- **Request Duration**: The request duration in seconds.
- **Requested Domain**: The domain for which DNS resolution was requested.
- **Request Rule Name**: Name of the rule that was applied to the DNS request.
- **Resolved IP**: The resolved IP or CNAME in the response.
- **Response Action**: The action taken on the DNS response. The Zscaler service does not apply DNS policies to responses, so this column always shows **None**.
- **Response Rule Name**: The name of the rule that was applied to the DNS response. The Zscaler service only applies the DNS policy to requests. A rule applied to the response is labeled **None**, but the response itself is not.
- **Server IP**: The server IP address.
- **Server Port**: The server side port.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/dns-insights-logs-filters","lastmod":"2026-12-23T03:16Z","nid":"1420676"} -->
## DNS Insights Logs: Filters

- Source: https://help.zscaler.com/zero-trust-cloud/dns-insights-logs-filters
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > DNS Insights Logs: Filters
- Last modified: 2026-12-23T03:16Z
- Summary: Information on the different filters in the DNS Insights Logs page in the Zscaler Admin Console.

Filters define the DNS traffic information that you view in your DNS Insights Logs. To learn more about logs, see [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **DNS Insights**. Click the **Logs**tab, located in the top-left corner of the page. You can select the following DNS Insights Logs filters:

- **Action**: Use this filter to limit the data to traffic associated with a specific action (**Allow**, **Block**, or **Redirect**).
- **AWS Account ID**: Use this filter to limit the data to traffic associated with specific AWS account IDs.
- **AWS Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for AWS is deployed.
- **AWS Region**: Use this filter to limit the data to traffic associated with the location of your AWS cloud account.
- **Azure Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for Azure is deployed.
- **Azure Region**: Use this filter to limit the data to traffic associated with the location of your Azure cloud account.
- **Azure Subscription ID**: Use this filter to limit the data to traffic associated with specific Azure subscription IDs.
- **Cloud Connector Name**: Use this filter to limit the data to traffic associated with the Cloud Connector name.
- **Connector Group**: Use this filter to limit the data to traffic associated with the Cloud or Branch Connector group.
- **Connector Instance**: Use this filter to limit the data to traffic associated with the specific Cloud or Branch Connector instance.
- **Connector VM**: Use this filter to limit the data to traffic associated with the Cloud or Branch Connector virtual machine (VM) from which you want to view the DNS insights.
- **DNS Gateway Flag**: Use this filter to limit the data to traffic associated with the DNS gateway flag. **DNS Gateway Name**: Use this filter to limit the data to the traffic associated with a specific type of DNS request. Choose the request type from the list.
- **DNS Rule Name**: The rule that was triggered by the DNS request, response, or both.
- **Endpoint/Interface**: Use this filter to limit the data to traffic associated with the endpoints or interfaces.
- **Forwarding Type**: Use this filter to limit the data to traffic associated with the forwarding type. Choose the forwarding type from the list.
- **GCP Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for Google Cloud Platform (GCP) is deployed.
- **GCP Project ID**: Use this filter to limit the data to traffic associated with specific GCP project IDs.
- **GCP Region**: Use this filter to limit the data to traffic associated with the location of your GCP cloud account.
- **In Bytes**: Use this filter to limit the data to packets sent from the server to the client that were within a specific size range. Choose a predefined range or specify a custom range.
- **Location**: Use this filter to limit the data to a location's traffic. On the Locations page, select a location from the list of internet gateway locations. To find a specific location, use the Search function. You can choose to include or exclude certain locations.
- **Out Bytes**: Use this filter to limit the data to packets that the server received that were within a specific size range. Choose a predefined range or specify a custom range.
- **Platform**: Use this filter to limit the data to traffic associated with the hypervisor or the cloud platform from which you want to see the DNS insights.
- **Protocol Type**: Use this filter to limit data to either TCP or UDP traffic.
- **Request Duration**: Use this filter to limit the data to the traffic associated with the specified request duration.
- **Requested Domain**: Use this filter to limit the data to the traffic associated with the domain for which DNS resolution was requested. Enter all or part of the domain in the text field and choose **Contains**, **Starts With**, **Ends With**, **Exact Match**, **Does Not Contain**, **Does Not End With**, **Not Null**, or **Is Null**.
- **Resolver**: Use this filter to limit the data to traffic associated with the specific resolver.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/downloading-branch-connector-images","lastmod":"2026-11-01T23:52Z","nid":"1420741"} -->
## Downloading Branch Connector Images

- Source: https://help.zscaler.com/zero-trust-cloud/downloading-branch-connector-images
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Virtual Devices > Downloading Branch Connector Images
- Last modified: 2026-11-01T23:52Z
- Summary: Information on downloading your Branch Connector Virtual Machine (VM) images.

The Branch Connector Images page in the Zscaler Admin Console provides the ability to download your Branch Connector or Branch Connector & App Connector virtual machine (VM) images. Branch Connector images include App Connectors that have not yet been provisioned. To deploy Branch Connector & App Connector, you must select the combined instance and configure the deployment properties accordingly.

To download the VM image:

1. Go to **Infrastructure** > **Branch Connector** > **Branch Connector Images**.
2. Locate the **Hypervisor**host location for the VM and click the**Download** icon.

[Image: Branch Connector and Branch Connector & App Connector VMs in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/downloading-zscaler-client-connector-vdi","lastmod":"2026-11-25T20:06Z","nid":"1475381"} -->
## Downloading Zscaler Client Connector for VDI

- Source: https://help.zscaler.com/zero-trust-cloud/downloading-zscaler-client-connector-vdi
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Client Connector for VDI Management > Downloading Zscaler Client Connector for VDI
- Last modified: 2026-11-25T20:06Z
- Summary: How to download Zscaler Client Connector for VDI from the Zscaler Admin Console.

In the Zscaler Admin Console, on the App Store for VDI page, you can download Zscaler Client Connector for Virtual Desktop Infrastructure (VDI) for Windows. You can download the latest version or one of the older versions still available for download. To learn more about Zscaler Client Connector for VDI, see [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-vdi-agent)

To download Zscaler Client Connector for VDI:

1. In the Zscaler Admin Console, from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure** > **Client Connector** > **App Store for VDI**.
2. On the **General Availability** tab, view the latest released versions. On the **Limited Availability** tab, view versions that are not yet fully qualified.
3. Click the **Download** icon for the version you want in the**MSI URL (64 bit)** column.

[Image: App Store for VDI in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/editing-cloud-connectors","lastmod":"2026-12-23T20:06Z","nid":"1420856"} -->
## Editing Cloud Connectors

- Source: https://help.zscaler.com/zero-trust-cloud/editing-cloud-connectors
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Administration > Cloud Connector Group Management > Editing Cloud Connectors
- Last modified: 2026-12-23T20:06Z
- Summary: How to edit Cloud Connectors from the Cloud Connector Groups page in the Zscaler Admin Console.

Modifying Zscaler Cloud Connectors and Cloud Connector groups is one of the tasks you can complete after deployment.

To edit a Cloud Connector or Cloud Connector group:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Groups**.
2. Select the **Overview** or **Upgrade Manager** tab, depending on your requirements.
3. Locate the group or the individual connector you want to modify and click the **Edit** icon. See image.

- Cloud Connector group
- Individual Cloud Connector

1. In the **Edit Cloud Connector Group** window, view or configure the following:
  - On the **Overview** tab: See image.
    - In the **Auto Cleanup** section, configure the following: Auto Cleanup is in Limited Availability (LA). To enable this feature, contact Zscaler Support.
      - **Auto Cleanup Frequency**: Select the frequency at which Cloud Connector groups are automatically deleted (i.e., **Never**, **60 Days**, **90 Days**, or **120 Days**).
      - **Forced Delete**: Select the checkbox to allow the deletion of Cloud Connectors, even if they are used by Internet & SaaS or Private Access traffic forwarding policies. If the deleted connector was the only location, the policy is bypassed. If not, the policy continues to apply to the remaining locations or Cloud Connector groups.
    - In the **Global Profile** section, configure the following:
      - **Global Profile**: From the drop-down menu, select a global profile. To learn more, see [About Global Profiles](https://help.zscaler.com/cloud-branch-connector/about-global-profiles).
      - **Disaster Recovery Testing Mode**: Select the checkbox to allow users to evaluate Disaster Recovery (DR) functionality without affecting production traffic.
    - In the **Tunnel Information** section, configure the following:
      - **ZIA Tunnel Mode**: Select **Unencrypted UDP**, **DTLS**, or **TLS** for the encryption type to be used when forwarding traffic to Internet & SaaS. By default, **Unencrypted UDP** is selected.
      - **Fallback to TLS**: You can only enable this feature if **Unencrypted UDP** or **DTLS** is selected as the **ZIA Tunnel Mode**. Select **Enable** to have the tunnel type automatically switch to **TLS** if the tunnel becomes unhealthy. Select **Disable** to deactivate this feature. This feature is enabled by default.
    - In the **Group Information** section, view the following:
      - **Name**: The name of the Cloud Connector group.
      - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) from where your Cloud Connector was deployed.
      - **No. of Connectors**: The number of Cloud Connectors belonging to the Cloud Connector group.
      - **Connector Names**: The names of the Cloud Connectors.
  - On the **Upgrade Status** tab, configure the following: See image.
    - In the **Upgrade Schedule** section, designate a **Day** and **Time** for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades).
    - In the **Release Channel** section, from the **Choose release channel** drop-down menu, select **Stable**, **Latest**, or **Beta**:
      - **Stable**: Select **Stable** to deploy your Cloud Connector on the channel that has been widely adopted and tested in real environments.
      - **Latest**: Select **Latest** to deploy your Cloud Connector on the channel that has the most recent production release.
      - **Beta**: Select **Beta** to deploy your Cloud Connector on the channel that has early access to new features and improvements. This channel might contain bugs and instability.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

1. In the **Edit Cloud Connector** window:
  - On the **Overview** tab:
    - In the **Operational Status** section, configure or view the following:
      - **Status**: Select **Enable** or **Disable** to activate or disable the Cloud Connector.
      - **Last Heartbeat Received On**: View the date and time when the Zscaler service last received a heartbeat, or keepalive communication, from the Cloud Connector. See image.
    - In the **Tunnel Information** section, view the following: See image.
      - **ZIA Tunnel Mode**: View the encryption type to be used when forwarding traffic to Internet & SaaS. By default, **Unencrypted UDP** is selected.
      - **Fallback to TLS**: View the status of TLS fallback as **Enable** or **Disable**. If enabled, the tunnel type automatically switches to TLS if the tunnel becomes unhealthy. If disabled, this feature is deactivated. By default, TLS fallback is enabled.
    - In the **Location Information** section, view the following:
      - **Name**: The name of the Cloud Connector.
      - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) where your Cloud Connector was deployed from.
      - **Connector VM Size**: The size of the Cloud Connector virtual machine (VM). **Provisioning Template Name**: The name of the Cloud Connector provisioning template. See image.
    - In the **Connector Information** section, view the following:
      - **Management Outgoing Gateway IP Address**: The default gateway IP address.
      - **Management IP Address**: The IP address of the Cloud Connector.
      - **Management DNS Server 1**: The IP address of the primary DNS server. See image.
    - In the **Forwarding Information** section, view the following:
      - **Internal Gateway IP Address**: The gateway IP address.
      - **DNS Server 1**: The IP address of the primary DNS server. See image.
    - In the **Service Information** section, view the following:
      - **Service IP**: The service IP address.
      - **Virtual IP Address**: The virtual IP address.
      - **Load Balancer**: The load balancer. See image.
  - On the **Upgrade Status** tab:
    - In the **Upgrade Schedule** section, designate a **Days** and **Time** for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades).
    - In the **Upgrade Information** section, view the following: See image.
      - **Last Upgrade On**: The last date and time the Cloud Connector was upgraded.
      - **Current Version**: The current version of the Cloud Connector.
      - **Scheduled Version**: The version scheduled to be applied when Cloud Connector upgrades next.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

[Image: The Edit icon on the Groups page in the Zscaler Admin Console]

[Image: The Overview tab of the Edit Connector window on the Groups page of the Zscaler Admin Console]

[Image: The Upgrade Status tab of the Edit Connector window on the Groups page of the Zscaler Admin Console]

[Image: The Operational Status section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]

[Image: The Upgrade Schedule and Upgrade Information sections on the Upgrade Status tab of the Edit Connectors window on the Groups page of the Zscaler Admin Console]

[Image: The Tunnel Information section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]

[Image: The Location Information section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]

[Image: The Connector Information section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]

[Image: The Forwarding Information section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]

[Image: The Service Information section in the Edit Cloud Connectors window of the Cloud Connector Groups page in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/editing-physical-branch-devices","lastmod":"2026-12-16T10:22Z","nid":"1467031"} -->
## Editing Physical Branch Devices

- Source: https://help.zscaler.com/zero-trust-cloud/editing-physical-branch-devices
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Editing Physical Branch Devices
- Last modified: 2026-12-16T10:22Z
- Summary: How to edit physical branch devices from the Physical Branch Devices page in the Zscaler Admin Console.

After deployment, you can modify physical branch devices.

To edit a physical branch device:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure** > **Branch Connector** > **Appliances Group**.
2. From the [Physical Branch Devices](https://help.zscaler.com/cloud-branch-connector/about-physical-branch-devices) page, locate the group or the individual device you want to modify and click the **Edit** icon.

- Group
- Individual device

1. In the **Edit Physical Branch Device** window: See image.
  - **Software Upgrade Schedule**: Designate a day and time for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades).
  - **Auto Populate DNS Cache**: Click **Enable** to activate advance DNS resolution of the application service fully qualified domain names (FQDNs) or click **Disable** to disable this feature. By processing the response of the DNS queries, Branch Connector builds an IP cache that helps policy match even when the DNS queries do not pass through the device.
  - In the **Tunnel Information** section, configure the following:
    - **ZIA Tunnel Mode**: Select either **Unencrypted** or **DTLS** for the encryption type to be used when forwarding traffic to Internet & SaaS.
    - **Fallback to TLS**: You can only enable this feature if **Unencrypted UDP** or **DTLS** is selected as the **ZIA Tunnel Mode**. Select **Enable** to have the tunnel type automatically switch to **TLS** if the tunnel becomes unhealthy. Select **Disable** to deactivate this feature. This feature is enabled by default.
  - In the **Location Information** section, view the following:
    - **Name**: The name of the Branch Connector group.
    - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) where your Branch Connector was deployed from.
    - **No. of Connectors**: The number of Branch Connectors belonging to the Branch Connector Group.
    - **Connector Names**: The names of the Branch Connectors.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

1. In the **Edit Physical Branch Device** window: See image.
  - **Status**: Select **Enable** or **Disable** to activate or disable the device.
  - **Last Heartbeat Received On**: View the date and time the device last received a heartbeat.
  - **Software Upgrade Schedule**: Designate a day and time for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades). You can view the following information:
    - **Last Upgrade On**: The date and time when the software was last upgraded.
    - **Current Version**: The current version of the software.
    - **Scheduled Version**: The version of the software to update to.
  - **Auto Populate DNS Cache**: Click **Enable** to activate advance DNS resolution of the application service FQDNs or click **Disable** to disable this feature. By processing the response of the DNS queries, Branch Connector builds an IP cache that helps policy match even when the DNS queries do not pass through the device.
  - **Bypass Traffic Forwarding Engine**: Select **Enable** to allow all local and internet-destined traffic to flow without policy validation or content inspection if the policy enforcement engine fails or is stopped for upgrades. When this feature is enabled, you cannot access applications protected by Private Access. Select **Disable** to disable this feature. This feature is disabled by default.
  - **ZIA Tunnel Mode**: View the encryption type to be used when forwarding traffic to Internet & SaaS.
  - **Fallback to TLS**: You can only enable this feature if **Unencrypted UDP** or **DTLS** is selected as the **ZIA Tunnel Mode**. Select **Enable** to have the tunnel type automatically switch to **TLS** if the tunnel becomes unhealthy. Select **Disable** to deactivate this feature. This feature is enabled by default.
  - **Location Information**: View the following:
    - **Name**: The name of the Branch Connector group.
    - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) where your Branch Connector was deployed from.
    - **Connector VM Size**: The size of the the Branch Connector VM.
    - **Configuration Template Name**: The name of the branch configuration template.
  - **Connector Information**: View the following:
    - **Management Outgoing Gateway IP Address**: The default gateway IP address.
    - **Management IP Address**: The IP address of the Branch Connector.
    - **Management DNS Server 1**: The IP address of the primary DNS server.
  - **Forwarding Information**: View the following:
    - **Internal Gateway IP Address**: The gateway IP address.
    - **DNS Server 1**: The IP address of the primary DNS server.
    - **DNS Server 2**: The IP address of the secondary DNS server.
  - **Service Information**: View the following:
    - **Service IP**: The service IP address.
    - **Virtual IP Address**: The virtual IP address.
    - **Load Balancer**: The load balancer IP address.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

[Image: The Edit Physical Branch Device window for a group of devices in the Zscaler Admin Console]

[Image: The Edit Physical Branch Device window for an individual device in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/editing-virtual-branch-devices","lastmod":"2026-12-16T11:13Z","nid":"1467041"} -->
## Editing Virtual Branch Devices

- Source: https://help.zscaler.com/zero-trust-cloud/editing-virtual-branch-devices
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Editing Virtual Branch Devices
- Last modified: 2026-12-16T11:13Z
- Summary: How to edit virtual branch devices from the VM Group page in the Zscaler Admin Console.

After deployment, you can modify virtual branch devices.

To edit a virtual branch device:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure** > **Branch Connector** > **VM Group**.
2. From the [VM Group](https://help.zscaler.com/cloud-branch-connector/about-virtual-branch-devices) page, locate the group or the individual device you want to modify and click the **Edit** icon.

- Group
- Individual device

1. In the **Edit Virtual Branch Device** window: See image.
  - **Software Upgrade Schedule**: Designate a day and time for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades).
  - In the **Tunnel Information** section, configure the following:
    - **ZIA Tunnel Mode**: Select either **Unencrypted** or **DTLS** for the encryption type to be used when forwarding traffic to Internet & SaaS.
    - **Fallback to TLS**: You can only enable this feature if **Unencrypted UDP** or **DTLS** is selected as the **ZIA Tunnel Mode**. Select **Enable** to have the tunnel type automatically switch to **TLS** if the tunnel becomes unhealthy. Select **Disable** to deactivate this feature. This feature is enabled by default.
  - In the **Location Information** section, view the following:
    - **Name**: The name of the Branch Connector group.
    - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) where your Branch Connector was deployed from.
    - **No. of Connectors**: The number of Branch Connectors belonging to the Branch Connector Group.
    - **Connector Names**: The names of the Branch Connectors.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

1. In the **Edit Virtual Branch Device** window: See image.
  - **Status**: Select **Enable** or **Disable** to activate or disable the device.
  - **Last Heartbeat Received On**: View the date and time the device last received a heartbeat.
  - **Software Upgrade Schedule**: Designate a day and time for periodic software updates. To learn more, see [Managing Cloud & Branch Connector Upgrades](https://help.zscaler.com/cloud-branch-connector/managing-cloud-branch-connector-upgrades). You can view the following information:
    - **Last Upgrade On**: The date and time when the software was last upgraded.
    - **Current Version**: The current version of the software.
    - **Scheduled Version**: The version of the software to update to.
  - **ZIA Tunnel Mode**: View the encryption type to be used when forwarding traffic to Internet & SaaS.
  - **Fallback to TLS**: You can only enable this feature if **Unencrypted UDP** or **DTLS** is selected as the **ZIA Tunnel Mode**. Select **Enable** to have the tunnel type automatically switch to **TLS** if the tunnel becomes unhealthy. Select **Disable** to deactivate this feature. This feature is enabled by default.
  - **Location Information**: View the following:
    - **Name**: The name of the Branch Connector group.
    - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) where your Branch Connector was deployed from.
    - **Connector VM Size**: The size of the the Branch Connector VM.
    - **Provisioning Template Name**: The name of the branch configuration template.
  - **Connector Information**: View the following:
    - **Management Outgoing Gateway IP Address**: The default gateway IP address.
    - **Management IP Address**: The IP address of the Branch Connector.
    - **Management DNS Server 1**: The IP address of the primary DNS server.
  - **Forwarding Information**: View the following:
    - **Internal Gateway IP Address**: The gateway IP address.
    - **DNS Server 1**: The IP address of the primary DNS server.
  - **Service Information**: View the following:
    - **Service IP**: The service IP address.
    - **Virtual IP Address**: The virtual IP address.
    - **Load Balancer**: The load balancer IP address.
2. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

[Image: The Edit Virtual Branch Device window for a group of devices in the Zscaler Admin Console]

[Image: The Edit Virtual Branch Device window for an individual device in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/editing-zero-trust-branch-devices","lastmod":"2026-12-15T15:19Z","nid":"1483146"} -->
## Editing Zero Trust Branch Devices

- Source: https://help.zscaler.com/zero-trust-cloud/editing-zero-trust-branch-devices
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Editing Zero Trust Branch Devices
- Last modified: 2026-12-15T15:19Z
- Summary: Information on how to edit Zero Trust Branch Devices in the Zscaler Admin Console.

Modifying Zero Trust Branch Devices is one of the tasks you can complete after deployment.

To edit a Zero Trust Branch Device:

1. Go to **Administration** > **ZT Devices**.
2. From the [ZT Devices](https://help.zscaler.com/cloud-branch-connector/about-zero-trust-branch-devices) page, locate the device you want to modify and click the **Edit** icon. See image.
3. In the **Edit ZT Device** window: See image.
  - **Device Name**: Enter a name for the Zero Trust Branch Device.
  - **Description (Optional)**: Enter a description for the Zero Trust Branch Device.
  - **Zscaler Initiated On-Demand Support Tunnel**: Select **Enable** to give Zscaler Support control over the tunnel's start and stop. Select **Disable** to not grant Zscaler Support control.
  - **Establish Support Tunnel**: Select **Enable** to allow Zscaler Support to access the Zero Trust Branch Device through the tunnel. Select **Disable** to not grant Zscaler Support access.
4. Click Save and activate the change.

[Image: The Edit icon on the ZT Devices page of the Zscaler Cloud & Branch Connector Admin Portal]

[Image: The Edit ZT Device window in the Zscaler Cloud & Branch Connector Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/editing-zero-trust-gateways","lastmod":"2026-12-16T09:29Z","nid":"1529794"} -->
## Editing Zero Trust Gateways

- Source: https://help.zscaler.com/zero-trust-cloud/editing-zero-trust-gateways
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zero Trust Gateway Management > Editing Zero Trust Gateways
- Last modified: 2026-12-16T09:29Z
- Summary: How to modify the Zero Trust Gateway details from the Cloud Connector Groups page in the Zscaler Admin Console.

Modifying Zscaler Zero Trust Gateway groups or viewing individual Zero Trust Gateways are some of the tasks you can complete after deployment.

To edit or view a Zero Trust Gateway:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Groups**.
2. On the [Cloud Connector Groups](https://help.zscaler.com/cloud-branch-connector/about-cloud-connector-groups) page, on the **Overview** tab, locate the Zero Trust Gateway group or individual Zero Trust Gateway you want to modify or view and click the **Edit** or **View** icon. See image.

- Zero Trust Gateway group
- Individual Zero Trust Gateway

3. In the **Edit Group** window, you can configure or view the following:

- In the **Tunnel Information** section, under **ZIA Tunnel Mode**, select **Unencrypted UDP** or **DTLS**
- In the **Group Information** section, you can view:
  - **Name**: The name of the Zero Trust Gateway group
  - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) from where your Zero Trust Gateway group was deployed

See image.

4. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

In the **Edit Group** window, you can view the following:

- In the **Tunnel Information** section, the **ZIA Tunnel Mode** set as **Unencrypted UDP** or **DTLS**.
- In the **Group Information** section: See image.
  - **Name**: The name of the Zero Trust Gateway
  - **Location Name**: The [location](https://help.zscaler.com/cloud-branch-connector/about-locations) from where your Zero Trust Gateway was deployed

[Image: The Edit and View icon that you can select on the Cloud Connector Groups page for Zero Trust Gateways in the Zscaler Admin Console]

[Image: The Edit Group window displays the Tunnel and Group Information on the Cloud Connector Groups page of the Zscaler Admin Console]

[Image: The Edit Connectors window displays the Tunnel and Location Information on the Cloud Connector Groups page of the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/enabling-remote-assistance","lastmod":"2026-11-23T15:19Z","nid":"1420811"} -->
## Enabling Remote Assistance

- Source: https://help.zscaler.com/zero-trust-cloud/enabling-remote-assistance
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Troubleshooting > Enabling Remote Assistance
- Last modified: 2026-11-23T15:19Z
- Summary: Enabling Remote Assistance in the Zscaler Admin Console.

At times, Zscaler Support might need access to your Zscaler Admin Console for a limited period to troubleshoot issues. Remote assistance allows Zscaler Support to securely and remotely log in to the portal. This can be done with either view-only or full [admin](https://help.zscaler.com/cloud-branch-connector/about-administrator) privileges.

This procedure allows Zscaler Support to access the portal until the specified date.

To enable remote assistance:

1. Log in to the Zscaler Admin Console.
2. Go to **Help**> **Tools & Resources** >**Remote Assistance**.
3. In the **Remote Assistance** window, select your access preferences and **User Name Visibility**.
  - Select **Allow Remote Assistance**, then select **View Only**, **Full Access (Read/Write)**, or both. After enabling your access preferences, select the amount of time you want the access enabled. Zscaler recommends that you select a length of at least one year when choosing view-only access and at least two days when choosing full access.
  - Select **Obfuscate Data** if desired. By default, this is set to off. Admins with [Remote Assistance Management](https://help.zscaler.com/cloud-branch-connector/adding-cloud-connector-roles#remote-assist) enabled for their role can make changes in the **Remote Assistance** window.
4. Click **Save**.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/general-guidelines-nss-feeds-and-feed-formats","lastmod":"2026-11-16T20:06Z","nid":"1420831"} -->
## General Guidelines for NSS Feeds and Feed Formats

- Source: https://help.zscaler.com/zero-trust-cloud/general-guidelines-nss-feeds-and-feed-formats
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > NSS Feeds > Formatting NSS Feeds > General Guidelines for NSS Feeds and Feed Formats
- Last modified: 2026-11-16T20:06Z
- Summary: Guidelines on how to format NSS field outputs in the Zscaler Admin Console.

This article provides guidelines and information about the different feeds and fields that you can include in the Nanolog Streaming Service (NSS) output for the logs.

In the Zscaler Admin Console, enter the desired fields in the Feed Output Formattext box (Data Explorer > Log Streaming > NSS Feeds > Add NSS Feed).

## Guidelines

The following guidelines are intended to help you create useful NSS outputs for your logs. These recommendations vary based on the capabilities of your security information and event management (SIEM) solution.

- Zscaler recommends not including more than 50 fields in the NSS feed to accommodate syslog message size limits. However, if your SIEM is able to ingest larger message sizes, you can configure more than 50.
- The fields must be in the order you want them to appear in the output. Consider using name-value pairs, if your SIEM can support it. Some SIEMs, such as Splunk, can automatically parse name-value formats and auto-detect field names, regardless of the order.
- The Zscaler service hex encodes all non-printable ASCII characters that are in URLs when it sends logs to the NSS. Any URL character that is less than or equal to 0x20, or equal to and above 0x7F, is encoded as `%HH`. This ensures that your SIEM parses the URLs in case they contain control characters. For example, a `\n` character in a URL is encoded as `0A`, and a space is encoded as `%20`.
- Use tabs as field delimiters. Avoid using commas and spaces because they could be in some output values. For example, department names might contain spaces or URLs might contain commas. If you must use commas or other characters as delimiters, enter those characters in the Feed Escape Characterfield when you define an NSS feed. The service encodes the characters that you enter in this field. For example, if you enter a comma, the service encodes it as `%2C`.
- The following special characters generate control outputs:
  - `\t` = Tab
  - `\n` = New line
  - `\r` = Carriage return
- You don't need to add `\n` after the last field to indicate that it's the last entry. The Zscaler service automatically adds a blank line (line feed) after the last field.
- The field names specified are substituted by the corresponding value when NSS sends logs to the SIEM.
  - `%s{<fieldname>}` displays the string name. Example: `%s{time}`
  - `%d{<fieldname>}` prints a number in decimal format. Example: `%d{yyyy}`
  - `%x{<fieldname>}` prints a number in hexadecimal (base-16) format. Example: `%x{recordid}`
  - The following are examples:
    - `"%s{time}"`,`"%s{login}"`,`"%s{proto}"\n` results in a log entry that looks like: `"Mon Sep 10 10:50:46 2012","jdoe@example.com", "HTTP"`
    - `%s{time}\t%s{login}\t%s{proto}\n` results in a log entry that looks like: `Mon Sep 10 10:50:46 2012jdoe@example.comHTTP`
- Field names are case-sensitive.
- Escape special characters with `\`, `{`, `}` or `%`. For example: `%s{login}: \{%s{hostname}\}` generates a log entry similar to the following: `user@example.com: {www.zscaler.com}`
- You can optionally include static text strings in the output. For example: `%s{time} GMT` produces: `Mon Sep 10 10:50:46 2012 GMT`
- You can also specify the padding if you want constant width strings. For example:
  - `%d{hh}:%d{mm}:%d{ss}` produces `21:5:0`
  - `%02d{hh}:%02d{mm}:%02d{ss}` produces `21:05:00`
- You must escape `%` with another `%`
- You can break up a long output format into multiple lines for readability. For example, the following format string:

```
%s{time}\t%s{proto}\t%s{url}\t%s{login}\t%s{dept}\t%s{urlcat}\t%s{urlsupercat}\t%s{urlclass}\t%s{location}\t%s{ua}\n
```

can be specified as:

```
%s{time}\t%s{proto}\t%s{url}\t
%s{login}\t%s{dept}\t
%s{urlcat}\t%s{urlsupercat}\t%s{urlclass}\t
%s{location}\t%s{ua}\n
```

- NSS can buffer logs for at least one hour. If a SIEM goes offline for maintenance or if the connection between the NSS and the SIEM is disrupted, the NSS buffers the logs and sends them when the connection is re-established. There can be a difference between the time the SIEM becomes unavailable and the time that the NSS detects that the SIEM is unavailable. When you configure an NSS feed, you can use the Duplicate Logs option to control the period of time from before the NSS detects the SIEM for which it resends logs. You configure up to 16 NSS feeds for each NSS.

For example, the SIEM went offline at 6:29:00 PM, the NSS detected the lost connection at 6:30:00 PM, and the connection was restored at 6:40:00 PM.

- If Duplicate Logs is set to 5 minutes, the NSS resends the logs from 6:25:00 onward, after the connection is restored. It sends 5 minutes of duplicate logs.
- If Duplicate Logs is disabled, the NSS resends the logs from 6:30:01 onward, after the connection is restored. Each log record has a unique ID stored in the recorded field that is used to discover duplicate logs.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/handling-dns-resolutions-zscaler-branch-connector","lastmod":"2026-11-01T23:53Z","nid":"1446986"} -->
## Handling DNS Resolutions for Zscaler Branch Connector

- Source: https://help.zscaler.com/zero-trust-cloud/handling-dns-resolutions-zscaler-branch-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Virtual Devices > Handling DNS Resolutions for Zscaler Branch Connector
- Last modified: 2026-11-01T23:53Z
- Summary: Information on how Zscaler Branch Connector handles DNS resolution for various traffic forwarding methods.

The following table provides information on how Zscaler Branch Connector handles DNS resolutions for various traffic forwarding methods:

| Traffic Forwarding Method | DNS Resolution Handling |
| --- | --- |
| Private Access (ZPA) Traffic Forwarding | The DNS request arrives at any destination IP address for an FQDN request that matches a Private Access application. Branch Connector intercepts requests and responds with a customer-defined synthetic IP address from the customer-defined [IP pool](https://help.zscaler.com/cloud-branch-connector/about-ip-pool). |
| Internet & SaaS (ZIA) Traffic Forwarding | The DNS request arrives at Branch Connector from a workload configured with a custom DNS server destination IP address (e.g., 8.8.8.8). Branch Connector encapsulates the request with a client source IP and destination DNS IP address (e.g., 8.8.8.8) and forwards the request to Internet & SaaS. You need to configure the Internet & SaaS DNS control and firewall filtering policies to allow the DNS response back to the workload. |
| Direct Traffic Forwarding | The DNS request arrives at Branch Connector from a workload configured with a custom DNS server destination IP address (e.g., 8.8.8.8). Custom traffic forwarding policy matches the client source IP address, the destination IP address (e.g., 8.8.8.8), or network service (UDP 53) with the forwarding action set to direct. Branch Connector forwards this request to the destination IP address, modifying the source IP from the client to its own service IP address (Source NAT). |
| Direct Traffic Forwarding with Global VIP | The DNS request arrives at Branch Connector from a workload configured with a custom DNS server destination that matches a Zscaler [Global Public Service Edge](https://help.zscaler.com/zia/about-global-public-service-edges) IP (e.g., 185.46.212.88). Custom traffic forwarding policy matches the client source IP address, the destination IP address, or network service (UDP 53) with the forwarding action set to direct. Branch Connector performs both source and destination NAT on the DNS request. The source IP is replaced with Branch Connector's own service IP address and the destination IP is replaced with the current DNS server configured on the Branch Connector. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/handling-dns-resolutions-zscaler-cloud-connector","lastmod":"2026-11-30T20:06Z","nid":"1443521"} -->
## Handling DNS Resolutions for Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/handling-dns-resolutions-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Handling DNS Resolutions for Zscaler Cloud Connector
- Last modified: 2026-11-30T20:06Z
- Summary: Information on how Zscaler Cloud Connector handles DNS resolution for various traffic forwarding methods.

The following table provides information on how Zscaler Cloud Connector handles DNS resolutions for various traffic forwarding methods:

| Traffic Forwarding Method | DNS Resolution Handling |
| --- | --- |
| Private Access (ZPA) Traffic Forwarding | The DNS request arrives at any destination IP address for an FQDN request that matches a Private Access application. Cloud Connector intercepts requests and responds with a customer-defined synthetic IP address from the customer-defined [IP pool](https://help.zscaler.com/cloud-branch-connector/about-ip-pool). |
| Internet & SaaS (ZIA) Traffic Forwarding | The DNS request arrives at Cloud Connector from a workload configured with a custom DNS server destination IP address (e.g., 8.8.8.8). Cloud Connector encapsulates the request with a client source IP and destination DNS IP address (e.g., 8.8.8.8) and forwards the request to Internet & SaaS. You need to configure the Internet & SaaS DNS control and firewall filtering policies to allow the DNS response back to the workload. |
| Direct Traffic Forwarding | The DNS request arrives at Cloud Connector from a workload configured with a custom DNS server destination IP address (e.g., 8.8.8.8). The custom traffic forwarding policy matches the client source IP address, the destination IP address (e.g., 8.8.8.8), or network service (UDP 53) with the forwarding action set to direct. Cloud Connector forwards this request to the destination IP address, modifying the source IP from the client to its own service IP address (Source NAT). |
| Direct Traffic Forwarding with Global VIP | The DNS request arrives at Cloud Connector from a workload configured with a custom DNS server destination that matches a Zscaler [Global Public Service Edge](https://help.zscaler.com/zia/about-global-public-service-edges) IP address (e.g., 185.46.212.88). The custom traffic forwarding policy matches the client source IP address, the destination IP address, or network service (UDP 53) with the forwarding action set to direct. Cloud Connector performs both source and destination NAT on the DNS request. The source IP is replaced with Cloud Connector's own service IP address and the destination IP is replaced with the current DNS server configured on the Cloud Connector. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/identifying-zscaler-cloud-connector-version","lastmod":"2026-11-01T23:53Z","nid":"1446981"} -->
## Identifying the Zscaler Cloud Connector Version

- Source: https://help.zscaler.com/zero-trust-cloud/identifying-zscaler-cloud-connector-version
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Identifying the Zscaler Cloud Connector Version
- Last modified: 2026-11-01T23:53Z
- Summary: How to find your Zscaler Cloud Connector version in Amazon Web Services, Microsoft Azure, and Google Cloud Platform.

Zscaler provides automation templates for Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform (GCP). When you deploy Zscaler Cloud Connector, these templates always detect the latest virtual machine (VM) version. Therefore, as long as the latest automation templates are deployed, there is no action required when deploying new VMs. You can locate your current Cloud Connector VM version via AWS, Azure, and GCP.

## Cloud Connector Version Location in AWS

To find the current Cloud Connector version in AWS:

1. In the [AWS Marketplace](https://aws.amazon.com/marketplace/server/configuration?productId=2bc022b8-5d8c-4e13-aadb-ef3483e607fe), on the **Configure this software** page, locate all current and historical marketplace OS/VM versions and corresponding Amazon Machine Images (AMIs) per region to reference after locating your current Cloud Connector version.

See image.

[Image: Software version and AMI ID in the AWS Marketplace]

The latest AMI is listed in the following table and the corresponding AMI in region US West (Oregon) is ami-0c0f8d637a04769ea.

The following table displays information on AWS AMI releases.

- Show table

| **Release Date and Software Version** | **Region** | **AMI ID** |
| --- | --- | --- |
| March 10, 2026: ZS42.1.0 | af-south-1 ap-east-1 ap-east-2 ap-northeast-1 ap-northeast-2 ap-northeast-3 ap-south-1 ap-south-2 ap-southeast-1 ap-southeast-2 ap-southeast-3 ap-southeast-4 ap-southeast-5 ap-southeast-6 ap-southeast-7 ca-central-1 ca-west-1 eu-central-1 eu-central-2 eu-north-1 eu-south-1 eu-south-2 eu-west-1 eu-west-2 eu-west-3 il-central-1 mx-central-1 sa-east-1 us-east-1 us-east-2 us-gov-east-1 us-gov-west-1 us-west-1 us-west-2 | ami-0307c614efc107efb ami-02474fe0157680ff1 ami-0743e8dca59e54a25 ami-050dcee46bfc9084d ami-0d0c830e5914c75d0 ami-09a38ffd4fbcb74b4 ami-0f81f44db0660958d ami-07a69529982d3ca22 ami-06c7a97be9f85a984 ami-06baf3b45411525db ami-0c0def6c61e660b93 ami-0f17154705aed48b9 ami-0bf9a21d891640d7e ami-0b59647bfa09eed03 ami-056ea207a52800af1 ami-04ba31437fc97d475 ami-08114fc14b76c913b ami-0c106db6257247432 ami-07cdd44f5fe0663ed ami-0e7fd4fb40c06d9fd ami-014b3e9336993cd6e ami-0f5cb9e0aa10df3db ami-0d2aa567697d0bdb0 ami-0e5187aa04c9cf2f2 ami-04590e1dcadcd1a8f ami-0072ad592afdc9ef1 ami-0ecefad57ce46b56a ami-0f11d39f662615dee ami-06250a18a536ef3ad ami-01e48c66d55d32fdc ami-0ad9f2c21777c4aee ami-0aae5319cce360ad7 ami-0dd7bd356d8fa67f8 ami-07c8a4afe978a3087 |
| November 14, 2023: ZS6.1.26.1 | af-south-1 ap-east-1 ap-east-2 ap-northeast-1 ap-northeast-2 ap-northeast-3 ap-south-1 ap-south-2 ap-southeast-1 ap-southeast-2 ap-southeast-3 ap-southeast-4 ap-southeast-5 ap-southeast-7 ca-central-1 ca-west-1 eu-central-1 eu-central-2 eu-north-1 eu-south-1 eu-south-2 eu-west-1 eu-west-2 eu-west-3 il-central-1 me-central-1 me-south-1 mx-central-1 sa-east-1 us-east-1 us-east-2 us-gov-east-1 us-gov-west-1 us-west-1 us-west-2 | ami-00d8254321df746be ami-013f35a3c9f27fba3 ami-0a8d5b4a765421d09 ami-09db530e8a9188750 ami-053aaba7da87f6b45 ami-051247562fbb9ac5a ami-04c6288e79a7883b3 ami-051aef3f02a8d3efd ami-065f21da301e8d96a ami-09542f69c793d85a4 ami-0604a711fe7ab5284 ami-002844af91f3d82e7 ami-04a7c4e319cc64ae3 ami-0727ece37d8835ed5 ami-0db146f1dfbaf980f ami-08f15c4da3379c464 ami-077f5afde5dd45597 ami-0268dc3f1e6d44475 ami-065f49d5f21edeadb ami-08569128d44ab587b ami-09cacb41a8a43cf9f ami-06d959ab9b77c3661 ami-0c92ad52846b96010 ami-032d85aa99a447de3 ami-0f9c4f440ae2c5cc2 ami-0dfa25157a3c438a2 ami-0c3ba7d96ad438a4b ami-08d262ed97a1be7f6 ami-07a6cc7800258d6bb ami-0b969f12cad804d72 ami-0066723e47fcaf195 ami-080f636f47e7fcad5 ami-0df466364ff12e8cb ami-090fdc9868aa4bab0 ami-09550ce21fc354d80 |
| October 19, 2023: ZS6.1.26.0 | N/A | N/A |
| January 19, 2023: ZS6.1.24.6 | N/A | N/A |

1. Sign in to the [AWS Management Console](https://zscc-account.signin.aws.amazon.com/console).
2. In the **Search** bar, enter `EC2`. Then, under **Services**, select **EC2**.

See image.

[Image: Selecting EC2 from the AWS Console Search Bar]

1. On the **EC2 Dashboard** page, under **Resources**, select **Instances**. Alternatively, you can select **Instances** from the left-side navigation.

See image.

[Image: Selecting Instances under Resources or from the left-side navigation in the AWS Console]

Selecting **Instances (running)** only shows currently deployed Cloud Connectors. Select **Instances (running)** only if you are searching for the version of a currently deployed Cloud Connector.

1. On the **Instances** page, select the Instance ID of your Cloud Connector.

See image.

[Image: Selecting your Instance ID from the Instances page of the AWS Console]

1. On the **Instance summary** page, select **Details**.

See image.

[Image: Selecting Details from the Instance Summary page of the AWS Console]

1. On the **Details** tab, under **Instance details**, your Cloud Connector version information is displayed in **AMI ID** and **AMI name**.

See image.

[Image: Locating your AMI ID and AMI Name to Identify your Cloud Connector Version in the AWS Console]

A change in network interfaces occurred between releases. In version ZS6.1.24.6, device index 0 is the management interface and device index 1 is the service interface. In version ZS6.1.26.0, device index 0 is the service interface and device index 1 is the management interface.

## Cloud Connector Version Location in Azure

To find the current Cloud Connector version in Azure:

1. Sign in to the [Azure portal](https://portal.azure.com/).
2. In the upper-right corner of the portal, click the **Cloud Shell** icon.

See image.

[Image: Selecting the Cloud Shell icon in Microsoft Azure]

1. From the drop-down menu in the Cloud Shell window, select **PowerShell**.

See image.

[Image: Selecting PowerShell from the drop-down menu of Cloud Shell in Microsoft Azure]

1. Run the following command:

```
az vm image show --urn zscaler1579058425289:zia_cloud_connector:zs_ser_gen1_cc_01:latest
```

See image.

[Image: Entering the command into PowerShell in Microsoft Azure]

1. Note the current Cloud Connector version.

See image.

[Image: Viewing your Cloud Connector version in Microsoft Azure Cloud Shell]

1. Additionally, on the `az vm list -g "resource group name" | grep -A 9 imageReference` line, ensure the `exactVersion` for the currently deployed Cloud Connector appliance matches the previous latest version.

The following table displays information on Azure image releases.

| **Release Date** | **Software Version** |
| --- | --- |
| March 10, 2026 | 42.1.0 |

## Cloud Connector Version Location in GCP

To find the current Cloud Connector version in GCP:

1. Sign in to the Google Admin console.
2. In the **Search (/) for resources, docs, products, and more** field, enter `VM instances`. See image.
3. Click **VM instances**. The **VM instances** page appears.
4. On the **VM instances** page, in the **VM instances** table, click the name of your Cloud Connector. See image.
5. On the **Details** tab, under **Basic information**, your Cloud Connector version information is displayed in the **Boot disk source image** field. See image.

The following table displays information on GCP image releases.

| **Release Date** | **Software Version** |
| --- | --- |
| March 10, 2026 | zs-cc-ga-03092026 |

[Image: Searching for VM instances on the GCP platform]

[Image: Selecting the Cloud Connector name in the VM instances table of the VM instances page in the Google Admin console]

[Image: Locating the Cloud Connector version information from the Boot disk source image field on the Details tab of your Cloud Connector in the GCP console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/installing-zero-trust-sd-wan-devices","lastmod":"2026-12-15T11:48Z","nid":"1468541"} -->
## Installing Zero Trust SD-WAN Devices

- Source: https://help.zscaler.com/zero-trust-cloud/installing-zero-trust-sd-wan-devices
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Physical Devices > Installing Zero Trust SD-WAN Devices
- Last modified: 2026-12-15T11:48Z
- Summary: Information on installing Zero Trust SD-WAN Devices.

Upon receipt of the Zscaler Branch Connector hardware, install your Zero Trust Software-Defined Wide Area Network (SD-WAN) Device according to the instructions provided for gateway and non-gateway (one-arm) mode.

In gateway mode, the Zero Trust SD-WAN Device enables direct, secure access from your private network to other geographically distributed parts of your private network, cloud applications, and the internet over one or more internet service provider (ISP) connections. It can also dynamically determine the best-quality link, forward specific traffic toward that link, and function as a local router. Local devices can communicate without an external router. You can also deploy the hardware device in gateway mode inside of your local area network (LAN) while an existing device connects you to the internet through the wide area network (WAN).

In non-gateway (one-arm) mode, the Zero Trust SD-WAN Device does not connect directly to the ISP. Instead, the Zero Trust SD-WAN Device deploys in the internal network of the organization and provides access from your private network to other geographically distributed parts of your private network, cloud applications, and the internet. Non-gateway (one-arm) mode requires an external router.

## Console Settings

The Zero Trust SD-WAN Device requires an RJ45 interface. To use a DB9 serial connection, you might also need a serial adapter. Configure the serial connection as follows:

- **Baud Rate**: 115200
- **Data Bits**: 8
- **Stop Bits**: 1
- **Parity**: None
- **Flow Control**: XON/XOFF

## Installation Guides

- Zero Trust SD-WAN Device 400 Installation Guide
- Zero Trust SD-WAN Device 600 Installation Guide
- Zero Trust SD-WAN Device 800 Installation Guide

## Reset Button

To press the reset button on the Zero Trust SD-WAN Device, use the tip of a pen or a paper clip. When you press the reset button for 10 seconds, the system LED turns green, and the reset sequence is initiated.

## After Installation

After installation is complete, you can [deploy the Zero Trust SD-WAN Device](https://help.zscaler.com/cloud-branch-connector/deploying-zero-trust-sd-wan-devices).

- Package Contents
- Non-Gateway (One-Arm) Installation
- Gateway Installation

The package contains the following items:

- 1 Zero Trust SD-WAN Device 400
- 1 power adapter
- 19-inch mounting brackets

The following items are not included, but are required for non-gateway (one-arm) installation:

- Minimum of 2 CAT6 Ethernet cables
- Minimum of 3 CAT6 Ethernet cables when deploying with App Connector

The following items are not included, but are required for gateway installation:

- Minimum of 3 CAT6 Ethernet cables
- Maximum of 4 CAT6 Ethernet cables

When deploying in gateway mode, App Connector does not require its own cable.

To install the Zero Trust SD-WAN Device 400:

1. Connect the power adapter. The Zero Trust SD-WAN Device 400 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **1 Gbps OS/Management Port**: Used for device management. On the ZT400 and ZT400 with App Connector devices, connect this cable to the port labeled **1**.
  - **1 Gbps Zscaler Service Port**: Used by the Zscaler service for both incoming and outgoing data traffic. It hosts the IP address of a Zero Trust SD-WAN Device. On the ZT400 device, connect this cable to the port labeled **2**. On the ZT400 with App Connector device, connect this cable to the port labeled **3**.
  - **1 Gbps App Connector Port**: (Optional) Used by App Connector for both incoming and outgoing data traffic. On the ZT400 with App Connector device, connect this cable to the port labeled **2**.
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: The Zero Trust Branch Device 400 cable connections]

To install the Zero Trust SD-WAN Device 400:

1. Connect the power adapter. The Zero Trust SD-WAN Device 400 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **GE1 OS/Management Port 1**: Used for device management. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. You can update the IP configurations in the[Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template). If the DHCP client is enabled on the management interface via the [System Settings in the Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template#GatewaySystemSettings) and it does not receive a DHCP offer, the IP address automatically defaults to 192.168.1.1/24.
  - **GE4 WAN Port 4**: Used by the Zscaler service for both incoming and outgoing data traffic. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. Port 4 is the default WAN port. Ports 2-3 can also be used as a WAN port. You can update the WAN ports and IP configurations in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
  - **LAN Ports**: You can use the remaining ports for LAN ports through which network devices can connect to each other and to the Zscaler service. Configure these ports in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: The Zero Trust Branch Device 400 cable connections when deploying in gateway mode.]

- Package Contents
- Non-Gateway (One-Arm) Installation
- Gateway Installation

The package contains the following items:

- 1 Zero Trust SD-WAN Device 600
- 1 power adapter
- 19-inch mounting brackets

The following items are not included, but are required for non-gateway (one-arm) installation:

- Minimum of 2 CAT6 Ethernet cables
- Minimum of 3 CAT6 Ethernet cables when deploying with App Connector

The following items are not included, but are required for gateway installation:

- Minimum of 3 CAT6 Ethernet cables
- Maximum of 6 CAT6 Ethernet cables

App Connector does not require its own cable when deploying in gateway mode.

To install the Zero Trust SD-WAN Device 600:

1. Connect the power adapter. The Zero Trust SD-WAN Device 600 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **1 Gbps OS/Management Port**: Used for device management. On the ZT600 and ZT600 with App Connector devices, connect this cable to the port labeled **1**.
  - **1 Gbps Zscaler Service Port**: Used by the Zscaler service for both incoming and outgoing data traffic. It hosts the IP address of a Zero Trust SD-WAN Device. On the ZT600 device, connect this cable to the port labeled **2**. On the ZT600 with App Connector device, connect this cable to the port labeled **3**.
  - **1 Gbps App Connector Port**: (Optional) Used by App Connector for both incoming and outgoing data traffic. On the ZT600 with App Connector device, connect this cable to the port labeled **2**.
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: Zero Trust Branch Device 600 with and without App Connector]

To install the Zero Trust SD-WAN Device 600:

1. Connect the power adapter. The Zero Trust SD-WAN Device 600 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **GE1 OS/Management Port 1**: Used for device management. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. You can update the IP configurations in the[Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template). If the DHCP client is enabled on the Management Interface via the [System Settings in the Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template#GatewaySystemSettings) and it does not receive a DHCP offer, the IP address automatically defaults to 192.168.1.1/24.
  - **GE6 WAN Port 6**: Used by the Zscaler service for both incoming and outgoing data traffic. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. Port 6 is the default WAN port. Ports 2-5 can be also be used as a WAN port. You can update the WAN ports and IP configurations in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
  - **LAN Ports**: You can use the remaining ports for LAN ports through which network devices can connect to each other and to the Zscaler service. Configure these ports in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: The Zero Trust Branch Device 600 cable connections when deploying in gateway mode.]

- Package Contents
- Non-Gateway (One-Arm) Installation
- Gateway Installation

The following items are included:

- 1 Zero Trust SD-WAN Device 800
- 1 power adapter
- 19-inch mounting brackets

The following items are not included, but are required for non-gateway (one-arm) installation:

- Minimum of 4 CAT6 Ethernet cables
- Minimum of 5 CAT6 Ethernet cables when deploying with App Connector

The following items are not included, but are required for gateway installation:

- Minimum of 3 CAT6 Ethernet cables
- Maximum of 6 CAT6 Ethernet cables

App Connector does not require its own cable when deploying in gateway mode.

To install the Zero Trust SD-WAN Device 800:

1. Connect the power adapter. The Zero Trust SD-WAN Device 800 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **1 Gbps OS/Management Port**: Used for device management. On the ZT800 and ZT800 with App Connector devices, connect this cable to the port labeled **3.**
  - **3 Gbps Zscaler Service Ports**: Used by the Zscaler service for both incoming and outgoing data traffic. It hosts the IP address of a Zero Trust SD-WAN Device. On the ZT800 device, connect these cables to the ports labeled **5** and **6**. On the ZT800 with App Connector device, connect these cables to the ports labeled **6** and **7.**
  - **1 Gbps Load Balancer Port:**Used to load balance traffic across multiple Branch Connectors. On the ZT800 device, connect this cable to the port labeled **4**. On the ZT800 with App Connector device, connect this cable to the port labeled **5**.
  - **1 Gbps App Connector Port**: (Optional) Used by App Connector for both incoming and outgoing data traffic. On the ZT800 with App Connector device, connect this cable to the port labeled **4**.
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: Zero Trust Branch Device 800 with and without App Connector.]

To install the Zero Trust SD-WAN Device 800:

1. Connect the power adapter. The Zero Trust SD-WAN Device 800 uses universal power supply adapters.
2. Connect the CAT6 Ethernet network cables as shown in the following image.
  - **GE3 OS/Management Port 3**: Used for device management. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. You can update the IP configurations in the[Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template). If the DHCP client is enabled on the Management Interface via the [System Settings in the Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template#GatewaySystemSettings) and it does not receive a DHCP offer, the IP address automatically defaults to 192.168.1.1/24.
  - **GE8 WAN Port 8**: Used by the Zscaler service for both incoming and outgoing data traffic. By default, it receives the IP address from the DHCP client to support Zero Touch Provisioning. Port 8 is the default WAN port. Ports 4-7 can be also be used as a WAN port. You can update the WAN port and IP configurations in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
  - **LAN Ports 5, 6, and 7**: You can use the remaining ports for LAN ports through which network devices can connect to each other and to the Zscaler service. Configure these ports in the [Branch Configuration Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-configuration-template).
3. Press the power button. The LED light on the power button turns red and then turns green. If the device does not turn on, check the adapter connection. If the unit still does not power on, contact Zscaler Support.

[Image: The Zero Trust Branch Device 800 cable connections when deploying in gateway mode.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/managing-cloud-branch-connector-upgrades","lastmod":"2026-12-01T20:06Z","nid":"1446991"} -->
## Managing Cloud & Branch Connector Upgrades

- Source: https://help.zscaler.com/zero-trust-cloud/managing-cloud-branch-connector-upgrades
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Managing Cloud & Branch Connector Upgrades
- Last modified: 2026-12-01T20:06Z
- Summary: Information on Zscaler Cloud & Branch Connector periodic software upgrades.

When Cloud or Branch Connectors are deployed, the software is upgraded to the latest version. The upgrade patch can include OS upgrades and Zscaler software upgrades. OS upgrades do not happen in the same way other packages do. After the latest images are posted in the public cloud for Cloud Connector, you must create new deployments for the OS upgrade. The public cloud for Cloud Connector is hosted in the Zscaler Admin Console for download for Branch Connector virtual machines (VMs). The devices are reprovisioned with the latest images.

## Periodic Upgrades

Cloud and Branch Connectors check for new software versions every week, and if one is available, they upgrade automatically. By default, the upgrade window starts every Sunday at midnight (local time of deployed Cloud or Branch Connector). All connectors in the [Cloud Connector group](https://help.zscaler.com/cloud-branch-connector/about-cloud-connector-groups) or Branch Connector group on the [Virtual Branch Devices](https://help.zscaler.com/cloud-branch-connector/about-virtual-branch-devices) and [Physical Branch Devices](https://help.zscaler.com/cloud-branch-connector/about-physical-branch-devices) pages are updated within a two-hour window. Upgrades for connectors within the Cloud Connector group or Branch Connector group on the [Virtual Branch Devices](https://help.zscaler.com/cloud-branch-connector/about-virtual-branch-devices) and [Physical Branch Devices](https://help.zscaler.com/cloud-branch-connector/about-physical-branch-devices) pages are staggered to prevent service impact. For information on updating the upgrade schedule, see [Editing Cloud Connectors](https://help.zscaler.com/cloud-branch-connector/editing-cloud-connectors), [Editing Virtual Branch Devices](https://help.zscaler.com/cloud-branch-connector/editing-virtual-branch-devices), and [Editing Physical Branch Devices](https://help.zscaler.com/cloud-branch-connector/editing-physical-branch-devices).

## Release Channels

In the cloud provisioning template, you can select Stable, Latest, or Beta as your release channel, which determines the version your deployed Cloud Connector runs on. The Stable release channel is a version that has been widely adopted and proven in real environments. The Latest release channel is a version that allows you to stay up to date with the most recent production release, featuring the latest enhancements and bug fixes. The Beta release channel is a version that allows early access to new features and improvements. This channel might contain bugs and instability. You can manage your Cloud Connector release channels on the Upgrade Manager tab of the Groups page. To learn more, see [About Upgrade Manager](https://help.zscaler.com/cloud-branch-connector/about-upgrade-manager).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/managing-organization-api-keys","lastmod":"2026-12-14T13:01Z","nid":"1420826"} -->
## Managing Organization API Keys

- Source: https://help.zscaler.com/zero-trust-cloud/managing-organization-api-keys
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Administration > API Key Management > Managing Organization API Keys
- Last modified: 2026-12-14T13:01Z
- Summary: How to replace, edit, regenerate, and delete your organization's API key within the Zscaler Admin Console.

After your API subscription is enabled, your organization's cloud service API key is initially provisioned by Zscaler, enabled, and displayed on the API Key Management page along with the base URL.

From this page, you can perform the following tasks:

- Add a New API Key
- Edit the API Key
- Regenerate the API Key
- Delete the API Key

Your API key can be disabled by Zscaler or your service provider. The key can be disabled if your organization exceeds the threshold number of API calls allowed, or the code developed for your organization violates Zscaler's terms and conditions. If this occurs, the ability to add, regenerate, or delete the key is removed and a **Disabled** status appears.

You must contact Zscaler Support or your service provider to re-enable the key.

If your API subscription expires, you still have access to the Cloud & Branch Connector API page, but you are not able to make any modifications. Also, your existing API key is still valid but disabled. It is re-enabled after your subscription is renewed. If this occurs, contact Zscaler Support.

Your organization can only have one API key. You must delete the existing key before you can add a new one.

To add a new API key:

1. Go to **Administration** > **API** > **Legacy API** > **Cloud & Branch Connector API**.
2. Delete the existing key. After the key is removed, the **Add Cloud Service API Key** option becomes available.
3. Click **Add Cloud Service API Key**.

The new API key is immediately valid and displayed in the tab.

After an API key is edited, the action cannot be undone. You cannot edit the Cloud Sandbox Submission API key, but you can delete and re-add a key or regenerate it.

To edit the Cloud Service API key:

1. Go to **Administration** > **API** > **Legacy API** > **Cloud & Branch Connector API**.
2. Click the **Edit** icon.

The **Edit Cloud Service API Key** window appears.

1. In the **Edit Cloud Service API Key** window, enter the **New API Key**. The new key must meet the following requirements:
  - The new key must be alphanumeric (A-Z, a-z, 0-9) and exactly 12 characters in length.
  - The new key cannot be the same as the **Current API Key**.

[Image: Edit Cloud Service API Key in the Zscaler Admin Console]

1. Click **Confirm**.

After confirmation, the old API key is immediately invalidated.

After an API key is regenerated, the action cannot be undone.

To regenerate the Cloud Service API key:

1. Go to **Administration** > **API** > **Legacy API** > **Cloud & Branch Connector API**.
2. Click the **Regenerate**icon.
3. In the confirmation window that appears, click **OK**.

After confirmation, a random key string is immediately generated and the old string is invalidated.

After an API key is deleted, the action cannot be undone.

To delete the API key:

1. Go to **Administration** > **API** > **Legacy API** > **Cloud & Branch Connector API**.
2. Click the **Delete** icon.
3. In the confirmation window that appears, click **OK**.

After confirmation, the key is immediately removed and invalidated.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/modifying-default-dns-control-rule","lastmod":"2026-12-14T20:06Z","nid":"1420546"} -->
## Modifying the Default DNS Control Rule

- Source: https://help.zscaler.com/zero-trust-cloud/modifying-default-dns-control-rule
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Forwarding > DNS Policies > Modifying the Default DNS Control Rule
- Last modified: 2026-12-14T20:06Z
- Summary: How to modify the default DNS Control rule in the Zscaler Admin Console.

The DNS Control policy has a default rule that allows all DNS traffic. The default rule always maintains the lowest precedence. You can modify its actions, but you cannot delete or duplicate it.

To modify the default DNS Control rule:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Cloud > Policy >** **DNS Forwarding**.
2. Navigate to the default rule and click the **Edit**icon.
3. Under **Action**, from the drop-down menu, select an option for the default rule.
  - **Allow**: Allows DNS requests and responses that match the rule.
  - **Block**: Silently blocks all DNS requests and responses that match the rule.
  - **Resolved by ZPA**: Requests the Cloud or Branch Connector to resolve DNS requests using the IP pool. In the **IP Pool**field, you can select the default ZPA IP pool or any other IP pool from the drop-down menu.
  - **Redirect Request**: Redirect all DNS requests and responses to a DNS gateway.
  - **DNS Gateway**: Select a DNS gateway where requests are redirected. This option appears only when you select **Redirect Request**.
4. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/networking-flows-cloud-connector","lastmod":"2026-12-01T20:06Z","nid":"1452806"} -->
## Networking Flows for Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/networking-flows-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Networking Flows for Cloud Connector
- Last modified: 2026-12-01T20:06Z
- Summary: Information on Zscaler Cloud Connector networking flows via traffic forwarding and DNS forwarding.

Every Zscaler Cloud Connector has a minimum of two network interfaces that communicate with the Zscaler cloud for different purposes.

- Management Interface
- Service Interfaces

See image.

A management interface can manage and configure security devices. There are outbound and inbound network flows that operate with a management interface.

The outbound network flows provide:

- Control plane communications with the Zscaler cloud for enrollment, service discovery, log streaming, and software updates
- Retrieval of security credentials from cloud providers
- Control plane DNS resolution
- Control plane Network Time Protocol (NTP) traffic
- Zscaler remote support services

Inbound network flows provide Secure Socket Shell (SSH) access for troubleshooting.

Service interfaces can communicate with devices and services on a network. There are inbound and outbound network flows that operate with service interfaces.

The outbound network flows provide:

- Internet & SaaS (ZIA) forwarding
- Private Access (ZPA) forwarding
- Direct (bypass Zscaler) forwarding
- Data plane DNS resolution

The inbound network flows provide:

- Load balancer health checks
- Workload traffic

For Amazon Web Services (AWS) only, outbound/inbound network flow enables GENEVE Protocol.

## Traffic Forwarding

Cloud Connectors receive traffic from load balancers via the service network interface. They then determine where to send the traffic. There are currently four types of traffic forwarding rule types that you can configure to send traffic to different destinations. To learn more, see [Configuring Traffic Forwarding Rules](https://help.zscaler.com/cloud-branch-connector/configuring-traffic-forwarding-rule).

- Internet & SaaS: Forwards internet-bound traffic that matches a Internet & SaaS rule to Internet & SaaS gateways over a configurable encrypted or unencrypted tunnel.
- Private Access: Forwards the private application traffic that matches a Private Access rule to Private Access over an encrypted tunnel.
- Direct: Bypasses Internet & SaaS/Private Access and forwards traffic directly to the destination server using the Zscaler service IP address.
- Drop: Discards packets matching the Drop rule.
- Local: Allows subnet-to-subnet or virtual private cloud (VPC)/virtual network (VNET)-to-VPC/VNET communication within a region.

See image.

## DNS Forwarding

DNS forwarding operates when workloads are configured to send DNS through Cloud Connectors. However, this is not required in every instance. The following use cases describe cases where DNS is required. To learn more, see [About DNS Policies](https://help.zscaler.com/cloud-branch-connector/about-dns-policies).

- Private Access App Segments Defined by DNS Hostnames, FQDNs, and Domains
- Internet & SaaS DNS Controls
- Synthetic IP Pools

When you deploy Cloud Connector with Private Access, the workload forwards DNS queries to the Cloud Connector to match against Private Access app segments. The Cloud Connector matches the DNS query against known Private Access app segments, and upon a match, the Cloud Connector queries the Zscaler service to obtain a synthetic IP address. The synthetic IP address returns to the workload as the resolved IP.

See image.

DNS queries that do not match with a Private Access app segment can reach a direct traffic forwarding rule. Cloud Connector forwards the DNS query to an upstream DNS server for resolution. The DNS server attempts to resolve the query and responds with the resolved IP address.

See image.

When you are using Internet & SaaS DNS Controls, DNS from workloads forwards through Cloud Connector. When the DNS matches a Internet & SaaS traffic forwarding rule, the DNS query is tunneled to the Internet & SaaS gateway for DNS resolution. The resolved IP is returned to the workload when the Internet & SaaS DNS Control allows it.

See image.

You can configure Cloud Connector DNS rules to allocate Private Access synthetic IP pools based on various criteria. You can configure Cloud Connector DNS and traffic forwarding rules to determine where DNS requests are redirected and forwarded to.

The Zscaler service can support environments with overlapping IP addresses and decouple workloads from the destination application networks using a zero trust networking approach. If you define applications using DNS hostnames or domains in Private Access, the true private IP addresses of the servers are hidden from the requesting workloads through Cloud and Branch Connectors.

The default Private Access IP pool in Zscaler connector tenants is 10.254.0.0/19. Administrators can either change the IP pool to a desired Classless Inter-Domain Routing (CIDR) range or provide different IP pools based on Cloud or Branch Connector locations.

When you register a Cloud or Branch Connector with Zscaler, it learns the private applications defined in the Private Access platform and it is permitted to process via Private Access client forwarding and access policies. When a workload or server makes a DNS query for the application, such as `sharepoint.acme.net`, the Cloud or Branch Connector matches it against the learned application segments. If the query matches a segment, the Cloud or Branch Connector maps or receives a new synthetic IP address from Zscaler to use for this application. The synthetic IP address is returned via the DNS response to the originating workload server, which uses the address for the application traffic. The Zero Trust Exchange (ZTE) polls all App Connectors to determine which can successfully resolve and connect to the requested application.

Zscaler saves the true IP address for troubleshooting and logging purposes, but the workload server never knows what that private IP address is. This arrangement is helpful if the workload and target application are on different networks with IP overlap, such as both applications using 10.10.0.0/24. Because the workload has a synthetic IP address and routes through the Cloud or Branch Connector, you can access the application successfully if policy configuration allows.

The synthetic IP pool must not overlap with any IP addresses used by your IP-based Private Access applications. If there is an IP address overlap, change the ephemeral IP pool range to a non-overlapping space.

See image.

[Image: Traffic forwarding methods of Internet & SaaS, Private Access, Direct, Drop, and Local for Cloud Connector]

[Image: Private Access App Segment DNS Match for Cloud Connector]

[Image: Non-Private Access Match (Direct) for Cloud Connector]

[Image: Private Access Non Match (Internet & SaaS) flows for Cloud Connector]

[Image: Cloud Connector DNS rules configured to allocate Private Access synthetic IP pools]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/nss-feed-output-format-dns-logs","lastmod":"2026-11-01T23:53Z","nid":"1420841"} -->
## NSS Feed Output Format: DNS Logs

- Source: https://help.zscaler.com/zero-trust-cloud/nss-feed-output-format-dns-logs
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > NSS Feeds > Formatting NSS Feeds > NSS Feed Output Format: DNS Logs
- Last modified: 2026-11-01T23:53Z
- Summary: Information about DNS log fields that the Nanolog Streaming Service (NSS) sends to security information and event management (SIEM) systems.

The DNS Nanolog Streaming Service (NSS) feed specifies the data from the DNS logs that the NSS sends to the security information and event management (SIEM) system. You can configure an NSS feed by including one or more fields. The fields and their values display in the NSS feed output.

The following tables display information about the DNS fields and possible values for those fields.

## Date/Time

| Field | Description | Example |
| --- | --- | --- |
| %s{eventtime} | The time and date the transaction happened. This excludes the time zone. | Mon Oct 28 22:55:48 2024 |
| %s{time} | The date and time the event was logged. | Mon Oct 28 22:55:53 2024 |
| %s{tz} | The time zone. This is the same as the time zone you specified when you configured the NSS feed. | GMT |
| %02d{ss} | Second of timestamp (0–59) | 48 |
| %02d{mm} | Minute of timestamp (0–59) | 55 |
| %02d{hh} | Hour of timestamp (0–23) | 22 |
| %02d{dd} | Day of timestamp (1–31) | 28 |
| %02d{mth} | Month of timestamp (1-12) | 10 |
| %04d{yyyy} | Year of timestamp | 2024 |
| %s{mon} | The name of the month | Oct |
| %s{day} | The day of the week | Mon |

## Transaction Action

| Field | Description | Example |
| --- | --- | --- |
| %s{req_rulename} | Name of the rule that was applied to the DNS request | Private Access Resolver |
| %s{req_action} | Name of the action that was applied to the DNS request | REQ_ALLOW REQ_BLOCK |
| %s{res_rulename} | Name of the rule that was applied to the DNS response | Default Connector DNS Rule |
| %s{res_action} | Name of the action that was applied to the DNS response | Allow |

## Transaction Information

| Field | Description | Example |
| --- | --- | --- |
| %d{inbytes} | Number of bytes sent from the server to the client. | 10,000 |
| %d{outbytes} | Number of bytes sent from the client to the server. | 10,000 |
| %s{clt_ip} | The IP address of the user. This can be the internal IP address if it is visible—for example, traffic sent through a GRE tunnel or an internal IP address indicated using XFF. Otherwise, it's the client internet (NAT Public) IP address. | 192.0.2.135 |
| %ld{req_duration} | Duration of the DNS request in milliseconds | 65 |
| %s{resolver} | Server IP address of the request | 203.0.113.200 |
| %ld{recordid} | Unique record identifier for each log | sys_cloud_branch_id |
| %s{location} | Gateway location or sublocation of the source | Headquarters |
| %s{dom_str} | Fully Qualified Domain Name (FQDN) in the DNS request | mail.safemarch.com |
| %s{odom_str} | Obfuscated FQDN in the DNS request |  |
| %s{res_type} | Response type |  |
| %s{resp_val_str} | Response value | 51.xx.192.49 blob.xxz21prdxxxx7a.store.core.windows.net |
| %{oresp_val_str} | Obfuscated response value |  |
| %s{req_type} | DNS record being requested | A record |
| %d{srv_port} | Server port of the request | 80 |
| %d{num_resp} | Number of DNS responses | 52 |
| %s{dns_err} | DNS error, if any | DNS server not available; NXDOMAIN; SERVFAIL |
| %s{protocol} | Protocol used | TCP; UDP; DOH |
| %s{dnsgw_flags} | Flags indicating the DNS Gateway status | PRIMARY_SERVER_RESPONSE_PASS; FO_DEST_ERR |
| %s{dnsgw_slot} | DNS Gateway rule |  |

## Cloud Connector or Branch Connector Information

| Field | Description | Example |
| --- | --- | --- |
| %s{name} | Cloud Connector or Branch Connector name | CC_304 |
| %s{vm_name} | Cloud Connector or Branch Connector virtual machine (VM) name | zs-cc-vpc-xxxx |
| %s{group_name} | Cloud Connector or Branch Connector group name | zs-cc-vpc-xxxx-us-west-2x |
| %s{region_name} | Cloud Connector or Branch Connector region name | (US) West US 2 |
| %s{platform_name} | Cloud Connector or Branch Connector platform name | Azure |
| %s{platformgeo_name} | Cloud Connector or Branch Connector platform geolocation name (availability zone) | San Jose, United States |
| %s{account_id} | AWS account ID, or Azure subscription ID, or GCP project ID | 506xxx032xxx (AWS); f60abxxx-bb7d-43xx-84xx-4axxxx7xxxxx (Azure); gcs-xxx-cc-gcp-project (GCP) |

## Base64 Fields

A SIEM can have parsing issues whenever a string field has nonprintable or delimiter characters. For that reason, the Zscaler service has URL encoding for fields such as `dom_str`. Several other fields have the same parsing issue, but URL encoding is not suitable. Such fields are encoded using Base64.

Turning on Base64 encoding for all supported fields may result in approximately a 20% drop in performance.

The following fields have been added as Base64 fields:

- b64dom_str
- b64resp_val_str

## Hex-Encoded Fields

When the Zscaler service sends logs to the NSS, it hex encodes all nonprintable ASCII characters that are in URLs. Any URL character that is less than or equal to 0x20, or greater than or equal to 0x7F, is encoded as `%HH`. This ensures that your SIEM parses the URLs that contain control characters. For example, a `\n` character in a URL is encoded as `0A`, and a space is encoded as `%20`.

edom_str has been added as a hex-encoded field.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/nss-feed-output-format-event-logs","lastmod":"2026-12-02T07:11Z","nid":"1459131"} -->
## NSS Feed Output Format: Event Logs

- Source: https://help.zscaler.com/zero-trust-cloud/nss-feed-output-format-event-logs
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > NSS Feeds > Formatting NSS Feeds > NSS Feed Output Format: Event Logs
- Last modified: 2026-12-02T07:11Z
- Summary: Information about Event log fields that the Nanolog Streaming Service (NSS) sends to security information and event management (SIEM) systems.

The Event NSS feed specifies the data from the Event logs that the Nanolog Streaming Service (NSS) sends to the security information and event management (SIEM) system. You can configure an NSS feed by including one or more fields. The fields and their values display in the NSS feed output.

Zscaler Cloud Connector or Branch Connector generates the Event logs when a status change occurs for a Cloud Connector or Branch Connector health check, Zscaler service location reachability, a data plane health check, a software upgrade, a control plane health check, or a tunnel to Zscaler service locations.

## Event Log Attributes

Each Event log has date and time, metadata, and event-specific attributes in it. The event-specific attributes depend on the type and severity of the event. Therefore, the values of the attributes change depending on the event type and severity.

There are 9 event-specific attributes in each Event log:

- Attribute 1 Type: The data type for the first event attribute.
- Attribute 1 Value: The value for the first event attribute.
- Attribute 2 Type: The data type for the second event attribute.
- Attribute 2 Value: The value for the second event attribute.
- Attribute 3 Type: The data type for the third event attribute.
- Attribute 3 Value: The value for the third event attribute.
- Attribute 4 Type: The data type for the fourth event attribute.
- Attribute 4 Value: The value for the fourth event attribute.
- Error Code: The error code associated with an event if an error code is available.

The following list shows all the possible Event Type/Severity combinations that can occur:

- ZIA_TUNNEL/Info
- ZIA_TUNNEL/Error
- ZIA_GATEWAY/Warn
- ZIA_GATEWAY/Warn
- ZIA_GATEWAY/Error
- ZIA_GATEWAY/Info
- SVC_HEALTH_CHECK/Info
- SVC_HEALTH_CHECK/Error
- INST_HEALTH_CHECK/Warn
- INST_HEALTH_CHECK/Info
- CONTROL_PLANE/Info
- CONTROL_PLANE/Error
- DATA_PLANE/Info
- DATA_PLANE/Error
- UPGRADE_START/Info
- UPGRADE_END/Info
- UPGRADE_END/Error

- Event Name: ZIA_TUNNEL
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Inactive
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: Tunnel Destination IP Address
- Attribute 4 Value: <Tunnel Destination IP Address>
- Error Code: N/A

- Event Name: ZIA_TUNNEL
- Severity: Error
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Inactive
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: Tunnel Destination IP Address
- Attribute 4 Value: <Tunnel Destination IP Address>
- Error Code: <error_code>

- Event Name: ZIA_GATEWAY
- Severity: Warn
- Attribute 1 Type: Previous State
- Attribute 1 Value: Secondary
- Attribute 2 Type: Current State
- Attribute 2 Value: Primary
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: ZIA_GATEWAY
- Severity: Warn
- Attribute 1 Type: Previous State
- Attribute 1 Value: Primary
- Attribute 2 Type: Current State
- Attribute 2 Value: Secondary
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: ZIA_GATEWAY
- Severity: Error
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Inactive
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: ZIA_GATEWAY
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Inactive
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: Gateway Name
- Attribute 3 Value: <gw_name>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: SVC_HEALTH_CHECK
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Inactive
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: SVC_HEALTH_CHECK
- Severity: Error
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Inactive
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: INST_HEALTH_CHECK
- Severity: Warn
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Degraded
- Attribute 3 Type: Number of active instances
- Attribute 3 Value: <integer>
- Attribute 4 Type: Total instances
- Attribute 4 Value: <integer>
- Error Code: N/A

- Event Name: INST_HEALTH_CHECK
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Degraded
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: Number of active instances
- Attribute 3 Value: <integer>
- Attribute 4 Type: Total instances
- Attribute 4 Value: <integer>
- Error Code: N/A

- Event Name: CONTROL_PLANE
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Inactive
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: <error_code>

- Event Name: CONTROL_PLANE
- Severity: Error
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Inactive
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: DATA_PLANE
- Severity: Info
- Attribute 1 Type: Previous State
- Attribute 1 Value: Inactive
- Attribute 2 Type: Current State
- Attribute 2 Value: Active
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: DATA_PLANE
- Severity: Error
- Attribute 1 Type: Previous State
- Attribute 1 Value: Active
- Attribute 2 Type: Current State
- Attribute 2 Value: Inactive
- Attribute 3 Type: N/A
- Attribute 3 Value: N/A
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: UPGRADE_START
- Severity: Info
- Attribute 1 Type: Current Version
- Attribute 1 Value: <version>
- Attribute 2 Type: New Version
- Attribute 2 Value: <version_1>
- Attribute 3 Type: Package Name
- Attribute 3 Value: <janus>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: UPGRADE_END
- Severity: Info
- Attribute 1 Type: Current Version
- Attribute 1 Value: <version>
- Attribute 2 Type: Upgrade Status
- Attribute 2 Value: Success for Info, Fail for Error
- Attribute 3 Type: Package Name
- Attribute 3 Value: <janus/edgeconnector>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

- Event Name: UPGRADE_END
- Severity: Error
- Attribute 1 Type: Current Version
- Attribute 1 Value: <version>
- Attribute 2 Type: Upgrade Status
- Attribute 2 Value: Success for Info, Fail for Error
- Attribute 3 Type: Package Name
- Attribute 3 Value: <janus/edgeconnector>
- Attribute 4 Type: N/A
- Attribute 4 Value: N/A
- Error Code: N/A

The following tables display information about the Event fields and possible values for those fields.

## Date/Time

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %d{inteventtime} | Event time in epoch format | 1687170925 |
| %d{abstime} | Event time if logs are delayed | 0 |
| %s{time} | Time at which events are generated | Mon Oct 14 03:35:25 2024 |
| %s{tz} | Time zone specified when configuring the NSS feed | GMT |
| %02d{ss} | Second of timestamp (0–59) | 25 |
| %02d{mm} | Minute of timestamp (0–59) | 35 |
| %02d{hh} | Hour of timestamp (0-23) | 03 |
| %02d{dd} | Day of timestamp (1–31) | 14 |
| %02d{mth} | Month of timestamp (1-12) | 10 |
| %04d{yyyy} | Year of timestamp | 2024 |
| %s{day} | Name of the day | Mon |
| %s{mon} | Name of the month | Oct |
| %s{rtime} | Log time at which NSS receives the logs | Mon Oct 14 03:35:28 PDT 2024 |
| %s{rmon} | Name of the month | Oct |

## Metadata

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{company} | Company name | Test2 |
| %s{location} | Location name | TempLoc |
| %s{name} | Cloud Connector or Branch Connector name | Instance 5 |
| %s{vm_name} | Cloud Connector or Branch Connector virtual machine (VM) name | zs-cc-vps-xxxx |
| %s{group_name} | Cloud Connector or Branch Connector group name | zs-cc-vpc-xxxx-us-east-2-x |
| %s{platform_name} | Cloud Connector or Branch Connector platform name | AWS |
| %s{platformgeo_name} | Cloud Connector or Branch Connector platform geolocation name | Columbus, United States |
| %s{region_name} | Region name | vk_location-us-east-2-x |
| %s{connector_type} | The type of connector | CC |
| %s{event_name} | Event type | VM_HEALTH; ZIA_TUNNEL; ZIA_GW; SVC_HEALTH_CHK; INST_HEALTH_CHK; CTL_PLANE; DATA_PLANE; UPGRADE_ST; UPGRADE_END |
| %s{category} | Category | TRAFF_FWD; CONN_VM; CONN_INST |
| %s{severity} | Severity | ERR; INFO; WARN |

## Events

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{attr1_name}, %s{attr1_val} | Attribute 1 name, Attribute 1 string value | prev_state, Inactive |
| %s{attr2_name},%s{attr2_val} | Attribute 2 name, Attribute 2 string value | curr_state, Active |
| %s{attr3_name}, %s{attr3_val} | Attribute 3 name, Attribute 3 string value | gid, 613x53 |
| %s{attr4_name}, %s{attr4_val} | Attribute 4 name, Attribute 4 string value | gwip, 192.0.2.1 |
| %s{error_code} | Error code (if any) | None |
| %s{account_id} | Account ID (alphanumeric string) | subscription_id2 |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/nss-feed-output-format-metrics-logs","lastmod":"2026-12-11T15:45Z","nid":"1459136"} -->
## NSS Feed Output Format: Metrics Logs

- Source: https://help.zscaler.com/zero-trust-cloud/nss-feed-output-format-metrics-logs
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > NSS Feeds > Formatting NSS Feeds > NSS Feed Output Format: Metrics Logs
- Last modified: 2026-12-11T15:45Z
- Summary: Information about Metrics log fields that the Nanolog Streaming Service (NSS) sends to security information and event management (SIEM) systems.

The Metrics Nanolog Streaming Service (NSS) feed specifies the data from the Metrics logs that the NSS sends to the security information and event management (SIEM) system. You can configure an NSS feed by including one or more fields. The fields and their values display in the NSS feed output.

There are three types of Metrics logs that each Zscaler Cloud Connector or Branch Connector generates:

- **VM**: Metrics that are applicable at the virtual machine (VM) level.
- **Instance**: Metrics that are applicable at the level of an individual data-processing instance. There are multiple data-processing instances in a single Cloud Connector or Branch Connector.
- **Resource**: Metrics that are applicable at an individual resource level. There are physical and logical resources in a Cloud Connector or Branch Connector that all data-processing instances use.

The following tables display information about the Metrics fields and possible values for those fields.

## VM

VM Metrics logs are applicable to an entire Cloud Connector or Branch Connector VM. These metrics are collected at one-minute intervals. There is one log line per minute for each Cloud Connector or Branch Connector.

### Date/Time

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{tz} | The time zone. This is the time zone you specified when you configured the NSS feed. | GMT |
| %s{time} | Time at which events are generated | Thu Nov 14 11:39:59 2024 |
| %s{eventtime} | The time and date of the transaction. This excludes the time zone. | Thu Nov 14 11:39:59 2024 |
| %d{inteventtime} | Event time in epoch format | 1691667599 |
| %02d{ss} | Second of timestamp (0–59) | 59 |
| %02d{mm} | Minute of timestamp (0–59) | 39 |
| %02d{hh} | Hour of timestamp (0–23) | 11 |
| %02d{dd} | Day of timestamp (1–31) | 14 |
| %02d{mth} | Month of timestamp (1-12) | 11 |
| %04d{yyyy} | Year of timestamp | 2024 |
| %s{day} | Name of the day | Thu |
| %s{mon} | Name of the month | Nov |
| %s{rtime} | Log time at which NSS receives logs | Thu Aug 14 11:40:33 2024 |
| %02d{rss} | Second of timestamp (0–59) | 33 |
| %02d{rmm} | Minute of timestamp (0–59) | 40 |
| %02d{rhh} | Hour of timestamp (0–23) | 11 |
| %02d{rdd} | Day of timestamp (1–31) | 14 |
| %02d{rmth} | Month of stamp (1-12) | 11 |
| %04d{ryyyy} | Year of timestamp | 2024 |
| %s{rday} | Name of the day | Thu |
| %s{rmon} | Name of the month | Nov |

### Metadata

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{recordid} | Unique record identifier for each log | sys_cloud_branch_id |
| %s{location} | Location name | bc-location-0 |
| %s{group_name} | Group name | bc-group-0 |
| %s{vm_name} | VM name | bc-group-0-VM-yVIbR |
| %s{platform_name} | Platform name | VMware ESXi |
| %s{platformgeo_name} | Platform geolocation name (Cloud Connector only) | N/A |
| %s{region_name} | Region name (Cloud Connector only) | N/A |
| %s{connector_type} | Connector type | Branch Connector |
| %d{resourceno} | Resource number |  |

### Metrics

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{syscpu} | VM system CPU | 0.09% |
| %s{cpu} | VM overall CPU | 0.21% |
| %s{sendbytes} | Total sent bytes | 11366860611 |
| %s{rcvdbytes} | Total received bytes | 9373237430 |
| %s{totalmem} | Total memory in bytes | 29290921984 |
| %s{memutil} | System memory utilized | 2746220544 |
| %s{totthroughput} | Total throughput in bytes per second | 8978 |
| %s{mgmtcpu} | Control Plane CPU | 0.04% |
| %s{mgmtmem} | Control Plane Memory | 2929092 |
| %s{nodata} | Data not available | True/False |

VM NSS feeds consist of all metrics at the VM level, such as CPU and memory. You can use the VM-level Metrics logs to monitor resource usage at the VM level. For example, you can configure alerts on the SIEM side to monitor the CPU or memory utilization when they cross a defined threshold.

## Instance

Each Cloud Connector or Branch Connector has between one and three data-processing instances, depending on the form factor. This feed is used for metrics specific to a data-processing instance. These metrics are collected at one-minute intervals. There is one log line per minute for each data-processing instance.

### Date/Time

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{tz} | The time zone. This is the time zone you specified when you configured the NSS feed. | GMT |
| %s{time} | Time at which events are generated | Thu Nov 14 11:39:59 2024 |
| %s{eventtime} | The time and date of the transaction. This excludes the time zone. | Thu Nov 14 11:39:59 2024 |
| %d{inteventtime} | Event time in epoch format | 1691667599 |
| %02d{ss} | Second of timestamp (0–59) | 59 |
| %02d{mm} | Minute of timestamp (0–59) | 39 |
| %02d{hh} | Hour of timestamp (0–23) | 11 |
| %02d{dd} | Day of timestamp (1 –31) | 14 |
| %02d{mth} | Month of timestamp (1-12) | 11 |
| %04d{yyyy} | Year of timestamp | 2024 |
| %s{day} | Name of the day | Thu |
| %s{mon} | Name of the month | Nov |
| %s{rtime} | Log time at which NSS receives logs | Thu Nov 14 11:40:33 2024 |
| %02d{rss} | Second of timestamp (0–59) | 33 |
| %02d{rmm} | Minute of timestamp (0–59) | 40 |
| %02d{rhh} | Hour of timestamp (0–23) | 11 |
| %02d{rdd} | Day of timestamp (1–31) | 14 |
| %02d{rmth} | Month of timestamp (1-12) | 11 |
| %04d{ryyyy} | Year of timestamp | 2024 |
| %s{rday} | Name of the day | Thu |
| %s{rmon} | Name of the month | Nov |

### Metadata

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{recordid} | Unique record identifier for each log | sys_cloud_branch_id |
| %s{location} | Location name | bc-location-0 |
| %s{group_name} | Group name | bc-group-0 |
| %s{vm_name} | VM name | bc-group-0-VM-yVIbR |
| %s{platform_name} | Platform name | VMware ESXi |
| %s{platformgeo_name} | Platform geolocation name | N/A |
| %s{region_name} | Region name | N/A |
| %s{connector_type} | Connector type | Branch Connector |
| %s{instance_name} | Instance name | bc-group-0-VM-y; VIbR_INSTANCE_1_3jHxn |

### Metrics

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{icpu} | CPU utilization for the data-processing instance | 0.12 |
| %s{imem} | Memory utilization for the data-processing instance | 2746220544 |
| %s{ithroughput_tx} | Throughput in bytes per second for the data transferred out from the instance | 2685 |
| %s{ithroughput_rx} | Throughput in bytes per second for the data that the instance received | 3434 |
| %s{ziathroughput_tx} | Throughput in bytes per second for the data sent to Internet & SaaS from the instance | 1542 |
| %s{ziathroughput_rx} | Throughput in bytes per second for the data that the instance received from Internet & SaaS | 2658 |
| %s{nodata} | Data not available | False |

Instance NSS feeds contain metrics at the instance level. Users can monitor the instance-level resource usage, such as the CPU, memory, and throughput. There is also a `%s{nodata}` field, which is set to `True` when no data is available. This value indicates an issue on the connector instance service in which the metrics samples were not collected.

## Resource

Each Cloud Connector or Branch Connector has physical or logical resources, such as disk partitions and Network Interface Cards (NICs). Resources are used for metrics specific to a resource. These metrics are collected at one-minute intervals. There is one log line per minute for each resource.

The log line for each resource type has a set of applicable metrics. Metrics that are not applicable to that resource are set to zero or absent from the log line. The applicable set of metrics depends on the resource type.

### Date/Time

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{tz} | The time zone. This is the time zone you specified when you configured the NSS feed. | GMT |
| %s{time} | Time at which events are generated | Thu Nov 14 11:39:59 2024 |
| %s{eventtime} | The time and date of the transaction. This excludes the time zone. | Thu Nov 14 11:40:01 2024 |
| %d{inteventtime} | Event time in epoch format | 1691667599 |
| %02d{ss} | Second of timestamp (0–59) | 59 |
| %02d{mm} | Minute of timestamp (0–59) | 39 |
| %02d{hh} | Hour of timestamp (0–23) | 11 |
| %02d{dd} | Day of timestamp (1–31) | 14 |
| %02d{mth} | Month of timestamp (1-12) | 11 |
| %04d{yyyy} | Year of timestamp | 2024 |
| %s{day} | Name of the day | Thu |
| %s{mon} | Name of the month | Nov |
| %s{rtime} | Log time at which NSS receives logs | Thu Nov 14 11:40:33 2024 |
| %02d{rss} | Second of timestamp (0–59) | 33 |
| %02d{rmm} | Minute of timestamp (0–59) | 40 |
| %02d{rhh} | Hour of timestamp (0–23) | 11 |
| %02d{rdd} | Day of timestamp (1–31) | 14 |
| %02d{rmth} | Month of timestamp (1-12) | 11 |
| %04d{ryyyy} | Year of timestamp | 2024 |
| %s{rday} | Name of the day | Thu |
| %s{rmon} | Name of the month | Nov |

### Metadata

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %d{recordid} | Unique record identifier for each log | sys_cloud_branch_id |
| %s{location} | Location name | bc-location-0 |
| %s{group_name} | Group name | bc-group-0 |
| %s{vm_name} | VM name | bc-group-0-VM-yVIbR |
| %s{platform_name} | Platform name | VMware ESXi |
| %s{platformgeo_name} | Platform geolocation name (Cloud Connector only) | N/A |
| %s{region_name} | Region name (Cloud Connector only) | N/A |
| %s{connector_type} | Connector type | Branch Connector |
| %s{resourcename} | Resource name | FS_ufs_/sc_/dev/vtbd1p1 |

### Metrics

| **Field** | **Description** | **Example** |
| --- | --- | --- |
| %s{rdiskutil} | Resource disk utilized | 30.37% |
| %s{rdiskused} | Disk space used in bytes | 87193907200 |
| %s{rdiskfree} | Disk space free in bytes | 224806400000 |

Resource NSS feeds consist of metrics at the resource level. For example, a resource can be a disk partition. You can set up your SIEM to monitor the usage of disk partitions and send notifications when necessary. Resource Metrics are present in the feed if that counter is applicable to the resource type to which the metric is published. For example, metrics related to disk usage are available for the disk resource type.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/nss-feed-output-format-session-logs","lastmod":"2026-11-01T23:53Z","nid":"1420836"} -->
## NSS Feed Output Format: Session Logs

- Source: https://help.zscaler.com/zero-trust-cloud/nss-feed-output-format-session-logs
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > NSS Feeds > Formatting NSS Feeds > NSS Feed Output Format: Session Logs
- Last modified: 2026-11-01T23:53Z
- Summary: Information about the Session fields that the Nanolog Streaming Service (NSS) sends to security information and event management (SIEM) systems.

The Session Nanolog Streaming Service (NSS) feed specifies the data from the Session logs that the NSS sends to the security information and event management (SIEM) system. You can configure an NSS feed by including one or more fields. The fields and their values display in the NSS feed output.

The following tables display information about the Session fields and possible values for those fields.

## Date/Time

| Field | Description | Example |
| --- | --- | --- |
| %s{time} | The log time (i.e., when the NSS logs a transaction) | Tue Nov 12 22:55:48 2024 |
| %s{eventtime} | The time and date of the transaction. This excludes the time zone. | Tue Nov 12 22:55:48 2024 |
| %s{tz} | The time zone. This is the same as the time zone you specified when you configured the NSS feed. | GMT |
| %02d{ss} | Second of timestamp (0–59) | 48 |
| %02d{mm} | Minute of timestamp (0–59) | 55 |
| %02d{hh} | Hour of timestamp (0–23) | 22 |
| %02d{dd} | Day of timestamp (1–31) | 12 |
| %02d{mth} | Month of timestamp (1-12) | 11 |
| %04d{yyyy} | Year | 2024 |
| %s{mon} | The name of the month | Nov |
| %s{day} | The day of the week | Tue |

## Client Information

| Field in Logs | Description | Example |
| --- | --- | --- |
| %s{clt_dst_name} | Client destination host name | Hostname |
| %s{oclt_dest_name} | Obfuscated client destination host name |  |
| %s{clt_src_ip} | Client source IPv4 address. For aggregated sessions, this is the client source IP address of the last session in the aggregate. | 192.0.2.6 |
| %d{clt_src_port} | Client source port. For aggregated sessions, this is the client source port of the last session in the aggregate. | 22 |
| %s{clt_dst_ip} | Client destination IPv4 address. For aggregated sessions, this is the client destination IP address of the last session in the aggregate. | 192.0.2.184 |
| %d{clt_dst_port} | Client destination port. For aggregated sessions, this is the client destination port of the last session in the aggregate. | 80 |
| %s{fwdtypename} | Traffic forwarding method used to send the traffic to the firewall | L2 tunnel |
| %s{zapptunname} | Zscaler Client Connector tunnel name used to send the traffic to the firewall |  |

## Server Information

| Field in Logs | Description | Example |
| --- | --- | --- |
| %d{srv_dst_port} | Server destination port. For aggregated sessions, this is the server destination port of the last session in the aggregate. | 443 |
| %d{gw_dst_port} | Gateway destination port | 443 |
| %d{zia_src_port} | Internet & SaaS source port | 443 |
| %s{srv_dst_ip} | Server destination IPv4 address. For aggregated sessions, this is the server destination IP address of the last session in the aggregate. | 203.0.113.199 |
| %s{gw_name} | Gateway name | FWD_1 |
| %s{ogw_name} | Obfuscated gateway name |  |
| %s{gw_dst_ip} | Gateway destination IPv4 address | 203.0.113.1 |
| %s{zia_src_ip} | Internet & SaaS source IPv4 address | 198.51.100.48 |
| %s{srv_src_ip} | Server source IPv4 address. For aggregated sessions, this is the server source IP address of the last session in the aggregate. | 203.0.113.64 |
| %d{srv_src_port} | Server source port. For aggregated sessions, this is the server source port of the last session in the aggregate. | 22 |
| %s{srv_ip_country} | Abbreviated code of the country of the server IP address | USA |

## Session Information

| Field | Description | Example |
| --- | --- | --- |
| %ld{session_duration} | Session duration in milliseconds | 600,000 |
| %d{num_sess} | Number of sessions | 36 |
| %d{num_aggr_sess} | Number of sessions that were aggregated | 5 |
| %s{aggrname} | Type of aggregation |  |

## Forwarding Control

| Field | Description | Example |
| --- | --- | --- |
| %s{rdrrulename} | Name of redirect rule that was applied to the transaction | FWD_Rule_1 |
| %s{ordrrulename} | Obfuscated redirect rule name |  |
| %s{self_rulename} | Cloud Connector or Branch Connector self-rule name that was applied to the transaction | CONNECTOR_SELF |
| %s{oself_rulename} | Obfuscated Cloud Connector or Branch Connector self rule name | AVG |

## Transaction Information

| Field | Description | Example |
| --- | --- | --- |
| %ld{clt_tx_bytes} | Number of bytes sent from the server to the client | 10,000 |
| %ld{clt_rx_bytes} | Number of bytes sent from the client to the server | 10,000 |
| %s{nw_service} | The network service that was used | HTTP |
| %s{traffic_type} | Traffic type | INTERNAL |
| %s{clt_nw_protocol} | Client network protocol | TCP |
| %s{srv_nw_protocol} | Server network protocol | TCP |
| %s{zia_gw_protocol} | Internet & SaaS gateway protocol |  |
| %s{zpa_appseg} | Private Access application segment | Any |

## Cloud & Branch Connector Information

| Field | Description | Example |
| --- | --- | --- |
| %s{name} | Cloud Connector or Branch Connector name | CC_304 |
| %s{vm_name} | Cloud Connector or Branch Connector virtual machine (VM) name | zs-cc-vpc-xxxx |
| %s{group_name} | Cloud Connector or Branch Connector group name | zs-cc-vpc-xxxx-us-west-2x |
| %s{region_name} | Cloud Connector or Branch Connector region name | (US) West US 2 |
| %s{location} | Cloud Connector or Branch Connector location | Headquarters |
| %s{platform_name} | Cloud Connector or Branch Connector platform name | Azure |
| %s{platformgeo_name} | Cloud Connector or Branch Connector platform geolocation name (availability zone) | San Jose, United States |
| %s{account_id} | Amazon Web Services (AWS) account ID, Microsoft Azure subscription ID, or Google Cloud Platform (GCP) project ID | 506xxx032xxx (AWS); f60abxxx-bb7d-43xx-84xx-4axxxx7xxxxx (Azure); gcs-xxx-cc-gcp-project (GCP) |

## Base64 Fields

A SIEM can have parsing issues whenever a string field has nonprintable or delimiter characters. For that reason, the Zscaler service has URL encoding for fields such as `clt_dst_name`. There are several other fields that have the same parsing issue, but URL encoding is not suitable. Such fields are encoded using Base64.

Turning on Base64 encoding for all supported fields may result in approximately a 20% drop in performance.

The following fields have been added as Base64 fields:

- b64clt_dst_name
- b64gw_name
- b64rdrrulename
- b64self_rulename

## Hex-Encoded Fields

When the Zscaler service sends logs to the NSS, it hex encodes all nonprintable ASCII characters that are in URLs. Any URL character that is less than or equal to 0x20, or greater than or equal to 0x7F, is encoded as `%HH`. This ensures that your SIEM can parse the URLs that contain control characters. For example, a `\n` character in a URL is encoded as `%0A`, and a space is encoded as `%20`.

- eclt_dst_name
- egw_name
- erdrrulename
- eself_rulename
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/registering-endpoint-amazon-web-services","lastmod":"2026-12-16T10:09Z","nid":"1519146"} -->
## Registering an Endpoint in Amazon Web Services

- Source: https://help.zscaler.com/zero-trust-cloud/registering-endpoint-amazon-web-services
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zero Trust Gateway Management > AWS Zero Trust Gateway Management > Registering an Endpoint in Amazon Web Services
- Last modified: 2026-12-16T10:09Z
- Summary: Information on how to register an endpoint in Amazon Web Services (AWS).

Zero Trust Gateways allow you to register an endpoint in Amazon Web Services (AWS). Registering your endpoint with the Zscaler service allows you to route and secure your traffic to the Zero Trust Exchange (ZTE).

After you [add an AWS Zero Trust Gateway](https://help.zscaler.com/cloud-branch-connector/adding-amazon-web-services-zero-trust-gateway), you can use the service address to register the endpoint.

- 1. Copy and save the endpoint service name.
- 2. Register an endpoint.
- 3. Configure the route table.

To copy the endpoint service name:

1. In the Zscaler Admin Console, from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Cloud** > **Zero Trust Gateway** > **AWS**.
2. On the **AWS** Zero Trust Gateway page, select your gateway by clicking its name. See image.
3. On the **Overview** tab, copy and save the **Endpoint Service Name**. You use it when creating an endpoint in AWS. See image.

To register an endpoint:

1. Sign in to the AWS Management Console.
2. Click **VPC**. The **VPC dashboard** appears. Endpoints are deployed in the virtual private cloud (VPC). If you want to use centralized deployment, use the transit gateway. To learn more, refer to the [AWS documentation](https://aws.amazon.com/blogs/networking-and-content-delivery/centralized-inspection-architecture-with-aws-gateway-load-balancer-and-aws-transit-gateway/).
3. On the **VPC dashboard**, from the left-side navigation, under **PrivateLink and Lattice**, select **Endpoints**. See image.
4. On the **Endpoints** page, click **Create endpoint**. See image.
5. On the **Create endpoint** page, configure the following: See image.
  1. In the **Endpoint settings** section:
    - **Name tag**: Enter a name for your endpoint.
    - **Type**: Select **Endpoint services that use NLBs and GWLBs**.
6. In the **Services** section: See image.
  - **Service name**: Paste the **Endpoint Service Name** from the Zscaler Admin Console and click **Verify service**.
  - **Service Region**: Leave this setting unchanged.
7. In the **Network settings** section, under **VPC**, from the **Select a VPC** drop-down menu, select the VPC where you want to deploy the endpoint. See image.
8. In the **Subnets** section, select the **Availability Zone** where you want to deploy the endpoint by selecting the checkbox next to the name of the **Availability Zone**. See image.
9. In the **Tags** section, leave the settings unchanged.
10. Click **Create endpoint**.

The endpoint is deployed.

After deploying the endpoint, you must route traffic through it. Traffic passes through the Zero Trust Gateway. To configure the route table, navigate to the **Route tables** page and click **Edit routes** to configure the following:

- **Destination**: (Optional) Enter an IP address.
- **Target**: From the drop-down menu, select **Gateway Load Balancer Endpoint**. Under the **Gateway Load Balancer Endpoint** field, in the drop-down menu, select your endpoint.

Click **Save changes**.

See image.

[Image: Selecting Endpoints under PrivateLink and Lattice on the VPC dashboard page of the AWS Management Console]

[Image: Selecting Create endpoint on the Endpoints page of the AWS Management Console. On this page, there is a table with columns for Name, VPC endpoint ID, Endpoint type, Status, Service name, and Service network. In the upper-right corner, there is a drop-down menu labeled "Actions" and an orange button labeled "Create endpoint."]

[Image: Configuring settings in the Endpoint settings section of the Create endpoint page in the AWS Management Console]

[Image: Pasting the Service name in the Service settings section of the Create endpoint page in the AWS Management Console]

[Image: Selecting your VPC from the Network settings section of the Create endpoint page in the AWS Management Console]

[Image: A table in the AWS Management Console with checkboxes and columns labeled Availability Zone, Subnet ID, Designate IP addresses, IPv4 address, and IPv6 address. The checkbox for the first line of the table is selected.]

[Image: The Edit routes page with columns labeled Destination, Target, Status, and Propagated in the AWS Management Console.]

[Image: Selecting your AWS Zero Trust Gateway name from the AWS page in the Zscaler Admin Console]

[Image: Copying and saving the Endpoint Service Name on the Overview tab of your gateway in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/registering-virtual-private-cloud-google-cloud-platform-zero-trust-gateway","lastmod":"2026-12-02T06:06Z","nid":"1542803"} -->
## Registering a Virtual Private Cloud with the Google Cloud Platform Zero Trust Gateway

- Source: https://help.zscaler.com/zero-trust-cloud/registering-virtual-private-cloud-google-cloud-platform-zero-trust-gateway
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zero Trust Gateway Management > GCP Zero Trust Gateway Management > Registering a Virtual Private Cloud with the Google Cloud Platform Zero Trust Gateway
- Last modified: 2026-12-02T06:06Z
- Summary: Information on how to register your virtual private cloud (VPC) with the Google Cloud Platform (GCP) Zero Trust Gateway.

This article instructs you on how to route traffic from your Google Cloud virtual private cloud (VPC) through the Zscaler Google Cloud Platform (GCP) Zero Trust Gateway using Network Security Integration (NSI) in-band integration in the GCP console.

## Prerequisites

Before you begin configuring your VPC to route traffic through GCP gateways, ensure that you have:

- Your consumer project details, such as where the endpoint group is deployed.
- Project information which is used to create the security profile. If the security profile is created at the organization level, organization details are required.
- An existing VPC network to protect. NSI does not create a VPC network.
- Ingress source and egress destination CIDR ranges to inspect.
- IAM roles to manage compute firewall policies and Network Security resources. The Security Profile Admin role is needed for security profiles and groups. If you are using organization scope, ensure that you have organization-level roles.
- The Compute Engine and Network Security APIs enabled.
- (Optional) Trusted source ranges that bypass inspection.

Zscaler provides:

- The intercept deployment group.
- Any location guidance (i.e., NSI consumer resources use global) and recommended traffic match ranges.

## Registering a VPC

To register a VPC with the GCP gateway:

- Step 1: Create the Intercept Endpoint Group
- Step 2: Create the Custom Intercept Security Profile
- Step 3: Create the Security Profile Group
- Step 4: Create the Firewall Policy and Attach It to Your VPC
- Step 5: Verify the Registration

1. Log in to the GCP console.
2. In the **Search (/) for resources, docs, products, and more** field, enter `Endpoint groups`.
3. Select **Endpoint groups**. The **Endpoint groups** page appears.
4. On the **Endpoints groups** page, click **Create endpoint group**. The **Create an endpoint group** page appears.
5. On the **Create an endpoint group** page:
  1. On the **Basic configuration** tab, configure the following: See image.
    - **Name**: Enter a name (e.g. `customer-nsi-intercept-endpoint-group`).
    - **Description**: Enter a description.
    - **Purpose**: Select **NSI In-Band**.
    - **Type**: By default, this field is set to **Intercept**.
    - **Deployment Group**: Select one of the following options to determine how to point to the Zscaler-provided group:
      - **Select project**: Select the project that hosts the group.
      - **Select current project**: If the deployment group is in this project, select its name.
      - **Enter manually**: Enter the project ID and name where the group is located in a different project. This is the most common case for a Zscaler producer project.
  2. Click **Continue**.
  3. On the **Associations** tab, under **Associations**, click **Add endpoint group association**. The **New endpoint group association** section appears.
  4. In the **New endpoint group association** section: See image.
    - **Project**: Select the project to protect.
    - **Network**: From the drop-down menu, select the VPC network to protect.
  5. Click **Done**.
  6. Click **Create**.

The endpoint group is created.

1. In the GCP console, in the **Search (/) for resources, docs, products, and more** field, enter `Security profiles`.
2. Select **Security profiles**. The **Security profiles** page appears.
3. On the **Security profiles** page, on the **Security profiles** tab, click **Create profile**. The **Create security profile** page appears.
4. On the **Create security profile** page: See image.
  - **Name**: Enter a name (e.g. `customer-nsi-custom-intercept-profile`).
  - **Description**: Enter a description.
  - **Purpose**: Select **NSI In-Band**.
  - **Type**: By default, this field is set to **Custom**.
  - **Traffic directed to**: Select the deployment group you selected in Step 1.
5. Click **Create**.

1. In the GCP console, in the **Search (/) for resources, docs, products, and more** field, enter `Security profiles`.
2. Select **Security profiles**. The **Security profiles** page appears.
3. On the **Security profiles** page, on the **Security profile groups** tab, click **Create profile group**. The **Create security profile group** page appears.
4. On the **Create security profile group** page: See image.
  1. **Name**: Enter a name (e.g. `customer-nsi-security-profile-group`).
  2. **Description**: Enter a description.
  3. **Purpose**: Select **NSI In-Band**.
  4. **Custom intercept profile**: Select the profile you created in Step 2.
5. Click **Create**.

The security profile group is created. The firewall rules reference this group, not the profile directly.

1. In the GCP console, in the **Search (/) for resources, docs, products, and more** field, enter `Firewall policies`.
2. Select **Firewall policies**. The **Firewall policies** page appears.
3. On the **Firewall policies** page, click **Create firewall policy**. The **Create a network firewall policy** page appears.
4. On the **Create a network firewall policy** page:
  1. In the **Configure policy**section: See image.
    - **Policy name**: Enter a name (e.g., `customer-nsi-consumer-policy`).
    - **Description**: Enter a description.
    - **Policy type**: From the drop-down menu, select **VPC policy**.
    - **Deployment scope**: Select **Global**.
  2. Click **Continue**.
  3. In the **Add rules** section:
    1. Click **Create firewall rule**. The Create a firewall rule window appears.
    2. In the **Create a firewall rule** window: See image.
      - **Priority**: Enter `90`. Lower priority numbers are evaluated first.
      - **Description**: Enter a description for the rule. This is the allow rule for trusted sources to bypass inspection.
      - **Target type**: Select **Instances**.
      - **Target**: Select **Apply to all**, **Service accounts**, or **Secure tags** depending on your requirements.
      - **Direction of traffic**: Select **Ingress**.
      - **Action on match**: Select **Allow**.
      - **Logs**: Select **Enabled**.
      - **IP type**: From the drop-down menu, select **IPv4**.
      - **IP ranges**: Enter your trusted CIDRs.
      - Configure the **Source network context**, **Secure tags**, **FQDNs**, **Geolocations**, **Address group**, **Google Cloud Threat Intelligence**, **IP type**, **Protocols and ports**, and **Enforcement** fields per your requirements.
    3. Click **Create**. You are returned to the **Add rules** section.
    4. Click **Create firewall rule**. The Create a firewall rule window appears.
    5. In the **Create a firewall rule** window: See image.
      - **Priority**: Enter `100`.
      - **Description**: Enter a description for the rule. This is the ingress intercept rule.
      - **Target type**: Select **Instances**.
      - **Target**: Select **Apply to all**, **Service accounts**, or **Secure tags** depending on your requirements.
      - **Direction of traffic**: Select **Ingress**.
      - **Action on match**: Select **Apply security group profile**.
        - **Purpose**: Select **NSI In-Band**.
        - **Security group profile**: Select the security group profile you created in Step 3.
      - **Logs**: Select **Enabled**.
      - **IP type**: From the drop-down menu, select **IPv4**.
      - **IP ranges**: Enter the inbound CIDRs to inspect (e.g., `10.1.0.0/16`)
      - **Protocols and ports**: Select **All**.
      - Configure the **Source network context**, **Secure tags**, **FQDNs**, **Geolocations**, **Address group**, **Google Cloud Threat Intelligence**, **IP type**, and **Enforcement** fields per your requirements.
    6. Click **Create**. You are returned to the **Add rules** section.
    7. Click **Create firewall rule**. The **Create a firewall rule** window appears.
    8. In the **Create a firewall rule** window: See image.
      - **Priority**: Enter `101`.
      - **Description**: Enter a description for the rule. This is the egress intercept rule.
      - **Target type**: Select **Instances**.
      - **Target**: Select **Apply to all**, **Service accounts**, or **Secure tags** depending on your requirements.
      - **Direction of traffic**:
      - **Action on match**: Select **Apply security group profile**.
        - **Purpose**: Select **NSI In-Band**.
        - **Security group profile**: Select the security group profile you created in Step 3.
      - **Logs**: Select **Enabled**.
      - **IP type**: From the drop-down menu, select IPv4.
      - **IP ranges**: Enter the outbound CIDRs to inspect (e.g., `0.0.0.0/0` is all egress).
      - **Protocols and ports**: Select **All**.
      - Configure the **Source network context**, **Secure tags**, **FQDNs**, **Geolocations**, **Address group**, **Google Cloud Threat Intelligence**, **IP type**, and **Enforcement** fields per your requirements.
  4. Click **Continue**.
  5. In the **Add mirroring rules** section, click **Continue**.
  6. In the **Associate policy with networks (optional)** section, click **Associate**. The **Associate policy with VPC networks** window appears.
  7. In the **Associate policy with VPC networks** window, select your consumer VPC. Then, click **Associate**. See image.
  8. Click **Continue**.
  9. Click **Create**.

The firewall policy is created.

To verify that the registration was successful, ensure the following:

- On the **Endpoint groups** page:
  - In the **Status** column, the group is **Active**.
  - In the **Associations** column, the VPC association is listed.
- On the **Security profile groups** page, in the **Purpose** column, the group references your custom intercept profile.
- On the **Firewall policies** page, select the **Name** of your policy and confirm that the ingress/egress rules show the correct **Action on match** and match ranges.

Generate traffic that matches your ranges and confirm that it appears in the Zscaler inspection logs.

## Troubleshooting

| **Issue Encountered** | **Potential Cause** | **Troubleshooting Action** |
| --- | --- | --- |
| You cannot select the deployment group. | It is the wrong project, or it is in the Zscaler producer project. | In the **Enter manually** field, enter the Zscaler project ID and name. |
| "Permission denied" appears on the security profile. | The Network Security IAM is missing at the chosen scope. | Grant the Security Profile Admin IAM role (organization-level if you are using the organization scope). |
| The rule does not offer the profile group. | The profile group is not created yet, or has the wrong purpose. | Create the profile group with NSI in-band. |
| The traffic is not inspected. | The match ranges are wrong, or an allow rule shadows the intercept rule. | Check the rules ranges and confirm that the allow rule's priority is intentional. |

[Image: The Basic configuration tab on the Create an endpoint group page in the GCP console]

[Image: The New endpoint group association section displaying the Project and Network fields accessed from the Create an endpoint group page in the GCP console]

[Image: The Create security profile page accessed from the Security profiles page in the GCP console]

[Image: The Create security profile group page accessed from the Security profiles page in the GCP console]

[Image: The Configure policy section of the Create a network firewall policy page accessed from the Firewall policies page in the GCP console]

[Image: The Create a firewall rule section of the Create a network firewall policy page accessed from the Firewall policies page in the GCP console]

[Image: The Create a firewall rule section of the Create a network firewall policy page accessed from the Firewall policies page in the GCP console]

[Image: The Create a firewall rule section of the Create a network firewall policy page accessed from the Firewall policies page in the GCP console]

[Image: The Associate policy with VPC networks section of the Create a network firewall policy page accessed from the Firewall policies page in the GCP console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2021","lastmod":"2026-11-01T23:52Z","nid":"1420641"} -->
## Release Upgrade Summary (2021)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2021
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2021)
- Last modified: 2026-11-01T23:52Z
- Summary: Zscaler Cloud Connector Release Upgrade Summary for service updates deployed in 2021.

This article provides a summary of all new features and enhancements for Zscaler Cloud Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2022","lastmod":"2026-11-01T23:53Z","nid":"1420816"} -->
## Release Upgrade Summary (2022)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2022
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2022)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Cloud Connector Release Upgrade Summary for service updates deployed in 2022.

This article provides a summary of all new features and enhancements for Zscaler Cloud Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2023","lastmod":"2026-11-01T23:53Z","nid":"1440736"} -->
## Release Upgrade Summary (2023)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2023
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2023)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Cloud & Branch Connector Release Upgrade Summary for service updates deployed in 2023.

This article provides a summary of all new features and enhancements for Zscaler Cloud & Branch Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2024","lastmod":"2026-11-01T23:53Z","nid":"1473301"} -->
## Release Upgrade Summary (2024)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2024
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2024)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Cloud & Branch Connector Release Upgrade Summary for service updates deployed in 2024.

This article provides a summary of all new features and enhancements for Zscaler Cloud & Branch Connector. To see scheduled maintenance updates for your cloud, visit the [Trust Portal](https://trust.zscaler.com).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2025","lastmod":"2026-11-01T23:53Z","nid":"1515711"} -->
## Release Upgrade Summary (2025)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2025
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2025)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Cloud & Branch Connector Release Upgrade Summary for service updates deployed in 2025.

This article provides a summary of all new features and enhancements for Zscaler Cloud & Branch Connector. To see scheduled maintenance updates for your cloud, visit the [Trust Portal](https://trust.zscaler.com).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/release-upgrade-summary-2026","lastmod":"2026-12-08T09:53Z","nid":"1534301"} -->
## Release Upgrade Summary (2026)

- Source: https://help.zscaler.com/zero-trust-cloud/release-upgrade-summary-2026
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zero Trust Cloud Service Release Notes > Release Upgrade Summary (2026)
- Last modified: 2026-12-08T09:53Z
- Summary: Zero Trust Cloud (formerly Cloud & Branch Connector) Release Upgrade Summary for service updates deployed in 2026.

This article provides a summary of all new features and enhancements for Zero Trust Cloud (formerly Cloud & Branch Connector). To see scheduled maintenance updates for your cloud, visit the [Trust Portal](https://trust.zscaler.com).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/rotating-zscaler-service-account-passwords","lastmod":"2026-12-01T20:06Z","nid":"1532225"} -->
## Rotating Zscaler Service Account Passwords

- Source: https://help.zscaler.com/zero-trust-cloud/rotating-zscaler-service-account-passwords
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Rotating Zscaler Service Account Passwords
- Last modified: 2026-12-01T20:06Z
- Summary: Information about rotating passwords on Cloud & Branch Connector.

Zscaler Cloud & Branch Connector virtual devices contain a Zscaler Service Account called `zsroot`. This account is a privileged user that enables secure administrative access and management of the virtual device. In order to safeguard your organization, Zscaler strongly recommends implementing routine password rotation as a best practice.

## Zscaler Cloud Connector

Zscaler Cloud Connectors are typically accessed with the SSH key that your cloud provider provides when you create the connector. Although your `zsroot` password is not required for logging in, Zscaler recommends periodically changing the password.

1. Log in to the virtual machine (VM) as user `zsroot`.
2. Change the password:
  1. Enter the following command:

```
passwd zsroot
```

1. Follow the prompts to enter the current password and then a new password.

## Zscaler Virtual Branch Connector

1. Log in to the device through the console/management interface as user `zsroot`.
2. Change the password:
  1. Enter the following commands:

```
ssh zsroot@169.254.2.2
```

```
passwd zsroot
```

1. Follow the prompts to enter the current password and then a new password.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/session-data-types-filters","lastmod":"2026-12-23T03:04Z","nid":"1420701"} -->
## Session Data Types and Filters

- Source: https://help.zscaler.com/zero-trust-cloud/session-data-types-filters
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Session Data Types and Filters
- Last modified: 2026-12-23T03:04Z
- Summary: Information on Session data types to define Session traffic information in a dashboard and charts in Session Insights.

There are two ways to view Session data types and filters to define Session traffic information. You can view them on a dashboard or when analyzing charts on an Insights page. To learn more about how to analyze your Insights traffic, see [Analyzing Traffic Using Insights](https://help.zscaler.com/cloud-branch-connector/analyzing-traffic-using-insights).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud**> **Session Insights**, and select a data type to view from the drop-down menu above the chart, and apply filters using the **Add Filter** menu in the left-side navigation.

## Data Types and Filters

You can view the session insights based on the following data types:

- Overall Traffic
- TS Direction (traffic stream direction)
- Traffic Type
- Connector Instance
- Connector Group
- Azure Subscription ID
- AWS Account ID
- GCP Project ID
- Platform
- Forwarding Rule
- Forwarding Type
- Location

Using the following filters, you can further drill down into the session insights data that you want to view for any selected data type:

- **AWS Account ID**: Limits the data to traffic associated with the AWS Account ID.
- **AWS Region**: Limits the data to traffic associated with the location of your AWS cloud account.
- **AWS Availability Zone**:Limits the data to traffic associated with the availability zone where Cloud Connector for AWS is deployed.
- **Azure Region**: Limits the data to traffic associated with the location of your Azure cloud account.
- **Azure Availability Zone**:Limits the data to traffic associated with the availability zone where Cloud Connector for Azure is deployed.
- **Azure Subscription ID**: Limits the data to traffic associated with the Azure Subscription ID.
- **Connector VM**: Limits the data to traffic associated with the Cloud Connector virtual machine (VM) from which you want to view the session insights.
- **Connector Group**: Limits the data to traffic associated with the Cloud or Branch Connector group.
- **Connector Instance**: Limits the data to traffic associated with the specific Zscaler software instance.
- **Forwarding Rule**: Limits the data to traffic associated with the type of forwarding rule used.
- **Forwarding Type**: Limits the data to traffic associated with the type of forwarding method used.
- **GCP Project ID**: Limits the data to traffic associated with the Google Cloud Platform (GCP) Project ID.
- **GCP Availability Zone**: Limits the data to traffic associated with the availability zone where Cloud Connector for GCP is deployed.
- **GCP Region**: Limits the data to traffic associated with the location of your GCP cloud account.
- **Location**: Limits the data to a location's traffic.
- **Platform:**Limits the data to traffic associated with the hypervisor or the cloud platform from which you want to see the session insights.
- **TS Direction**: Limits the data to either transmitted (TX) or received (RX) traffic.
- **Traffic Type**: Limits the data to traffic associated with the type of traffic: Internal traffic, External traffic, or Default.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/session-insights-logs-columns","lastmod":"2026-12-23T03:06Z","nid":"1420691"} -->
## Session Insights Logs: Columns

- Source: https://help.zscaler.com/zero-trust-cloud/session-insights-logs-columns
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > Session Insights Logs: Columns
- Last modified: 2026-12-23T03:06Z
- Summary: Information on the different columns in the Session Insights Logs page in the Zscaler Admin Console.

You can customize your Session logs by using column fields. To learn more about logs, see [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **Session Insights**. Click the **Logs** tab, located in the top-left corner of the page. You can view the following columns:

- **Application Segment**: The transactions associated with a specific application segment.
- **AWS Account ID**: The AWS account ID associated with your Cloud Connector
- **AWS Availability Zone**: The availability zone where Cloud Connector for Amazon Web Services (AWS) is deployed.
- **AWS Region**: The location of your AWS cloud account.
- **Azure Availability Zone**: The availability zone where Cloud Connector for Azure is deployed.
- **Azure Region**: The location of your Azure cloud account.
- **Azure Subscription ID**: The Azure subscription ID associated with your Cloud Connector.
- **Client Destination IP**: The client destination IP address. For aggregated sessions, this is the client destination IP address of the last session in the aggregate.
- **Client Destination Name**: The client destination FQDN for advanced firewall. For aggregated sessions, this is the client destination FQDN of the last session in the aggregate.
- **Client Destination Port**: The client-side destination IP address. For aggregated sessions, this is the client's destination port of the last session in the aggregate.
- **Client Received Bytes**: The number of bytes sent from the server to the client.
- **Client Sent Bytes**: The number of bytes sent from the client to the server.
- **Client Source IP**: The client source IP address. For aggregated sessions, this is the client source IP address of the last session in the aggregate.
- **Client Source Port**: The client-side source port. For aggregated sessions, this is the client source port of the last session in the aggregate.
- **Cloud Connector Name**: The name of the Cloud Connector.
- **Connector Group**: The name of the Cloud Connector group.
- **Connector Source IP**: The Cloud Connector source IP address.
- **Connector Source Port**: The source port of the Cloud Connector that is used to connect to the forwarding gateway.
- **Connector VM**: The Cloud Connector virtual machine.
- **Country**: The country that corresponds to the server IP address.
- **Endpoint / Interface**: The virtual private cloud (VPC) endpoint ID for AWS that connects to the Gateway Load Balancer.
- **Event Time**: The date and time of the transaction.
- **Forwarding Rule**: The forwarding policy list. If the client destination IP address entered is the service IP address of the Cloud or Branch Connector instance, the forwarding rule is logged as 0.
- **Forwarding Type**: The type of traffic forwarding mechanism for this session.
- **Gateway Destination IP**: The gateway destination IP address used for the Cloud or Branch Connector.
- **Gateway Destination Port**: The destination port of the forwarding gateway.
- **Gateway Name**: The name of the gateway.
- **GCP Availability Zone**: The availability zone where Cloud Connector for GCP is deployed.
- **GCP Project ID**: The GCP project ID associated with your Cloud Connector.
- **GCP Region**: The location of your GCP cloud account.
- **Location**: The name of the location from which the session was initiated.
- **Network Service**: The network service associated with the session or aggregated sessions.
- **Platform**: The hypervisor or the cloud platform associated with the session insights.
- **Server Destination IP**: The server destination IP address. For aggregated sessions, this is the server destination IP address of the last session in the aggregate.
- **Server Destination Port**: The server-side destination port. For aggregated sessions, this is the server destination port of the last session in the aggregate.
- **Server IP**: The server-side IP address.
- **Server NW Protocol**: The server-side network protocol.
- **Server Port**: The server-side port.
- **Server Received Bytes**: The number of bytes received by the server.
- **Server Sent Bytes**: The number of bytes sent by the server.
- **Server Source IP**: The server source IP address. For aggregated sessions, this is the server source IP address of the last session in the aggregate.
- **Server Source Port**: The server-side source port. For aggregated sessions, this is the server source port of the last session in the aggregate.
- **Session Duration**: The duration of the session in milliseconds. For aggregated sessions, this indicates the sum of individual session durations.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/session-insights-logs-filters","lastmod":"2026-12-23T03:11Z","nid":"1420696"} -->
## Session Insights Logs: Filters

- Source: https://help.zscaler.com/zero-trust-cloud/session-insights-logs-filters
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > Session Insights Logs: Filters
- Last modified: 2026-12-23T03:11Z
- Summary: Information on the different filters in the Session Insights Logs page in the Zscaler Admin Console.

Filters define the traffic information that you view in your Session Insight logs. To learn more about logs, see [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **Session Insights**. Choose the **Logs** tab, located in the top left corner of the page. You can select the following Session Insights Logs filters:

- **Application Segment**: Use this filter to view transactions associated with a specific application segment.
- **AWS Account ID**: Use this filter to limit the data associated with your AWS Account ID.
- **AWS Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for Amazon Web Services (AWS) is deployed.
- **AWS Region**: Use this filter to limit the data to traffic associated with the location of your AWS cloud account.
- **Azure Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for Azure is deployed.
- **Azure Region**: Use this filter to limit the data to traffic associated with the location of your Azure cloud account.
- **Azure Subscription ID**: Use this filter to limit the data associated with your Azure subscription ID.
- **Connector VM**: Use this filter to limit the data to traffic associated with the Cloud Connector virtual machine (VM) from which you want to view the session insights.
- **Client Destination IP**: Use this filter to limit the data about traffic associated with a specific client destination IP address.
- **Client Destination Name**: For Advanced Firewall, use this filter to limit the data to traffic associated with a specific destination FQDN.
- **Client Destination Port**: Use this filter to limit the data to traffic associated with a specific client destination port.
- **Client NW Protocol**: Use this filter to limit the data to traffic associated with a specific client network protocol.
- **Client Source IP**: Use this filter to limit the data about traffic associated with a specific client source IP address.
- **Client Source Port**: Use this filter to limit the data to traffic associated with a specific client source port.
- **Connector Group**: Use this filter to limit the data to traffic associated with the Cloud Connector group.
- **Connector Instance**: Use this filter to limit the data to traffic associated with the specific Cloud Connector instance.
- **Connector VM**: Use this filter to limit the data to traffic associated with the specific Cloud Connector VM.
- **Cloud Connector Name**: Use this filter to limit the data to traffic associated with a specific Cloud Connector name.
- **Cloud Connector Source IP**: Use this filter to limit the data to traffic associated with the Cloud Connector source IP.
- **Cloud Connector Source Port**: Use this filter to limit the data to traffic associated with the source port of the Cloud Connector that is used to connect to the forwarding gateway.
- **Country**: Use this filter to limit the data to traffic associated with a specific country.
- **Device App Version**: Use this filter to limit the data to traffic associated with a specific device application version.
- **Device Hostname**: Use this filter to limit the data to traffic associated with a specific device hostname.
- **Device Name**: Use this filter to limit the data to traffic associated with a specific device name.
- **Device OS Type**: Use this filter to limit the data to traffic associated with a specific device OS type.
- **Device Type**: Use this filter to limit the data to traffic associated with a specific device type.
- **Endpoint / Interface**: Use this filter to limit the data to traffic associated with an endpoint.
- **Forwarding Rule**: Use this filter to limit the data to traffic associated with the type of forwarding rule used.
- **Forwarding Type**: Use this filter to limit the data to traffic associated with the type of forwarding method used.
- **Gateway Destination IP**: Use this filter to limit the data to traffic associated with the gateway destination IP used.
- **Gateway Destination Port**: Use this filter to limit the data to traffic associated with the gateway destination port used.
- **Gateway Name**: Use this filter to limit the data to traffic associated with the gateway name used.
- **GCP Availability Zone**: Use this filter to limit the data to traffic associated with the availability zone where Cloud Connector for Google Cloud Platform (GCP) is deployed.
- **GCP Project ID**: Use this filter to limit the data associated with your GCP project ID.
- **GCP Region**: Use this filter to limit the data to traffic associated with the location of your GCP cloud account.
- **Location**: Use this filter to limit the data to a location's traffic.
- **Network Service**: The network service associated with the session or aggregated sessions.
- **Platform**: Use this filter to limit the data to traffic associated with the hypervisor or the cloud platform from which you want to see the session insights.
- **Server Destination IP**: Use this filter to limit the data to traffic associated with a specific server destination IP address.
- **Server Destination Port**: Use this filter to limit the data to traffic associated with a specific server destination IP port.
- **Server NW Protocol**: Use this filter to limit the data to traffic associated with a specific network protocol.
- **Server Source IP**: Use this filter to limit the data to traffic associated with a specific server source IP address.
- **Server Source Port**: Use this filter to limit the data to traffic associated with a specific server source port.
- **Traffic Type**: The type of traffic mechanism for this session.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/siem-integration-nss","lastmod":"2026-12-16T20:06Z","nid":"1455426"} -->
## SIEM Integration for NSS

- Source: https://help.zscaler.com/zero-trust-cloud/siem-integration-nss
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Nanolog Streaming Service > SIEM Integration for NSS
- Last modified: 2026-12-16T20:06Z
- Summary: Understanding SIEM Integration for NSS.

Cloud NSS allows you to instantly stream logs from the Zscaler Admin Console directly into a compatible cloud-based security information and event management (SIEM) system. If you subscribe to Cloud NSS, you can enable direct cloud-to-cloud log streaming.

There are two reliable log-delivery mechanisms in NSS:

- **NSS to SIEM**: NSS buffers the logs in the VM memory to increase its resiliency to transient network issues between SIEM and NSS. If the connection drops, NSS replays logs from the buffer, according to the Duplicate Logs setting. For a list of SIEMs that integrate with the VM-based NSS, see [Integrating VM-Based NSS with SIEMs](https://help.zscaler.com/zia/integrating-vm-based-nss-siems).
- **Cloud NSS to SIEM**: If the connectivity between the cloud and NSS is interrupted, NSS misses logs that arrived at the Nanolog cluster during the interruption, and they are not delivered to the SIEM. After the connection is restored, the NSS one-hour recovery allows the Nanolog to replay logs up to one hour prior. For a list of SIEMs that integrate with Cloud NSS, see [Integrating Cloud NSS with Cloud-Based SIEMs](https://help.zscaler.com/zia/integrating-cloud-nss-cloud-based-siems).

For Cloud & Branch Connector, consider only the NSS for Firewall configurations in the integration guides and ignore the NSS for Web configurations because they are not applicable.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/step-step-configuration-guide-zscaler-branch-connector","lastmod":"2026-11-27T20:06Z","nid":"1420916"} -->
## Step-by-Step Configuration Guide for Zscaler Branch Connector

- Source: https://help.zscaler.com/zero-trust-cloud/step-step-configuration-guide-zscaler-branch-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Step-by-Step Configuration Guide for Zscaler Branch Connector
- Last modified: 2026-11-27T20:06Z
- Summary: This guide takes you step-by-step through the configuration tasks you must complete for Zscaler Branch Connector.

This guide takes you through the configuration steps you need to complete before using Zscaler Branch Connector for your organization.

Before you begin configuring Branch Connector, Zscaler recommends reading the following articles:

- [What Is Zscaler Branch Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-branch-connector)
- [Zscaler Admin Console Access & Navigation](https://help.zscaler.com/unified/getting-started-experience-center/zscaler-admin-console-access-navigation)

## Configuring Branch Connector

To configure Branch Connector, complete the following steps:

- Step 1: Update Administrator and Role Management Information
- Step 2: Configure Your Locations
- Step 3: Configure Your Provisioning Template
- Step 4: Configure Your Firewall Filtering
- Step 5: Configure Your Gateways
- Step 6: Configure Your Forwarding Methods
- Step 7: Configure Your Analytics

To update and configure administrators and roles as applicable, see:

- [Accessing Administrator Management](https://help.zscaler.com/cloud-branch-connector/accessing-administrator-management)
- [About Administrators](https://help.zscaler.com/cloud-branch-connector/about-administrators)
- [About Role Management](https://help.zscaler.com/cloud-branch-connector/about-role-management)
- [Adding Admin Roles](https://help.zscaler.com/cloud-branch-connector/adding-admin-roles)

Locations identify the various networks from which your organization sends its internet traffic. To learn more, see:

- [About Locations](https://help.zscaler.com/cloud-branch-connector/about-locations)
- [About Location Templates](https://help.zscaler.com/cloud-branch-connector/about-location-templates)
- [Configuring a Location Template](https://help.zscaler.com/cloud-branch-connector/configuring-location-template)

Provisioning templates create provisioning URLs to deploy your Branch Connector as a virtual machine (VM). To learn more, see:

- [About Branch Provisioning Templates](https://help.zscaler.com/cloud-branch-connector/about-branch-provisioning-template)
- [Configuring a Branch Provisioning Template](https://help.zscaler.com/cloud-branch-connector/configuring-branch-provisioning-template)

Firewall filtering policies are comprised of source IP groups, destination IP groups, IP pools, and network services. To learn more, see:

- [About Source IP Groups](https://help.zscaler.com/cloud-branch-connector/about-source-ip-groups)
- [Configuring Source IP Groups](https://help.zscaler.com/cloud-branch-connector/configuring-source-ip-groups)
- [About Destination IP Groups](https://help.zscaler.com/cloud-branch-connector/about-destination-ip-groups)
- [Configuring Destination IP Groups](https://help.zscaler.com/cloud-branch-connector/configuring-destination-ip-groups)
- [About IP Pool](https://help.zscaler.com/cloud-branch-connector/about-ip-pool)
- [Configuring IP Pool](https://help.zscaler.com/cloud-branch-connector/configuring-ip-pool)
- [About Network Services](https://help.zscaler.com/cloud-branch-connector/about-network-services)
- [Configuring Network Services](https://help.zscaler.com/cloud-branch-connector/configuring-network-services)
- [About Network Service Groups](https://help.zscaler.com/cloud-branch-connector/about-network-service-groups)
- [Configuring Network Service Groups](https://help.zscaler.com/cloud-branch-connector/configuring-network-service-groups)

Gateway forwarding methods allow you to control and forward traffic. To learn more, see:

- [About Zscaler Internet Access Gateways](https://help.zscaler.com/cloud-branch-connector/about-zia-gateways)
- [Configuring an Internet Access Gateway](https://help.zscaler.com/cloud-branch-connector/configuring-zia-gateway)
- [About Log and Control Gateways](https://help.zscaler.com/cloud-branch-connector/about-log-and-control-gateways)
- [Configuring a Log and Control Gateway](https://help.zscaler.com/cloud-branch-connector/configuring-log-and-control-gateway)

Forwarding allows you to set up traffic forwarding, log and control forwarding, and DNS control rules. To learn more, see:

- [About Traffic Forwarding](https://help.zscaler.com/cloud-branch-connector/about-traffic-forwarding)
- [Configuring Traffic Forwarding Rules](https://help.zscaler.com/cloud-branch-connector/configuring-traffic-forwarding-rule)
- [About Log and Control Forwarding](https://help.zscaler.com/cloud-branch-connector/about-log-and-control-forwarding)
- [Configuring a Log and Control Forwarding Rule](https://help.zscaler.com/cloud-branch-connector/configuring-log-and-control-forwarding-rule)
- [About DNS Policies](https://help.zscaler.com/cloud-branch-connector/about-dns-policies)
- [Configuring the DNS Filtering Rule](https://help.zscaler.com/cloud-branch-connector/configuring-dns-filtering-rule)

The Zscaler service provides real-time log consolidation across the globe, so you can view every transaction your users perform, regardless of where they are in the world. It also presents the deployment status, activity status, and geographical view of your deployed Branch Connector. To learn more, see:

- [Accessing Cloud Connector Monitoring](https://help.zscaler.com/cloud-branch-connector/accessing-cloud-branch-connector-monitoring)
- [About Insights](https://help.zscaler.com/cloud-branch-connector/about-insights)
- [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/step-step-configuration-guide-zscaler-client-connector-vdi","lastmod":"2026-12-16T11:42Z","nid":"1472246"} -->
## Step-by-Step Configuration Guide for Zscaler Client Connector for VDI

- Source: https://help.zscaler.com/zero-trust-cloud/step-step-configuration-guide-zscaler-client-connector-vdi
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Client Connector for VDI Management > Step-by-Step Configuration Guide for Zscaler Client Connector for VDI
- Last modified: 2026-12-16T11:42Z
- Summary: Information on the configuration tasks an organization must complete to begin using Zscaler Client Connector for VDI.

This guide takes you step-by-step through the configuration tasks you must complete to begin using Zscaler Client Connector for Virtual Desktop Infrastructure (VDI) for your organization.

To enable this feature, contact Zscaler Support.

Before you begin configuring Zscaler Client Connector for VDI, Zscaler recommends reading the following articles:

- [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-vdi-agent)
- [Understanding Zscaler Cloud Names](https://help.zscaler.com/unified/understanding-zscaler-cloud-names)
- [What Is Zscaler Cloud Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-cloud-connector)
- [What Is Zscaler Branch Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-branch-connector)
- [Understanding the Zscaler Cloud Architecture for Internet & SaaS](https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture)
- [Understanding the Private Access Architecture](https://help.zscaler.com/zpa/understanding-private-access-architecture)

## Configuring Zscaler Client Connector for VDI

To configure Zscaler Client Connector for VDI, complete the following steps:

- Step 1: Review the System Requirements
- Step 2: Review the Zscaler Firewall Requirements
- Step 3: Deploy Zscaler Cloud Connector or Zscaler Branch Connector
- Step 4: Configure the VDI Templates
- Step 5: Configure the VDI Forwarding Profile
- Step 6: Configure Dynamic VDI Groups
- Step 7: Customize Zscaler Client Connector for VDI with Installer Options
- Step 8: Configure DNS for Private Access
- Step 9: (Optional) Review Best Practices for FSLogix, Citrix, and AVD
- Step 10: (Optional) Configure Endpoint DLP with Zscaler Client Connector for VDI

Zscaler Client Connector for VDI currently supports only modern Windows operating systems. You must be running Windows 10 or Windows Server 2016 or later. Additionally, only Azure Virtual Desktop and Citrix, on-premises and cloud-hosted, have been tested. Other vendors might work, but have not been tested.

Before you begin configuring Zscaler Client Connector for VDI, you must deploy Zscaler Cloud Connector to a cloud provider or Zscaler Branch Connector to a hypervisor host.

For Cloud Connector deployment, see the following articles:

- [Deployment Templates for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector)
- [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services)
- [Deploying Zscaler Cloud Connector with Microsoft Azure](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-microsoft-azure)
- [Deploying Zscaler Cloud Connector on the Google Cloud Platform](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform)

Amazon Web Services (AWS) and Google Cloud Platform (GCP) are not supported by Zscaler Client Connector for VDI.

For Branch Connector deployment, see the following articles:

- [Downloading Branch Connector Images](https://help.zscaler.com/cloud-branch-connector/downloading-branch-connector-images)
- [Deployment Templates for Zscaler Branch Connector & App Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-branch-connector-app-connector)
- [Deploying Branch Connector on VMware Platforms](https://help.zscaler.com/cloud-branch-connector/deploying-branch-connector-vmware-platforms)
- [Deploying Branch Connector with Linux KVM](https://help.zscaler.com/cloud-branch-connector/deploying-branch-connector-linux-kvm)

If you leverage load balancers to distribute traffic to Cloud Connector or Branch Connector, Zscaler recommends using source IP address affinity (2-tuple) hashing.

The Cloud Connector and Branch Connector instances require only outbound connections to the Zscaler cloud. They do not require any inbound connections to your network from the Zscaler cloud. For user authentication, Zscaler Client Connector for VDI communicates with the Zscaler cloud using TCP/443. It also requires UDP/7443 to be open between the application software and the Cloud Connector or Branch Connector. This is how Zscaler Client Connector for VDI tunnels traffic to the Cloud Connector or Branch Connector. UDP/7443 to the Cloud Connector or Branch Connector and TCP/443 to the Zscaler cloud are required. Additionally, Zscaler Client Connector for VDI connects on TCP 9090 to the Cloud Connector service endpoint for policy updates. To view the outbound access requirements for your specific account, go to the following URL: https://config.zscaler.com/<Zscaler Cloud Name>/cloud-branch-connector.

You can find the <Zscaler Cloud Name> in the URL you use to log in to the Zscaler Admin Console. For example, if you log in to connector.zscaler.net, then go to https://config.zscaler.com/zscaler.net/cloud-branch-connector. To learn more, see [Understanding Zscaler Cloud Names](https://help.zscaler.com/unified/understanding-zscaler-cloud-names).

The VDI templates allow you to create a set of required configurations, including the provisioning URL, authentication token, and end user authentication method. These configurations are then applied to Zscaler Client Connector for VDI.

To configure VDI templates with Internet & SaaS, assign an identity provider (IdP) and System User to the template. Zscaler Client Connector for VDI uses the IdP configured in the Internet & SaaS tenant.

To configure VDI templates with Private Access, ensure that SCIM and [SCIM Attributes for Policy](https://help.zscaler.com/zpa/enabling-scim-identity-management) are enabled for Private Access user attribution to function. Zscaler Client Connector for VDI uses the IdP configured in the Internet & SaaS tenant for both Internet & SaaS and Private Access. For Private Access, the Internet & SaaS IdP provides the authentication and passes a token to Private Access, authenticating the user to the Private Access platform. For Private Access and wildcard Fully Qualified Domain Name (FQDN) forwarding to work, send all DNS requests through Cloud Connectors.

To learn more, see the following articles:

- [About VDI Templates](https://help.zscaler.com/cloud-branch-connector/about-vdi-agent-templates)
- [Configuring VDI Templates](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-templates)

The VDI forwarding profiles allow you to create forwarding rules to include or exclude destinations from being encapsulated in the tunnels that Zscaler Client Connector for VDI creates.

To configure VDI forwarding profiles with Internet & SaaS, Zscaler recommends configuring a single 0.0.0.0/0 inclusion rule. The application automatically excludes RFC 1918 traffic (i.e., 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/24, and 224.0.0.0/4). You can adjust the exclusion list to add additional private ranges. For example, Microsoft Azure users might choose to include the Automatic Private IP Addressing (APIPA) address range of 169.254.0.0/16 and Microsoft's dedicated 168.63.129.16/32 IP. If you are implementing Conditional Access policies in Azure, consider the URL-based bypasses that Microsoft recommends for Microsoft 365 and Azure Virtual Desktop to function correctly. Execute the bypasses in the Zscaler Admin Console. To learn more, refer to the [Microsoft documentation](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide) and [Azure documentation](https://learn.microsoft.com/en-us/azure/virtual-desktop/required-fqdn-endpoint?tabs=azure).

To configure VDI forwarding profiles with Private Access, you must make additional changes to the synthetic IP pool used for Private Access. This synthetic IP pool is configured in the Zscaler Admin Console. Zscaler recommends adding your synthetic IP ranges, set to 10.254.0.0/19 by default, to the inclusion list of your Zscaler VDI Agent forwarding profile to ensure that the traffic is properly tunneled to the Cloud Connector or Branch Connector. If your VDI forwarding profile excludes Private Access synthetic IP pools, then some Private Access functionalities might be unavailable.

To learn more, see the following articles:

- [About VDI Forwarding Profiles](https://help.zscaler.com/cloud-branch-connector/about-vdi-agent-forwarding-profiles)
- [Configuring VDI Forwarding Profiles](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-agent-forwarding-profiles)

Zscaler Client Connector for VDI does not support Private Access features such as server-to-client connectivity for remote access, client forwarding policy for client types as Zscaler Client Connector for VDI, and double encryption. However, if the [client forwarding policy](https://help.zscaler.com/zpa/about-client-forwarding-policy) is required, the client type of the Cloud Connector or Branch Connector is supported, and you can use it in the same way.

VDI groups allow administrators to dynamically apply Maximum Transmission Unit (MTU) and forwarding profile values to VDI applications as they register VDI devices and groups.

To learn more, see the following articles:

- [About VDI Devices](https://help.zscaler.com/cloud-branch-connector/about-vdi-devices)
- [About VDI Groups](https://help.zscaler.com/cloud-branch-connector/about-vdi-groups)
- [Configuring VDI Groups](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-groups)

You can configure the Zscaler Client Connector for VDI installer file with installation options that allow you to remove steps from the user-enrollment process and enable or disable specific features of Zscaler Client Connector for VDI. To learn more, see[Customizing Zscaler Client Connector for VDI with Install Options for MSI](https://help.zscaler.com/cloud-branch-connector/customizing-zscaler-vdi-agent-install-options-msi).

To enable Zscaler Client Connector for VDI to connect to Private Access access, route DNS queries through Cloud Connector. In Azure, Zscaler Client Connector for VDI uses the Azure DNS server with the IP address `168.63.129.16` by default. If this IP address is included in the [VDI forwarding profile](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles) Include list, DNS queries are handled by Cloud Connector. If it is in the [VDI forwarding profile](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles) Exclude list, ensure that the DNS request is sent toward Cloud Connector.

- If `168.63.129.16` is the primary DNS server for the Azure virtual network (VNet), you can use the private Azure outbound DNS resolver to route specific domains, such as Private Access applications, to the Cloud Connector for resolution.
- If the Azure VNet uses a custom DNS server, you can add the DNS server to the [VDI forwarding profile](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles) Include list, and DNS requests are forwarded to Cloud Connector by default. If you add a custom DNS server to the [VDI forwarding profile](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles) Exclude list, ensure that a route toward the Cloud Connector is configured on the Azure Virtual Desktop (AVD) subnet. If the AVD subnet is not configured to send the default route to the Cloud Connector, ensure that DNS traffic is directed toward the Cloud Connector.
- A default rule is configured to send all traffic to Internet & SaaS. If you do not want the DNS traffic to be sent to Internet & SaaS, add a direct traffic forwarding rule to the Cloud Connector cluster so that this traffic bypasses Internet & SaaS.

For Private Access use cases, include the Private Access synthetic IP pool in the [VDI forwarding profile](https://help.zscaler.com/cloud-branch-connector/about-vdi-forwarding-profiles).

Zscaler recommends the following best practices when configuring FSLogix, Citrix, or AVD for Zscaler Client Connector for VDI:

- FSLogix
- Citrix
- AVD

The following best practices apply to FSLogix:

- Storage Account Bypass: You can host the Azure storage account on a public IP address or on an Azure Private Link. Zscaler recommends using an Azure Private Link. Bypass the Azure storage account IP address in the VDI forwarding profile so the traffic can go directly from the Windows session host to the FSLogix storage account.
- Azure Storage Account Firewall Policies: Azure storage accounts are protected by firewall policies, and everything from outside the Azure VNet is dropped by default. Depending on the designated traffic flow, you can decide whether the firewall policy allows the Cloud Connector service interface IP address, the NAT gateway public IP address, or the Zscaler Public Service Edge IP address.
- Azure resources (Microsoft Learn): Azure has a unique, global IP address, `168.63.129.16`. It is the default DNS server for all Azure instances and the gateway to other Azure resources such as the Azure Windows VM Agent. Traffic to the IP address must be bypassed latest on the Cloud Connector traffic forwarding profile for the following ports: Microsoft owns the IP address `168.63.129.16`. If Microsoft changes this IP address, update it to match.
  - UDP/53
  - TCP/53
  - TCP/80
  - TCP/443
  - TCP/32526
- DNS Resolution: To prepare for enrollment, bypass the DNS server IP address, `168.63.129.16`, in Cloud Connector traffic forwarding rules, and not in Zscaler Client Connector for VDI itself.
  - When the FSLogix storage account is a default account, the FQDN of the account is always resolved as a public IP address.
  - When the FSLogix storage account is using a private link connection, DNS requests for the FQDN from Azure networks are resolved into the private IP address assigned to the private link. External requests, such as requests from the Zscaler Public Service Edge, are resolved with the storage accounts' public IP address.
- Azure Instance Metadata Service: Azure instances communicate with the hypervisor host through `169.254.0.0/19`, which should be bypassed in Zscaler Client Connector for VDI.
- Cloud Connector Network Security Group: The default network security group deployed within the Azure Marketplace only allows TCP/443, UDP/443, and TCP/80. For storage accounts, enable the account IP address with TCP/443, UDP/443, TCP/80, UDP/53, TCP/53, TCP/445, and UDP/445.

The following best practices apply to Citrix:

- To prevent bootup during MCS creation, ensure that the Zscaler service and ZCCVDIService are not running.
- If you are using XenApp, Zscaler recommends always using an embedded browser and SSO.
- Bypass Citrix Profile Management and Citrix Rendezvous protocols for them to function correctly. To learn more about bypasses, see [Configuring VDI Forwarding Profiles](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles#CitrixIPFQDN).
- When installing Zscaler on a Citrix image VM, ensure that you are using the onboarding parameter 0. To learn more about command line arguments when creating a MCS golden image, see [Customizing Zscaler Client Connector for VDI with Install Options for MSI](https://help.zscaler.com/cloud-branch-connector/customizing-zscaler-client-connector-vdi-install-options-msi).

To learn more, refer to the [Citrix documentation](https://docs.citrix.com/en-us/citrix-cloud/overview/requirements/internet-connectivity-requirements.html).

The following best practices apply to AVD:

- When using Microsoft Intune, ensure that all the command parameters are updated and formatted correctly. If you are using AVDs, search for `WindowsVirtualDesktop` in the JSON file for your region to receive the IP addresses to bypass.
- If you are configuring network security groups (NSGs), Zscaler recommends allowing traffic from Zscaler Client Connector for VDI. NSGs should not have any other proxies, third-party tools, virtual private networks (VPNs), or software that can hinder the system network.
- To learn more about Microsoft DNS, refer to [Step 8: Configure DNS for Private Access](https://help.zscaler.com/cloud-branch-connector/step-step-configuration-guide-zscaler-client-connector-vdi).
- To learn about best practices for Zscaler Client Connector for VDI, see [Downloading Zscaler Client Connector for VDI](https://help.zscaler.com/cloud-branch-connector/downloading-zscaler-client-connector-vdi) and [Customizing Zscaler Client Connector for VDI with Install Options for MSI](https://help.zscaler.com/cloud-branch-connector/customizing-zscaler-client-connector-vdi-install-options-msi).

To learn more about bypasses, see [Configuring VDI Forwarding Profiles](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles#AzureIPFQDN).

You can configure Zscaler Endpoint Data Loss Prevention (DLP) with Zscaler Client Connector for VDI to protect your organization from data loss in multisession VDI environments. The Zscaler Client Connector for VDI service enforces Endpoint DLP policies per individual user session.

Endpoint DLP support is in Limited Availability (LA). To enable this feature, contact Zscaler Support.

To learn more, see the following articles:

- [Configuring Endpoint DLP with Zscaler Client Connector for VDI](https://help.zscaler.com/zero-trust-cloud/configuring-endpoint-dlp-zscaler-client-connector-vdi)
- [Step-by-Step Configuration Guide for Zscaler Endpoint DLP](https://help.zscaler.com/zia/step-by-step-endpoint-dlp)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/step-step-configuration-guide-zscaler-cloud-connector","lastmod":"2026-11-23T14:51Z","nid":"1420756"} -->
## Step-by-Step Configuration Guide for Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/step-step-configuration-guide-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Step-by-Step Configuration Guide for Zscaler Cloud Connector
- Last modified: 2026-11-23T14:51Z
- Summary: This guide takes you step-by-step through the configuration tasks you must complete for Zscaler Cloud Connector.

This guide takes you through the configuration steps you need to complete before using Zscaler Cloud Connector for your organization.

Before you begin configuring Cloud Connector, Zscaler recommends reading the following articles:

- [What Is Zscaler Cloud Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-cloud-connector)
- [Zscaler Admin Console Access & Navigation](https://help.zscaler.com/unified/getting-started-experience-center/zscaler-admin-console-access-navigation)

## Configuring Cloud Connector

To configure Cloud Connector, complete the following steps:

- Step 1: Update Administrator and Role Management Information
- Step 2: Configure Your Provisioning Template
- Step 3: Configure Your Locations
- Step 4: Deploy Your Cloud Connector Virtual Machine (VM)
- Step 5: Configure Your Firewall Filtering
- Step 6: Configure Your Gateways
- Step 7: Configure Your Forwarding Methods
- Step 8: Configure Your Analytics

To update and configure administrators and roles as applicable, see:

- [About Role Management](https://help.zscaler.com/cloud-branch-connector/about-role-management)
- [Adding Admin Roles](https://help.zscaler.com/cloud-branch-connector/adding-admin-roles)

Locations identify the various networks from which your organization sends its internet traffic. To learn more, see:

- [About Locations](https://help.zscaler.com/cloud-branch-connector/about-locations)
- [About Location Templates](https://help.zscaler.com/cloud-branch-connector/about-location-templates)
- [Configuring a Location Template](https://help.zscaler.com/cloud-branch-connector/configuring-location-template)

Provisioning templates create provisioning URLs to deploy your Cloud Connector as a virtual machine (VM). To learn more, see:

- [About Cloud Provisioning Templates](https://help.zscaler.com/cloud-branch-connector/about-cloud-provisioning-templates)
- [Configuring a Cloud Provisioning Template](https://help.zscaler.com/cloud-branch-connector/configuring-cloud-provisioning-template)

To deploy your Cloud Connector VM, see:

- [Deployment Templates for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector)
- [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services)
- [Deploying Zscaler Cloud Connector with Microsoft Azure](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-microsoft-azure)
- [Deploying Zscaler Cloud Connector on the Google Cloud Platform](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform)

Firewall filtering policies are comprised of source IP groups, destination IP groups, IP pools, and network services. To learn more, see:

- [About Source IP Groups](https://help.zscaler.com/cloud-branch-connector/about-source-ip-groups)
- [Configuring Source IP Groups](https://help.zscaler.com/cloud-branch-connector/configuring-source-ip-groups)
- [About Destination IP Groups](https://help.zscaler.com/cloud-branch-connector/about-destination-ip-groups)
- [Configuring Destination IP Groups](https://help.zscaler.com/cloud-branch-connector/configuring-destination-ip-groups)
- [About IP Pool](https://help.zscaler.com/cloud-branch-connector/about-ip-pool)
- [Configuring IP Pool](https://help.zscaler.com/cloud-branch-connector/configuring-ip-pool)
- [About Network Services](https://help.zscaler.com/cloud-branch-connector/about-network-services)
- [Configuring Network Services](https://help.zscaler.com/cloud-branch-connector/configuring-network-services)
- [About Network Service Groups](https://help.zscaler.com/cloud-branch-connector/about-network-service-groups)
- [Configuring Network Service Groups](https://help.zscaler.com/cloud-branch-connector/configuring-network-service-groups)

Gateway forwarding methods allow you to control and forward traffic. To learn more, see:

- [About Zscaler Internet Access Gateways](https://help.zscaler.com/cloud-branch-connector/about-zia-gateways)
- [Configuring an Internet Access Gateway](https://help.zscaler.com/cloud-branch-connector/configuring-zia-gateway)
- [About Log and Control Gateways](https://help.zscaler.com/cloud-branch-connector/about-log-and-control-gateways)
- [Configuring a Log and Control Gateway](https://help.zscaler.com/cloud-branch-connector/configuring-log-and-control-gateway)

Forwarding allows you to set up traffic forwarding, log and control forwarding, and DNS control rules. To learn more, see:

- [About Traffic Forwarding](https://help.zscaler.com/cloud-branch-connector/about-traffic-forwarding)
- [Configuring Traffic Forwarding Rules](https://help.zscaler.com/cloud-branch-connector/configuring-traffic-forwarding-rule)
- [About Log and Control Forwarding](https://help.zscaler.com/cloud-branch-connector/about-log-and-control-forwarding)
- [Configuring Log and Control Forwarding Rule](https://help.zscaler.com/cloud-branch-connector/configuring-log-and-control-forwarding-rule)
- [About DNS Policies](https://help.zscaler.com/cloud-branch-connector/about-dns-policies)
- [Configuring the DNS Filtering Rule](https://help.zscaler.com/cloud-branch-connector/configuring-dns-filtering-rule)

The Zscaler service provides real-time log consolidation across the globe, so you canview every transaction your users perform, regardless of where they are in the world. It also presents the deployment status, activity status, and geographical view of your deployed Cloud Connector. To learn more, see:

- [Accessing Cloud Connector Monitoring](https://help.zscaler.com/cloud-branch-connector/accessing-cloud-branch-connector-monitoring)
- [About Insights](https://help.zscaler.com/cloud-branch-connector/about-insights)
- [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/storing-your-secret-credentials-hashicorp-vault","lastmod":"2026-11-01T23:53Z","nid":"1519691"} -->
## Storing Your Secret Credentials in HashiCorp Vault for Google Cloud Platform-Based Cloud Connectors

- Source: https://help.zscaler.com/zero-trust-cloud/storing-your-secret-credentials-hashicorp-vault
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Deployment Management for Virtual Devices > Cloud Connector Deployment Management > Cloud Connector Deployment Management for GCP > Storing Your Secret Credentials in HashiCorp Vault for Google Cloud Platform-Based Cloud Connectors
- Last modified: 2026-11-01T23:53Z
- Summary: Information about setting up HashiCorp Vault and Google Cloud to store your secret credentials.

HashiCorp Vault is a cloud-agnostic method for storing and maintaining secret credentials. This article describes how to use HashiCorp IAM authentication to integrate a HashiCorp Vault with a new Cloud Connector based on the Google Cloud Platform (GCP).

You cannot migrate an existing Cloud Connector from GCP Secret Manager to HashiCorp Vault. You must deploy a new Cloud Connector using the Terrarform wizard.

## Prerequisites

Make sure the following prerequisites are met:

- A HashiCorp Vault and Vault cluster have already been created.
- The Vault CLI is downloaded to your local machine.

For information, refer to the [HashiCorp Vault documentation](https://developer.hashicorp.com/vault).

## Integration

Perform the following procedures to integrate a new GCP-based Cloud Connector with a dedicated public HashiCorp Vault.

This article describes how to configure a dedicated public HashiCorp Vault. The procedures may differ for self-managed Vault deployments. For example, for self-managed deployments, instead of logging in to the HashiCorp Cloud Portal, log in to your self-managed Vault FQDN or IP address.

- 1. Set up the HashiCorp Vault and secrets.
- 2. Enable Vault to authenticate with GCP.
- 3. Configure HashiCorp to enable GCP to authenticate with Vault.
- 4. Gather information for the Terraform deployment wizard.

To set up the Vault and secrets, perform the following procedure in the [HashiCorp Cloud Portal](https://portal.cloud.hashicorp.com):

1. Log in to the [HashiCorp Cloud Portal](https://portal.cloud.hashicorp.com).
2. Navigate to your Vault (**Vault Dedicated** > <Vault Cluster Name> > **Launch web ui**).
3. At the bottom of the left-side navigation, set **admin**as the current namespace. See image.
4. From the left-side navigation, select **Secrets Engines**.
5. On the **Secrets Engines** page, click **Enable new engine**. The **Enable a Secrets Engine** page appears.
6. In the **Generic**section, click **KV**. See image.
7. Another **Enable a Secrets Engine** page appears. In the **Path**field, enter the path (for example, `secretKV`).
8. Click **Enable engine**. The secrets enginepage appears (in this example, the **secretKV**page). See image.
9. Click **Create secret**. The **Create Secret** page appears. In the **Path for this secret** field, enter your path (for example, `secretKV`).
10. In the **Secret data** section fields: See image.
  1. Enter `username`. For the corresponding value, enter your dedicated Cloud Connector deployment username. Click **Add**.
  2. Enter `password`. For the corresponding value, enter your dedicated Cloud Connector deployment password. Click **Add**.
  3. Enter `api_key`. For the corresponding value, enter the value you copied from the [API Key Management](https://help.zscaler.com/cloud-branch-connector/about-api-key-management) page in the Zscaler Admin Console.
11. Click **Save**.

To enable Vault to authenticate with GCP, perform the following procedures in the [GCP Console](https://console.cloud.google.com/):

- a. Create a service account for Vault to authenticate with GCP.
- b. Create a service account key credential file.

Instead of using the predefined role as described in this procedure, you can create a custom role and assign the following 5 required permissions: **compute.instanceGroups.list**,**compute.instances.get**,**iam.serviceAccountKeys.get**,**iam.serviceAccounts.get**, and **iamService.signJwt**. (The predefined role has additional roles assigned to it.)

1. Log in to the [GCP Console](https://console.cloud.google.com/).
2. From the left-side navigation, select **IAM & Admin** > **Service Accounts**.
3. Click **Create Service Account**.
4. In the **Service account details** section:
  - **Service account name**: Enter a unique display name for the service account. GCP generates a service account ID based on this name.
  - **Service account ID**: If necessary, change the ID. You cannot change the ID after the service account is created.
  - **Service account description**: (Optional) Enter a description of the service account's purpose. See image.
5. Click **Create and Continue**.
6. On the **Grant this service account access to project** page, from the **Role**drop-down menu, select **Service Account Key Admin**. See image.
7. Click **Done** to create the service account.

1. Navigate to **IAM & Admin** > **Service Accounts**.
2. Select the Vault service account and then click **Keys**.
3. From the **Keys**page, click **Add Key** > **Create new key**.
4. Select **JSON**as the **Key type**, then click **Create**. The private key downloads to your computer. See image.
5. Copy the JSON file to a secure location. You will need this file in the next section.

To enable GCP to authenticate with Vault, perform the following procedures in the [HashiCorp Cloud Portal](https://portal.cloud.hashicorp.com/):

- a. Enable the GCP secrets engine.
- b. Configure the GCP authentication method to use the Vault service account credentials.
- c. Create a policy file and policy.
- d. Create an access role for an IAM service account.

1. Log in to the [HashiCorp Cloud portal](https://portal.cloud.hashicorp.com/) and navigate to your Vault (**Vault Dedicated** > <Vault Cluster Name> > **Launch web UI**).
2. From the left-side navigation, select **Secrets Engines**.
3. On the **Secrets Engines** page, click **Enable new engine**. The **Enable a Secrets Engine** page appears.
4. In the Cloud section, click **Google Cloud**. See image.
5. Another **Enable a Secrets Engine** page appears. In the **Path** field, enter the path (for example, `gcp`).
6. Click **Enable engine**.

1. From the left-side navigation, select **Access** > **Authentication methods**.
2. Select **gcp**. The gcp page opens.
3. On the **Configuration**tab, click **Configure**. The **Configure Google Cloud** page appears.
4. Under **Credentials**, click **Choose File**. See image.
5. Navigate to and select the **VaultServiceAccountKey.json** file you created in the previous section.

You must create a policy that grants read and list capabilities to access your secrets path.

1. From the left-side navigation, select **Policies**> **ACL Policies**.
2. Click **Create ACL policy**. In the **Create ACL Policy** dialog box:
  1. **Name**. Enter a name for the new policy (for example, `gcp-policy`).
  2. **Policy**: Enter the ACL policy rules as shown below: `# Read permission on the k/v secrets path "/secretKV/*" capabilities = ["read", "list"] }`where `path` is the **Path for this secret** value you provided in Set up the HashiCorp Vault and secrets (in this example, `secretKV`), and the `capabilities` are `read` and `list`.
  3. Click **Create policy**.

You must use the Vault CLI to create this role.

1. Open the Vault cluster overview page (<Vault Cluster Name> > **Overview**).
2. Under **Quick actions**, select **How to access via**> **Command Line (CLI)**.
3. Enter the following: `vault write auth/gcp/role/"<Name of Role>" \ type="iam" \ policies="<Name of Policy You Created>" \ bound_service_accounts="<GCP Service Email for Cloud Connector Service Account>" max_jwt_exp="60m"`where `bound_service_accounts` is the email address associated with the [VM service account](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform#VMServiceAcct) you created previously. For example: `vault write Auth/gcp/role/cc-vm-service-account \ type="iam" \ policies="gcp_policy" \ bound_service_accounts="cc-vm-service-account@cc-abc-123456.iam.gserviceaccount.com" \ max_jwt_exp="60m"`

Gather the following information to respond to Terraform deployment wizard prompts.

- From the [HashiCorp Cloud Portal](https://portal.cloud.hashicorp.com/):
  - Cluster Public URL. Navigate to your Vault cluster page, and in the Cluster URLs section, click **Public**. See image.
  - Full API path for the secret. Navigate to your secret page. The **API path** is displayed in the Paths section. See image.
  - Name of the access role you created for an IAM service account.
- From the [Google Cloud Portal](https://console.cloud.google.com/) (if you answered that you already have a service account when prompted by the Terraform wizard):
  - [Service Account email from Vault service account details](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform#VMServiceAcct). You must have access to the service account to see this information.

[Image: Selecting admin as the namespace]

[Image: Creating secrets for KV Secrets Engine]

[Image: Creating secrets for KV Secrets Engine]

[Image: Creating a secret for KV Secrets Engine]

[Image: Creating service account for Vault to authenticate with GCP]

[Image: Selecting Service Account Key Admin role]

[Image: Create private key in Google Cloud Platform]

[Image: Enabling the Google Cloud secrets engine]

[Image: Selecting JSON file for Vault to communicate with Google Cloud]

[Image: Copying the cluster URL]

[Image: Finding the API path]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/supported-regions-zero-trust-gateways","lastmod":"2026-12-08T09:48Z","nid":"1538721"} -->
## Supported Regions for Zero Trust Gateways

- Source: https://help.zscaler.com/zero-trust-cloud/supported-regions-zero-trust-gateways
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zero Trust Gateway Management > Supported Regions for Zero Trust Gateways
- Last modified: 2026-12-08T09:48Z
- Summary: Information about the supported regions for Zscaler Zero Trust Gateways in the Zscaler Admin Console.

Zscaler Zero Trust Gateways are supported in the following regions:

## Amazon Web Services

| **Region Code** | **Display Name** | **Location** |
| --- | --- | --- |
| us-east-1 | US East (N. Virginia) | Virginia, USA |
| us-east-2 | US East (Ohio) | Ohio, USA |
| us-west-1 | US West (N. California) | California, USA |
| us-west-2 | US West (Oregon) | Oregon, USA |
| eu-north-1 | Europe (Stockholm) | Stockholm, Sweden |
| eu-central-1 | Europe (Frankfurt) | Frankfurt, Germany |
| eu-south-2 | Europe (Spain) | Madrid, Spain |
| eu-west-1 | Europe (Ireland) | Dublin, Ireland |
| eu-west-2 | Europe (London) | London, UK |
| eu-west-3 | Europe (Paris) | Paris, France |
| ap-south-1 | Asia Pacific (Mumbai) | Mumbai, India |
| ap-south-2 | Asia Pacific (Hyderabad) | Hyderabad, India |
| ap-southeast-1 | Asia Pacific (Singapore) | Singapore |
| ap-southeast-2 | Asia Pacific (Sydney) | Sydney, Australia |
| ap-southeast-4 | Asia Pacific (Melbourne) | Melbourne, Australia |
| ap-southeast-5 | Asia Pacific (Malaysia) | Malaysia |
| ap-northeast-1 | Asia Pacific (Tokyo) | Tokyo, Japan |
| ap-northeast-2 | Asia Pacific (Seoul) | Seoul, South Korea |
| ap-northeast-3 | Asia Pacific (Osaka) | Osaka, Japan |
| ca-central-1 | Canada (Central) | Montreal, Canada |
| sa-east-1 | South America (São Paulo) | São Paulo, Brazil |
| il-central-1 | Israel (Tel Aviv) | Tel Aviv, Israel |

## Google Cloud Platform

| **Region Code** | **Location** |
| --- | --- |
| us-west1 | Oregon, USA |
| us-west2 | Los Angeles, California, USA |
| us-west3 | Salt Lake City, Utah, USA |
| us-west4 | Las Vegas, Nevada, USA |
| us-east1 | South Carolina, USA |
| us-east4 | N. Virginia, USA |
| us-east5 | Columbus, Ohio, USA |
| us-central1 | Iowa, USA |
| us-south1 | Dallas, Texas, USA |
| europe-west1 | Belgium |
| europe-west3 | Frankfurt, Germany |
| europe-west4 | Netherlands |
| australia-southeast1 | Sydney, Australia |
| asia-south1 | Mumbai, India |
| asia-south2 | Delhi, India |
| asia-southeast1 | Singapore |

If you are interested in support for a region that is currently unavailable, contact Zscaler Support.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/troubleshooting-cloud-connector-amazon-web-services","lastmod":"2026-12-09T17:22Z","nid":"1420646"} -->
## Troubleshooting Cloud Connector with Amazon Web Services

- Source: https://help.zscaler.com/zero-trust-cloud/troubleshooting-cloud-connector-amazon-web-services
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Troubleshooting > Cloud Connector Troubleshooting > Troubleshooting Cloud Connector with Amazon Web Services
- Last modified: 2026-12-09T17:22Z
- Summary: Information on various issue that may occur in the Zscaler Cloud Connector and their solutions.

This article provides troubleshooting information and guidelines for [Cloud Connector deployment in Amazon Web Services (AWS)](https://help.zscaler.com/cloud-branch-connector/deploying-cloud-connector-amazon-web-services). You can review issues and corresponding solutions for Zscaler Cloud Connector.

- Deployed Cloud Connector is not displayed in the Zscaler Admin Console
- Unable to log in to the Zscaler Admin Console
- Workloads unable to access internet applications
- Workloads unable to access private applications
- Traffic is not restored after a Cloud Connector failure
- Cloud Connector experiencing connectivity disruptions
- Cloud Connector experiencing elevated CPU utilization

The deployed Cloud Connector might not be visible in the Zscaler Admin Console for various reasons. The following tables list provisioning and deployment issues and their corresponding troubleshooting actions.

## Provisioning Issues

| Potential Causes | Troubleshooting Action |
| --- | --- |
| The Cloud Connector instance state is not running after 20 minutes, or the status check is not **2/2 checks passed** after 10 minutes. | In the AWS Management Console: Select the Cloud Connector instance and click**Actions**.; Navigate to the **Monitor and troubleshoot**submenu and select **Get system log**.; Copy the **Get system log** information into your desired text editor.; From the **Monitor and troubleshoot** submenu, select **Get instance screenshot**.; Download the selected get instance screenshot.; Reboot the instance by clicking **Instance state**, followed by **Reboot instance**.; If the appliance does not proceed after rebooting and indicate two of two checks have passed, delete and re-create the appliance. |
| Cloud Connector does not appear in the Zscaler Admin Console after provisioning. | Confirm the following: The [cloud provisioning template](https://help.zscaler.com/cloud-branch-connector/about-cloud-provisioning-templates) in the Zscaler Admin Console is for AWS.; The CloudFormation or Terraform [cloud automation script](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector) process used the correct provisioning URL. If it used an incorrect provisioning URL, remove the instance and create a new instance.; AWS Secrets Manager has the correct secret credentials (api_key, Zscaler Admin Console username, and Zscaler Admin Console password).; The role assigned to the Cloud & Branch Connector username has the **Cloud Connector Provisioning** and **Location Management** permissions assigned.; Network connectivity is configured correctly. Verify route tables, NAT gateway, and the internet gateway. To test, from the Cloud Connector appliance console, attempt to ping or cURL a destination on the internet.; Security configuration within AWS is accurate. Inbound and outbound access is verified by security groups and network access control lists (ACLs).; The workload traffic that transits the Cloud Connector is included in the security group and network ACL rule sets.; The bootstrap file (userdata.cfg) was properly imported into the Cloud Connector. You can verify this by logging into the appliance via SSH and issuing the following command: cat /etc/cloud/cloud.cfg.d/userdata.cfg. Confirm that Terraform and CloudFormation variables are present in this file. If the variables are not present, re-create the appliance.; The Identity Access Management (IAM) role attached to the Cloud Connector Amazon Machine Image (AMI) instance in AWS has the SecretsManagerRead policy attached to it. If it does not, attach the correct IAM role and re-create a new Cloud Connector instance in the AWS Management Console. To avoid access issues with the Cloud Connector instance, make sure to replicate the AWS Secrets Manager from a working region to new regions.; The instance types are supported in the AWS Marketplace. Zscaler recommends deploying with m6i.large or m6i.4xlarge instance types. |
| Cloud Connector does not automatically update and cannot reach the package repository. | Perform the following reachability checks from the Cloud Connector console: Verify that pkg-repo.zscaler.com is reachable on TCP port 443 by running either telnet pkg-repo.zscaler.com 443 or curl pkg-repo.zscaler.com 443.; Check whether Cloud Connector received a 500 response from the server indicating that connectivity has succeeded. If the request times out, verify the AWS network configuration (NAT gateway, route table, and internet gateway).; Run the pkg info \| grep certificates command to verify that the certificate bundle is present.; Run the sudo pkg update command to verify the software update. |
| CloudFormation built-in rules and constraints are not satisfied due to user input error. | Verify the following: There is no mismatch with the CloudFormation stack parameters: virtual private cloud (VPC), subnet, and availability zone.; The provisioning URL field is not empty and is in the correct format. |
| Security admin IAM user permissions are not set correctly for Cloud Connector deployment. | Verify that the security admin IAM user has the following access: Full access to the AWS Management Console; Full access to the AWS Secrets Manager; Full access to Amazon CloudWatch Events; Full access to AWS CloudFormation; Full access to AWS Lamda ServiceCreate the following policies and roles: { “Version”: “2012-10-17", “Statement”: [ { “Sid”: “VisualEditor0”, “Effect”: “Allow”, “Action”: [ “cloudformation:CreateUploadBucket”, “aws-marketplace:ViewSubscriptions”, “cloudformation:ListStacks”, “aws-marketplace:ListBuilds”, “sns:ListTopics”, “s3:CreateBucket”, “aws-marketplace:Subscribe”, “s3:PutObject”, “aws-marketplace:StartBuild”, “ssm:DescribeParameters”, “route53:ListTrafficPolicies”, “route53:GetHostedZoneCount”, “secretsmanager:ListSecrets” ], “Resource”: “*” }, { “Sid”: “VisualEditor1”, “Effect”: “Allow”, “Action”: [ “logs:ListTagsLogGroup”, “iam:CreateInstanceProfile”, “route53resolver:GetResolverRuleAssociation”, “secretsmanager:DescribeSecret”, “secretsmanager:PutSecretValue”, “route53resolver:ListTagsForResource”, “secretsmanager:CreateSecret”, “iam:RemoveRoleFromInstanceProfile”, “iam:DeletePolicy”, “iam:CreateRole”, “iam:AttachRolePolicy”, “iam:PutRolePolicy”, “ssm:GetParameter”, “iam:AddRoleToInstanceProfile”, “route53resolver:DisassociateResolverRule”, “route53resolver:CreateResolverEndpoint”, “iam:ListInstanceProfilesForRole”, “ssm:DeleteParameter”, “iam:PassRole”, “iam:DetachRolePolicy”, “secretsmanager:GetSecretValue”, “iam:ListAttachedRolePolicies”, “iam:DeleteRolePolicy”, “route53resolver:GetResolverRule”, “route53resolver:DeleteResolverEndpoint”, “iam:DeleteInstanceProfile”, “iam:GetRole”, “iam:GetInstanceProfile”, “logs:DeleteLogGroup”, “route53resolver:DeleteResolverRule”, “route53resolver:AssociateResolverRule”, “iam:DeleteRole”, “ssm:GetParameters”, “route53resolver:GetResolverEndpoint”, “logs:CreateLogGroup”, “ssm:DeleteParameters”, “ssm:PutParameter”, “iam:CreatePolicy”, “route53resolver:ListResolverEndpointIpAddresses”, “iam:ListPolicyVersions”, “ssm:ListTagsForResource”, “iam:GetRolePolicy”, “route53resolver:CreateResolverRule” ], “Resource”: [ “arn:aws:ssm:*:awsaccountnumber:parameter/*“, “arn:aws:logs:*:awsaccountnumber:log-group:*“, “arn:aws:iam::awsaccountnumber:instance-profile/*“, “arn:aws:iam::awsaccountnumber:policy/*“, “arn:aws:iam::awsaccountnumber:role/*“, “arn:aws:route53resolver:*:awsaccountnumber:resolver-endpoint/*“, “arn:aws:route53resolver:*:awsaccountnumber:resolver-rule/*“, “arn:aws:secretsmanager:*:awsaccountnumber:secret:*” ] } ] } |
| CloudFormation stack fails to deploy. Resources and the stack are deleted. | Investigate the event log for errors.; Confirm that the user has the correct permissions.; Verify that Supported Images in the AWS Marketplace terms and conditions were accepted before deploying to the AWS account for the first time. Navigate to the Cloud Connector offering in the [AWS Marketplace](http://aws.amazon.com/marketplace/pp/prodview-cvzx4oiv7oljm)and accept the terms and conditions. |
| Terraform script fails to deploy resources. | Verify Terraform credentials (i.e., Access Key/Secret Key).; Verify that the user has permissions to create VPC, NAT Gateway, GWLB, IAM, EC2, Elastic IP, Route Tables, Subnets, Security Groups, etc. |

## Deployment Issues

| Error | Troubleshooting Action |
| --- | --- |
| AWS Cloud Connector is in the wrong geolocation in the Zscaler Admin Console. | Ensure that the Cloud Connector Service Interface is associated with the correct NAT gateway and that the NAT gateway has the correct elastic IP address assigned. If you are not using a NAT gateway, ensure that the public or elastic IP associated with the elastic network interface (ENI) of Cloud Connector is correct. |
| AWS Cloud Connector is in an inactive state. | Verify the following: The registration and policy fetch are correct. To check, contact Zscaler Support.; The Cloud Connector instance is up and running within the AWS Management Console.; The Zscaler Admin Console can be reached from your VPC/Subnet.; AWS Secrets Manager has the correct secret credentials in case of a secrets rotation.; The network is connected. Verify by checking the route tables, NAT gateway, and internet gateway configurations.; The security group or network ACL is not blocking the Cloud Connector TCP/UDP 443. |
| The Internet & SaaS gateway IP address in the Zscaler Admin Console is not populated, and the tunnel is not established. | Verify the following: The service security group is not blocking access to the management interface (TCP/UDP 443) and the network ACL. You can find a list of Zscaler IP addresses here: [https://config.zscaler.com](http://config.zscaler.com); In the Zscaler Admin Console, check the Internet & SaaS gateway configuration. Ensure that **Gateway configuration** is set to **Auto** or **Manual** (with the proper Service Location set), or in the case of Override, the proper IP Address is input.; The PAC file for pac.<cloudname>.net is reachable from the customer's VPC or subnet. |
| Cloud Connector could not enroll in Private Access. | If the user deploys more than 100 Cloud Connectors within a group and within the same VPC or availability zone, then the Private Access enrollment fails. Contact Zscaler Support. |
| AWS Cloud Connector does not have an assigned Private Access Private Service Edge or Private Access Public Service Edge IP address, resulting in a DNS or reachability issue. | Verify the following: The DNS to ec2br.prod.zpath.net is resolvable from the Cloud Connector.; The connection to TCP/UDP port 443 is allowed in the network ACL. You can find a list of Zscaler IP addresses here: [https://config.zscaler.com](http://config.zscaler.com) |

| Potential Causes | Troubleshooting Action |
| --- | --- |
| Account not created. | Contact Zscaler Support. |
| Cloud Connector SKUs not enabled. | Contact Zscaler Support. |
| Authentication failed. | Verify that the username and all credentials are valid. In the Zscaler Admin Console, confirm the admin. |
| User could not access single sign-on (SSO) from the Zscaler Admin Console. | Contact Zscaler Support. |

The traffic from the Cloud Connector instance might not be able to reach internet applications.

Check the following areas to determine what is preventing the traffic connection:

| **Potential Causes** | **Troubleshooting Action** |
| --- | --- |
| The firewall policy to the Cloud Connector. | Verify the following: The firewall policy (network security group, security group, and network ACL) to the Cloud Connector does not prevent connection.; The Internet & SaaS firewall policy allows traffic through the Cloud Connector. |
| The connectivity from Cloud Connector to Internet & SaaS. | Verify the following: In the Zscaler Admin Console, the [Internet Access Gateway](https://help.zscaler.com/cloud-branch-connector/about-zia-gateways) is populated.; Session logs display the Cloud Connector self-traffic.; Your tunnel insights are displayed from the Internet & SaaS tunnel insights.; You can view your assigned Internet & SaaS cloud. If not, verify network connectivity.; The security group is not blocking outbound TCP/UDP 443 access to Internet & SaaS cloud.; The network ACL does not block outbound TCP/UDP 443 access to the Internet & SaaS cloud. |
| The ingress routing to the Cloud Connector. | Verify the following: The routing of the workload subnet does not interfere with the connection. Configure a default route and associate the route to the ENI of the Cloud Connector Service Interface.; The network ACL on the Cloud Connector subnet does not restrict access from the workload subnet.; The security group on the Cloud Connector service ENI does not restrict access from the workload. |
| The egress path from the Cloud Connector. | Verify the following: The gateway configuration does not interfere with the connection.; In the Zscaler Admin Console, the forwarding policy is set up correctly.; The network ACL and other services on egress are functional. |
| The status of the Cloud Connector. | Verify the following: The Amazon Machine Image (AMI) status of the Cloud Connector in AWS and the Zscaler Admin Console.; The service status of the Cloud Connector in AWS. |
| Incorrect or incompatible AMI and deployment templates. | Verify the following: You are deploying the [latest templates](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector) and [AMI](https://help.zscaler.com/cloud-branch-connector/identifying-zscaler-cloud-connector-version).; For non-auto scaling deployments that were deployed before AWS AMI version ZS6.1.25.0, the service interface is device index 1. Cloud Connector AMIs released after October 19, 2023 have the service interface as device index 0. |
| Gateway load balancer target group is showing target Cloud Connector instance as unhealthy. | Verify the following: The target IP is correct. For non-auto scaling deployments, this is the service interface device index 0. For auto scaling deployments, this is the EC2 instance ID.; The status of the instance is healthy. From the Zscaler Admin Console dashboard, check the health status reported and any error codes or messages. |
| Connectivity issues between Cloud Connectors within a group or cluster. | Verify the following: All Cloud Connectors communicate with each other within a given connector group or cluster via their service interface(s) to share information such as fully qualified domain name (FQDN)/wildcard FQDN synchronization.; No firewall or security groups are blocking network communications between Cloud Connectors within a given VPC/VNet and their availability zones. |

To enable Auto Scaling, contact Zscaler Support.

If your workloads are unable to access private applications, verify the following:

- The parameters in the CloudFormation template that pertain to the Private Access endpoints are accurate.
- The application name matches the route53 configuration.
- The application is available from the Zscaler Admin Console.

If your traffic is not restored after Cloud Connector's connection failure, verify the following:

- The Cloud Connector backup instance is in good health with the high-availability model.
- The Cloud Connector instance is healthy in the Gateway Load Balancer console of AWS.

To avoid connectivity disruptions and/or unreachable destinations, source/destination checks must be disabled in the AWS Management Console.

To verify that the source/destination check setting is disabled:

1. Log in to the AWS Management Console.
2. In the **Search** field, enter `EC2`. Select **EC2**. The **EC2 Dashboard** appears.
3. On the **EC2 Dashboard**, from the left-side navigation, under **Instances**, select **Instances**.
4. On the **Instances** page, select your NAT instance.
5. On the **Instance summary** page, select **Actions**. See image.
6. From the **Actions** drop-down menu, select **Networking** > **Change source/destination check**. The **Change Source / destination check** window appears. See image.
7. In the **Change source/destination check** window, select the **Stop** checkbox. See image.
8. Click **Save**.

CPU metrics at the virtual machine (VM) level can appear artificially high due to hypervisor differences, CPU scheduling reporting, and guest/host metric calculations. AWS monitoring might show elevated CPU values even when the Cloud Connector is operating normally. Use the SMEDGE utilization metric as the authoritative indicator for health and capacity monitoring. AWS VM-level CPU metrics should only be used for supplementary infrastructure visibility, not as the definitive measure of CPU usage. Traffic throughput and latency are unaffected as long as the SMEDGE process is not spiking.

If AWS reports high CPU usage, check the SMEDGE utilization metric to assess the processing load:

- Normal SMEDGE utilization: Traffic is unaffected, and the VM is operating within expected limits. No action is required.
- Spiking SMEDGE utilization: Data-plane load and capacity limits are being reached.

Occasionally, you might need to access the Cloud Connector appliance’s CLI for troubleshooting or monitoring purposes. To access the CLI:

- Bastion Host
- Management Interface Elastic IP Address

A Bastion host is a lightweight EC2 instance installed within the same subnet as the Cloud Connector Service Interface or Management Interface. This option leverages SSH as the connection protocol. Therefore, you must have access to the SSH key pair used when instantiating the appliances. Configure SSH keys exclusively using Terraform during deployment.

When using Terraform to configure new appliances, a Bastion host is automatically created for management and troubleshooting purposes.

To access the appliance management interface remotely via Bastion host:

1. Log in to the AWS Management Console.
2. In the **Search** field, enter `EC2`. Select **EC2**. The **EC2 Dashboard** appears. See image.
3. On the **EC2 Dashboard** page, under **Resources**, select **Elastic IPs**. The **Elastic IPs** page appears. See image.
4. On the **Elastic IPs** page, click **Allocate Elastic IP address**. See image.
5. In the **Allocate Elastic IP address** window, configure the **Elastic IP address settings** based on your preferences, and then click **Allocate**. See image.
6. In the **Elastic IP address allocated successfully** window, click **Associate this Elastic IP address**. Alternatively, select the checkbox of the Elastic IP address you created. Then, click **Actions** and from the drop-down menu, select **Associate Elastic IP address**. The **Associate Elastic IP address** page appears. See image.
7. On the **Associate Elastic IP address** page, configure the following settings: See image.
  - **Resource type**: Select **Network interface**.
  - **Network interface**: Choose the Elastic Network Interface (ENI) of the Bastion host.
  - **Private IP address**: Choose a private IP address to associate with the Elastic IP address.
  - **Reassociation**: To enable the Elastic IP address to be reassociated with a different resource when it is already associated with a resource, select the checkbox. When complete, click **Associate**.
8. In the **Search** field, enter `VPC`. Select **VPC**. The **VPC Dashboard** appears. See image.
9. On the **VPC Dashboard** page, in the left-side navigation, select **Route tables**. The **Route tables** page appears. See image. Before creating or configuring your route table, identify your [public IP Address](https://ip.zscaler.com). This is the address that your SSH management traffic comes from.
10. On the **Route tables** page, select the checkbox of the route table. Then, from the **Actions** drop-down menu, select **Edit routes**. The **Edit routes** page appears. See image.
11. On the **Edit routes** page: See image.
  1. In the **Destination** field, enter your public IP address.
  2. In the **Target field**, enter the internet gateway (IGW) of your Amazon VPC.
  3. Click **Save changes**.
12. In the **Search** field, enter `EC2`. Select **EC2**. The **EC2 Dashboard** appears. See image.
13. On the **EC2 Dashboard**, under **Resources**, select **Security groups**. See image.
14. On the **Security Groups** page, select the checkbox of the security group. Then, click **Actions** and from the drop-down menu, select **Edit inbound rules**. See image.
15. On the **Edit inbound rules** page, update the Network ACL and/or Security Group ACLs to allow inbound SSH traffic from your public IP address to the Bastion host. Zscaler highly recommends that your inbound rules are restricted to your known management IP address sources.
16. From your management host, use your preferred SSH client to Secure Socket Shell (SSH) to the Cloud Connector. The administrative login for the appliance is `zsroot`. For Linux terminal SSH clients, enter the command `ssh -i mySshKey.pem zsroot@100.64.0.1`.

Cloud Connector appliances have a dedicated management interface installed, by default, in the same subnet as the Service Interface. This option leverages SSH as the connection protocol. Hence, you must have access to the SSH key pair used when instantiating the appliances.

To access the appliance management interface remotely:

1. Log in to the AWS Management Console.
2. In the **Search** field, enter `EC2`. Select **EC2**. The **EC2 Dashboard** appears. See image.
3. On the **EC2 Dashboard**, under **Resources**, select **Elastic IPs**. The **Elastic IPs** page appears. See image.
4. On the **Elastic IPs** page, select **Allocate Elastic IP address**. See image.
5. In the **Allocate Elastic IP address** window, configure the **Elastic IP address settings** based on your preferences, and then click **Allocate**. See image.
6. In the **Elastic IP address allocated successfully** window, click **Associate this Elastic IP address**. Alternatively, select the checkbox of the Elastic IP address you created. Then, click **Actions** and from the drop-down menu, select **Associate Elastic IP address**. The **Associate Elastic IP address** page appears. See image.
7. On the **Associate Elastic IP address** page, configure the following settings:
  - **Resource type**: Select **Network interface**.
  - **Network interface**: Choose the Elastic Network Interface (ENI) of the Management and Service Interface Subnet.
  - **Private IP address**: Choose a private IP address to associate with the Elastic IP address.
  - **Reassociation**: To enable the Elastic IP address to be reassociated with a different resource when it is already associated with a resource, select the checkbox. When complete, click **Associate**. See image.
8. In the **Search** field, enter `VPC`. Select **VPC**. The **VPC Dashboard** appears. See image.
9. On the **VPC Dashboard** page, in the left-side navigation, select **Route tables**. The **Route tables** page appears. See image. Before creating or configuring your route table, identify your [public IP Address](https://ip.zscaler.com). This is the address that your SSH management traffic is sourced from.
10. On the **Route tables** page, select the checkbox of the route table. Then, from the **Actions** drop-down menu, select **Edit routes**. The **Edit routes** page appears. See image.
11. On the **Edit routes** page:
  - In the **Destination** field, enter your public IP address.
  - In the **Target field**, enter the internet gateway (IGW) of your Amazon VPC.
  - Click **Save changes**. See image.
12. In the **Search** field, enter `EC2`. Select **EC2**. The **EC2 Dashboard** appears. See image.
13. On the **EC2 Dashboard**, under **Resources**, select **Security groups**. See image.
14. On the **Security Groups** page, select the checkbox of the security group. Then, click **Actions** and from the drop-down menu, click **Edit inbound rules**. See image.
15. On the **Edit inbound rules** page, update the Network ACL and/or Security Group ACLs to allow inbound SSH traffic from your public IP address to the Bastion host. Zscaler highly recommends that your inbound rules are restricted to your known management IP address sources.
16. From your management host, use your preferred SSH client to SSH to the Cloud Connector. The administrative login for the appliance is `zsroot`. For Linux terminal SSH clients, the command is `ssh -i mySshKey.pem zsroot@100.64.0.1`.

[Image: Searching EC2 in the AWS Management Console]

[Image: Selecting Elastic IPs under Resources in the AWS Management Console]

[Image: Selecting Allocate Elastic IP address in the AWS Management Console]

[Image: Configuring Elastic IP address settings in the Allocate Elastic IP address window of the AWS Management Console]

[Image: Clicking the Associate this Elastic IP address button in the AWS Management Console]

[Image: Configuring settings in the Associate Elastic IP address window of the AWS Management Console]

[Image: Selecting VPC under the Search field in the AWS Management Console]

[Image: Selecting Route tables from the left-side navigation of the VPC Dashboard in the AWS Management Console]

[Image: Selecting Edit routes on the Route tables page of the AWS Management Console]

[Image: Configuring settings on the Edit routes page of the AWS Management Console]

[Image: Searching EC2 in the AWS Management Console]

[Image: Selecting Security groups under Resources on the EC2 Dashboard of the AWS Management Console]

[Image: Selecting Edit inbound rules on the Security Groups page of the AWS Management Console]

[Image: Searching EC2 in the AWS Management Console]

[Image: Selecting Elastic IPs under Resources in the AWS Management Console]

[Image: Selecting Allocate Elastic IP address in the AWS Management Console]

[Image: Configuring Elastic IP address settings in the Allocate Elastic IP address window of the AWS Management Console]

[Image: Clicking the Associate this Elastic IP address button in the AWS Management Console]

[Image: Configuring settings in the Associate Elastic IP address window of the AWS Management Console]

[Image: Selecting VPC under the Search field in the AWS Management Console]

[Image: Selecting Route tables from the left-side navigation of the VPC Dashboard in the AWS Management Console]

[Image: Selecting Edit routes on the Route tables page of the AWS Management Console]

[Image: Configuring settings on the Edit routes page of the AWS Management Console]

[Image: Searching EC2 in the AWS Management Console]

[Image: Selecting Security groups under Resources in the EC2 Dashboard of the AWS Management Console]

[Image: Selecting Edit inbound rules on the Security Groups page of the AWS Management Console]

[Image: Selecting Actions from the upper-right corner of the NAT Instance summary page of the AWS Management Console]

[Image: Navigating to the Change source/destination check window in the AWS Management Console]

[Image: Selecting the Stop checkbox in the Change Source / destination check window of the AWS Management Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/troubleshooting-cloud-connector-google-cloud-platform","lastmod":"2026-12-09T17:25Z","nid":"1462141"} -->
## Troubleshooting Cloud Connector with Google Cloud Platform

- Source: https://help.zscaler.com/zero-trust-cloud/troubleshooting-cloud-connector-google-cloud-platform
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Troubleshooting > Cloud Connector Troubleshooting > Troubleshooting Cloud Connector with Google Cloud Platform
- Last modified: 2026-12-09T17:25Z
- Summary: Troubleshooting information and guidelines for deploying Zscaler Cloud Connector with Google Cloud Platform.

This article provides troubleshooting information and guidelines about [Cloud Connector deployment in Google Cloud Platform (GCP)](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform). You can learn about different issues, potential causes, and corresponding solutions for the deployed Zscaler Cloud Connector.

- Deployed Cloud Connector is not displayed in the Zscaler Admin Console
- Unable to log in to the Zscaler Admin Console
- Workloads unable to access internet applications
- Workloads unable to access private applications
- Unable to monitor Internet & SaaS traffic in the Zscaler Admin Console
- Unable to monitor Private Access traffic in the Zscaler Admin Console
- Traffic not restored on Cloud Connector failure
- Cloud Connector experiencing connectivity disruptions
- Cloud Connector experiencing elevated CPU utilization

The following tables list provisioning and deployment issues and their corresponding troubleshooting actions.

## Provisioning Issues

| Potential Causes | Troubleshooting Actions |
| --- | --- |
| Deployed Cloud Connector is not displayed in the Zscaler Admin Console. | Check whether user data is missing or is provided in an incorrect format. You can verify user data by reviewing the GCP Secret Manager, or by reviewing the User Data file located on the appliance here: /etc/cloud/cloud.cfg.d/userdata.cfgVerify the API Key (api-key).; Verify login credentials (username, password).; Verify that the provisioning URL is in the correct format and there are no spaces.; From the Zscaler Admin Console, verify that the Provisioning Template type is correct.; Check whether the Cloud Connector has sufficient privileges to the GCP Secret Manager. Ensure that the GCP Secret Manager API is enabled and that the Cloud Connector can access it. Also, ensure that the service account that the Cloud Connector is using has the **Secret Manager Secret Accessor** role assigned to it.; Verify the firewall rules to ensure that Cloud Connectors can reach the Zscaler cloud.; Verify that Cloud Connector can reach the package repository when using certificate authority. Verify that you can do a package update to confirm that the package repository is reachable and certificates are valid. Run the `sudo pkg update` command.; Verify DNS resolution. |
| Terraform script fails to create a virtual private cloud (VPC) in a greenfield deployment. | Check whether the user has surpassed the VPC creation limit. Also, verify that the service principal that Terraform is using has permissions to create new VPCs. |

## Deployment Issues

| Potential Causes | Troubleshooting Actions |
| --- | --- |
| Cloud Connector is in the wrong geolocation in the Zscaler Admin Console. | Verify that the outbound NAT and routing take the appropriate egress path. In the Zscaler Admin Console, confirm the public IP address. If the public IP address is correct, contact Zscaler Support. |
| Cloud Connector is in an inactive state. | Verify the following: The registration and policy fetch are correct. To check, contact Zscaler Support.; The Cloud Connector instance is up and running within the GCP Management Console.; The Zscaler Admin Console can be reached from the Cloud Connector VPC/subnet.; GCP Secret Manager has the correct secret credentials in case of a secrets rotation.; The network is connected. Verify the route tables, Cloud NAT, and DNS.; The firewall rule is not blocking the Cloud Connector TCP/UDP 443 traffic. |
| In the Zscaler Admin Console, the Internet & SaaS gateway IP address is not populated. | From the Zscaler Admin Console, check the Internet & SaaS gateway configuration. If the gateway configuration is not set correctly, contact Zscaler Support. |

| Potential Causes | Troubleshooting Action |
| --- | --- |
| Account not created. | Contact Zscaler Support. |
| Cloud Connector SKUs not enabled. | Contact Zscaler Support. |
| Authentication failed. | Verify that the username and all credentials are valid. In the Zscaler Admin Console, confirm that the admin exists. |
| User could not access single sign-on (SSO) from the Zscaler Admin Console. | Contact Zscaler Support. |

The traffic from the deployed Cloud Connector might not be able to reach internet applications.

Check the following areas to isolate and identify what is preventing the traffic connection:

| **Potential Causes** | **Troubleshooting Action** |
| --- | --- |
| The firewall policy attached to the Cloud Connector | Verify that the Internet & SaaS firewall policy is not blocking any outbound traffic. |
| The connectivity from the Cloud Connector to Internet & SaaS | Verify the following: In the Zscaler Admin Console, the [Internet Access Gateway](https://help.zscaler.com/cloud-branch-connector/about-internet-access-gateways) is populated; Session logs display the Cloud Connector self-traffic.; In the Zscaler Admin Console, your tunnel insights are displayed. |
| The ingress routing to the Cloud Connector | Verify the following: The routing of the workloads. Depending on the architecture chosen, review network tags to ensure that workloads are using the correct default route.; The firewall rule on the workload. |
| The egress path from the Cloud Connector | Verify the following: The gateway configuration.; The forwarding policy in the Zscaler Admin Console.; The firewall rules and other services on egress.; The routing of the Cloud Connector. Depending on the architecture chosen, review network tags to ensure that the Cloud Connectors are using the correct default route. |
| The status of the Cloud Connector | Verify the following: The virtual machine (VM) status of the Cloud Connector; The service status of the Cloud Connector |
| Connectivity issues between Cloud Connectors within a group or cluster | Verify the following: All Cloud Connectors communicate with each other within a given connector group or cluster via their service interface(s) to share information such as FQDN/wildcard FQDN synchronization.; No firewall or security groups are blocking network communications between Cloud Connectors within a given VPC/VNet and their availability zones. |

If your workloads are unable to access private applications, verify the following:

- The parameters in the Terraform template that pertain to the Private Access endpoints are accurate (specifically, the GCP Cloud DNS forwarding rules).
- The application name matches the GCP Cloud DNS forwarding configuration.
- The application is available from the Zscaler Admin Console.
- If FQDN-based Private Access App Segments are in use, verify that DNS is passing through the Cloud Connector.

If you are unable to monitor Internet & SaaS traffic in the Zscaler Admin Console, verify the following:

- The Cloud Connector location created in the Zscaler Admin Console is registered in the Zscaler Admin Console.
- The tunnel logs in the Zscaler Admin Console are showing traffic to Internet & SaaS.
- When filtering traffic in the Zscaler Admin Console, you use the Internet & SaaS filter.
- In the Zscaler Admin Console traffic forwarding rules drop-down menu, the [traffic forwarding method is Internet & SaaS](https://help.zscaler.com/cloud-branch-connector/configuring-traffic-forwarding-rule#zia).

If you are unable to monitor Private Access traffic in the Zscaler Admin Console, verify the following:

- The Cloud Connector is registered in the Zscaler Admin Console.
- In the Zscaler Admin Console, the forwarding filter is Private Access.
- In the Zscaler Admin Console, policy is configured correctly. Ensure that access policies and client forwarding policies are working.

If your traffic is not restored after Cloud Connector connection failure, verify the following:

- The Cloud Connector backup instance is in good health with the high-availability model.
- In the Load Balancing console of GCP, the Cloud Connector instance is healthy.

To avoid connectivity disruptions and/or unreachable destinations, IP forwarding must be enabled on the Cloud Connector service interface. The IP Forwarding setting is enabled by default on the service NIC of the Cloud Connector with the Zscaler Terraform deployment script. You can verify the setting from the GCP console. If the setting has been disabled, refer to the [GCP documentation](https://cloud.google.com/compute/docs/instances/update-instance-properties#updatable-properties) to re-enable the setting.

Configure SSH keys exclusively using Terraform during deployment.

VM-level CPU metrics can appear artificially high due to hypervisor differences, CPU scheduling reporting, and guest/host metric calculations. GCP monitoring might show elevated CPU values even when the Cloud Connector is operating normally. Use the SMEDGE utilization metric as the authoritative indicator for health and capacity monitoring. GCP VM-level CPU metrics should only be used for supplementary infrastructure visibility, not as the definitive measure of CPU usage. Traffic throughput and latency are unaffected as long as the SMEDGE process is not spiking.

If GCP reports high CPU usage, check the SMEDGE utilization metric to assess the processing load:

- Normal SMEDGE utilization: Traffic is unaffected, and the VM is operating within expected limits. No action is required.
- Spiking SMEDGE utilization: Data-plane load and capacity limits are being reached.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/troubleshooting-cloud-connector-hashicorp-vault-google-cloud-platform","lastmod":"2026-12-09T17:26Z","nid":"1515891"} -->
## Troubleshooting Cloud Connector with HashiCorp Vault for Google Cloud Platform

- Source: https://help.zscaler.com/zero-trust-cloud/troubleshooting-cloud-connector-hashicorp-vault-google-cloud-platform
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Troubleshooting > Cloud Connector Troubleshooting > Troubleshooting Cloud Connector with HashiCorp Vault for Google Cloud Platform
- Last modified: 2026-12-09T17:26Z
- Summary: Troubleshooting Cloud Connector with HashiCorp Vault for Google Cloud Platform.

This article provides troubleshooting information and guidelines about Cloud Connector deployment in Google Cloud Platform (GCP) with HashiCorp Vault, described in [Storing Your Secret Credentials in HashiCorp Vault for Google Cloud Platform-Based Cloud Connectors](https://help.zscaler.com/cloud-branch-connector/storing-your-secret-credentials-hashicorp-vault) and [Deploying Zscaler Cloud Connector on the Google Cloud Platform](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-google-cloud-platform). You can learn about different issues, potential causes, and corresponding solutions for the deployed Zscaler Cloud Connectors.

## Prerequisites

To troubleshoot your Cloud Connector, ensure that you have the following:

- In GCP:
  - Access to the GCP console: The ability to view and modify settings and IAM service accounts and roles in GCP.
  - Vault/GCP sync service account: A service account with the secrets JSON file exported from GCP and uploaded to HashiCorp with the **Service Account Key Admin** GCP role.
  - Cloud Connector virtual machine (VM) service account: A service account assigned to the VM at deployment and referenced in HashiCorp as `bound_service_accounts` with the **Service Account Token Creator** GCP role.
- In HashiCorp:
  - Access to the Vault CLI: The ability to view and modify settings in the Vault CLI.
  - Vault address: The URL of your Vault instance.
  - Secret path: The path within the Vault where secrets are stored.
  - GCP IAM authentication: Ensure that the GCP auth method is enabled.
  - GCP IAM role: The GCP IAM type authentication role.

## Troubleshooting

The following is a step-by-step troubleshooting guide for Cloud Connector deployment in GCP with HashiCorp:

- Verify the VM service account configuration
- Verify the VM configuration
- Verify the Vault configuration
- Verify your VM network connectivity

The following table displays common issues and resolutions:

| **Potential Causes** | **Troubleshooting Action** |
| --- | --- |
| Permission is denied or authentication fails. | Verify the following: The service account assigned to the Cloud Connector VMs has the **Service Account Token Creator** role.; The service account is included in the Vault's `bound_service_accounts`.; `max_jwt_exp` is correctly set in the Vault.; Check your GCP `jwt`: `https://jwt.ms/` |
| The Vault is unreachable from the VM, causing network connectivity issues. | Verify the following: Firewall rules allow outbound traffic to the Vault on port 8200.; The Vault address and DNS resolution are correct from the Cloud Connector.; There are no network outages or issues with connectivity or routing. |
| Your access is denied to the secret path after authentication succeeds. | Verify the following: The policies attached to the IAM authentication role include "read and list" permissions for the secret path.; The secret exists at the specified path.; There are no incorrectly spelled words or incorrect paths. |

To verify your service account configuration:

- Check the service account attached to the VM:
  1. Sign in to the [GCP console](https://console.cloud.google.com/).
  2. In the top-left corner of the console, select **Navigation menu (.)**.
  3. From the left-side navigation, select **Compute Engine** > **VM instances**.
  4. On the **VM instances** page, select your VM instance.
  5. On the **Details** tab, under **API and identity management**, verify that the correct **Service account** is displayed.
- Verify the service account permissions:
  1. Sign in to the [GCP console](https://console.cloud.google.com/).
  2. In the top-left corner of the console, select **Navigation menu (.)**.
  3. From the left-side navigation, select **IAM & Admin** > **Service Accounts**
  4. On the **Service accounts** page, select your service account.
  5. On the service account page, click the **Permissions** tab.
  6. On the **Permissions** tab, ensure that the **Service Account Token Creator** role is correctly assigned.
- Confirm the service account in the HashiCorp Vault's `bound_service_accounts` by contacting your Vault administrator to verify that the service account email is listed in the `bound_service_accounts` for the IAM authentication role.

To verify your VM configuration, check your VM metadata:

1. Sign in to the [GCP console](https://console.cloud.google.com/).
2. In the top-left corner of the console, select **Navigation menu (.)**.
3. From the left-side navigation, select **Compute Engine** > **VM instances**.
4. On the **VM instances** page, select your VM instance.
5. On the **Details** tab, locate the **Custom metadata** section.
6. Verify that the metadata keys for **Vault Address**, **Secret Path**, and **IAM Auth Role** are correctly set per your Vault configuration. `ZSCALER hcp_vault_addr: "https://vault-cluster-public-vault-example.z1.hashicorp.cloud:8200" hcp_vault_secret_path: "admin/secret/data/example-zscaler-secret" hcp_vault_role_name: "example-iam-auth-role"`

To verify your Vault configuration:

- Confirm your Vault address and accessibility:
  - Ensure that the Vault address, protocol, and port number (i.e., 8200) are correct.
  - Ensure that the Vault UI or API is reachable from your machine by testing the accessibility.
- Verify your GCP IAM authentication role in the Vault by confirming the following with your administrator:
  - The GCP IAM authentication role exists and is named correctly.
  - The type is set to `iam`.
  - The appropriate policies are attached.
  - The `max_jwt_exp` is set to `"60m`".
  - The `bound_service_accounts` include your VM service account.
- Verify your Vault GCP auth credentials:
  - Configure the GCP auth method to use the `VaultServiceAccountKey.json` credentials. Ensure that you successfully created a service account with the **Service Account Key Admin** permissions and that the service account credentials are exported and used for `auth/gcp/config` (i.e., `VaultServiceAccountKey.json`).
  - HashiCorp CLI: `vault write auth/gcp/config \` `credentials=@VaultServiceAccountKey.json`

To test your network connectivity:

1. Verify that your network tags and firewall rules are correctly set:
  1. Sign in to the [GCP console](https://console.cloud.google.com/).
  2. In the top-left corner of the console, select **Navigation menu (.)**.
  3. From the left-side navigation, select **Compute Engine** > **VM instances**.
  4. On the **VM instances** page, select your VM instance.
  5. On the **Details** tab, in the **Network tags** section, note the tags assigned to your VM.
  6. In the top-left corner of the console, select **Navigation menu (.)**.
  7. From the left-side navigation, select **VPC Network** > **Firewall**.
  8. On the **Firewall policies** page, ensure that your outbound traffic to the Vault address on port 8200 is permitted.
2. Secure Socket Shell (SSH) into your VM instance.
3. Replace `<vault-address>` with your Vault's address. Omit `https://` or `http://`. `sudo bash nc -zv vault-cluster-public-vault-abc.xyz.z1.hashicorp.cloud 8200 Connection to vault-cluster-public-vault-abc.xyz.z1.hashicorp.cloud 8200 port [tcp/*] succeeded!`
4. Test the connection using `curl`. `curl -v <vault-address>:8200/v1/sys/health A JSON response indicating Vault's health should be returned.`
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/troubleshooting-cloud-connector-microsoft-azure","lastmod":"2026-12-09T17:24Z","nid":"1420786"} -->
## Troubleshooting Cloud Connector with Microsoft Azure

- Source: https://help.zscaler.com/zero-trust-cloud/troubleshooting-cloud-connector-microsoft-azure
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Troubleshooting > Cloud Connector Troubleshooting > Troubleshooting Cloud Connector with Microsoft Azure
- Last modified: 2026-12-09T17:24Z
- Summary: Troubleshooting information and guidelines for deploying Cloud Connector with Microsoft Azure.

This article provides troubleshooting information and guidelines about Cloud Connector deployment in Microsoft Azure. You can learn about different issues, potential causes, and corresponding solutions for the deployed Cloud Connector.

- Deployed Cloud Connector is not displayed in the Zscaler Admin Console
- Unable to log in to the Zscaler Admin Console
- Workloads unable to access internet applications
- Workloads unable to access private applications
- Unable to monitor the traffic in the Zscaler Admin Console
- Unable to monitor the traffic in the Zscaler Admin Console
- Traffic not restored after Cloud Connector failure
- Cloud Connector experiencing connectivity disruptions
- Cloud Connector experiencing elevated CPU utilization

The following tables list provisioning and deployment issues and their corresponding troubleshooting actions.

## Provisioning Issues

| Potential Causes | Troubleshooting Actions |
| --- | --- |
| Deployed Cloud Connector is not displayed in the Zscaler Admin Console | Check whether user data is missing or is provided in an incorrect format. You can verify this by reviewing the Azure Key Vault entries, or by reviewing the User Data file located on the appliance here: /etc/cloud/cloud.cfg.d/userdata.cfgVerify the API Key (api-key).; Verify login credentials (username, password).; Verify that the provisioning URL is in the correct format and there are no spaces.; From the Zscaler Admin Console, verify that the Provisioning Template type is correct.; Check whether Cloud Connector has sufficient privileges to the Azure Key Vault. Ensure that the Get and List roles are assigned to that the User Managed Identity that the Cloud Connector is using.; Check whether Cloud Connector has sufficient privileges to enumerate network interfaces. Ensure that the Network Contributor role or Microsoft.Network/networkInterfaces/read permission is assigned to the User Managed Identity that the Cloud Connector is using. Also ensure that the Managed Identity has a sufficient scope that includes the Cloud Connector appliance.; Verify network security groups to ensure that Cloud Connectors can reach the Zscaler cloud.; Check whether the Cloud Connector could reach the package repository when using certificate authority. Verify that you can do a package update to confirm that the package repository is reachable and certificates are valid. Run the `sudo pkg update` command.; Verify DNS resolution. |
| Terraform script fails to create a VNet in a greenfield deployment. | Check whether the user has surpassed the VNet creation limit for that region. |

## Deployment Issues

| Potential Causes | Troubleshooting Actions |
| --- | --- |
| Cloud Connector is in the wrong geolocation in the Zscaler Admin Console. | Verify that the outbound NAT and routing take the appropriate egress path. In the Zscaler Admin Console, confirm the Public IP address.; If the Public IP address is correct, contact Zscaler Support. |
| Cloud Connector is in an inactive state. | Verify the following: The registration and policy fetch are correct. To check, contact Zscaler Support.; Cloud Connector instance is up and running within the Azure Management Console.; The Zscaler Admin Console can be reached from your VNet/subnet.; Azure Key Vault has the correct secret credentials in case of a secrets rotation.; The network is connected. Verify the route tables, NAT gateway, and DNS.; The network security group is not blocking the Cloud Connector TCP/UDP 443 traffic.You cannot validate these conditions from the Command Line Interface (CLI) because the CLI uses the management interface for the deployment operation. |
| In the Zscaler Admin Console, the Internet & SaaS (ZIA) gateway IP address is not populated. | From the Zscaler Admin Console, check the Internet & SaaS gateway configuration. If the gateway configuration is not set correctly, contact Zscaler Support. |

| Potential Causes | Troubleshooting Action |
| --- | --- |
| Account not created. | Contact Zscaler Support. |
| Cloud Connector SKUs not enabled. | Contact Zscaler Support. |
| Authentication failed. | Verify that the username and all credentials are valid. Confirm that the admin exists in the Zscaler Admin Console. |
| User could not access single sign-on (SSO) from the Zscaler Admin Console. | Contact Zscaler Support. |

The traffic from the deployed Cloud Connector might not be able to reach internet applications.

Check the following areas to isolate and identify what is preventing the traffic connection:

| **Potential Causes** | **Troubleshooting Action** |
| --- | --- |
| The firewall policy attached to the Cloud Connector. | Verify that the Internet & SaaS firewall policy is not blocking any outbound traffic. |
| The connectivity from the Cloud Connector to Internet & SaaS. | Verify the following: In the Zscaler Admin Console, the [Internet Access Gateway](https://help.zscaler.com/cloud-branch-connector/about-zia-gateways) is populated.; Session logs display the Cloud Connector self-traffic.; The Zscaler Admin Console displays your tunnel insights. |
| The ingress routing to the Cloud Connector. | Verify the following: The routing of the workload subnet.; The network security group on the workload subnet.; The security group for workloads. |
| The egress path from the Cloud Connector. | Verify the following: The gateway configuration.; The forwarding policy in the Zscaler Admin Console.; The network security group and other services on egress. |
| The status of the Cloud Connector. | Verify the following: The virtual machine (VM) status of the Cloud Connector.; The service status of the Cloud Connector. |
| Connectivity issues between Cloud Connectors within a group or cluster. | Verify the following: Within a given connector group or cluster, all Cloud Connectors communicate with each other via their service interface(s) to share information such as FQDN or wildcard FQDN synchronization.; No firewall or security groups are blocking network communications between Cloud Connectors within a given VPC/VNet and their availability zones. |

If your workloads are unable to access private applications, verify the following:

- The destination can be reached via Zscaler Client Connector.
- Cloud Connector can resolve Private Access (ZPA) destinations by sending a DNS request for a Private Access destination from a workload directly to the IP address of a Cloud Connector service interface. The response should be an IP address from the IP pool defined in the Cloud Connector DNS policy. If that fails, check Private Access access and forwarding policies.
- The workload can resolve Private Access destinations by sending a regular DNS request for a Private Access destination. If that fails, check the Azure or workload DNS settings.
- The IP addresses and ranges that Private Access uses are routed through the Cloud Connector service interfaces.
- The Cloud Connector DNS and forwarding logs are operational.
- The Private Access events are operational.
- If FQDN-based Private Access App Segments are in use, Cloud Connector is able to resolve Private Access destinations by sending a DNS request for a Private Access destination from a workload directly to the IP address of a Cloud Connector service interface.

If you are unable to monitor traffic in the Zscaler Admin Console, verify the following:

- The Cloud Connector location created in the Zscaler Admin Console is registered in the Zscaler Admin Console.
- In the Zscaler Admin Console, the tunnel logs are showing traffic to Internet & SaaS.
- When you filter traffic in the Zscaler Admin Console, you use the Internet & SaaS filter.
- On the Zscaler Admin Console's Traffic Forwarding Rules page, the [traffic forwarding method is Internet & SaaS](https://help.zscaler.com/cloud-branch-connector/configuring-traffic-forwarding-rule).

If you are unable to monitor traffic in the Zscaler Admin Console, verify the following:

- Cloud Connector is registered in the Zscaler Admin Console.
- In the Zscaler Admin Console, the forwarding filter is Private Access.
- In the Zscaler Admin Console, policy configuration is correct. Ensure that access policies and client forwarding policies are working.

If your traffic is not restored after Cloud Connector connection failure, verify the following:

- The Cloud Connector backup instance is in good health with the high-availability model.
- In the Azure Load Balancer, the Cloud Connector instance is healthy.

To avoid connectivity disruptions and/or unreachable destinations, IP forwarding must be enabled on the Cloud Connector service interface. This setting is enabled by default, but it could be inadvertently disabled manually or via automation.

To verify the IP forwarding setting:

1. Log in to the [Azure Portal](https://portal.azure.com).
2. Click **Network interfaces**.
3. Select the interface and then select **Settings** > **IP configurations**.
4. In the **IP Settings** section, select **Enable IP forwarding**. See image.

VM-level CPU metrics can appear artificially high due to hypervisor differences, CPU scheduling reporting, and guest/host metric calculations. Azure monitoring might show elevated CPU values even when the Cloud Connector is operating normally. Use the SMEDGE utilization metric as the authoritative indicator for health and capacity monitoring. Azure VM-level CPU metrics should only be used for supplementary infrastructure visibility, not as the definitive measure of CPU usage. Traffic throughput and latency are unaffected as long as the SMEDGE process is not spiking.

If Azure reports high CPU usage, check the SMEDGE utilization metric to assess the processing load:

- Normal SMEDGE utilization: Traffic is unaffected, and the VM is operating within expected limits. No action is required.
- Spiking SMEDGE utilization: Data-plane load and capacity limits are being reached.

Occasionally, you might need to access the Cloud Connector appliance's command line interface (CLI) for troubleshooting or monitoring purposes.

Network operations, such as ping, use the management interface. The CLI only provides limited insights to the service interface and no options to directly test its connectivity.

You can access the CLI via the following methods:

- Bastion Host
- Management Interface Public IP Address
- Bastion Subnet

A bastion host is a lightweight VM instance installed within the same subnet as the Cloud Connector service interface. This option leverages Secure Socket Shell (SSH) as the connection protocol. Hence, you must have access to the SSH key pair used when instantiating the appliances. Configure SSH keys exclusively using Terraform during deployment.

To access the appliance management interface remotely:

1. Log in to the Microsoft Azure portal.
2. On the Azure dashboard, navigate to the **Search resources, service, and docs (G+/)** field. See image.
3. In the **Search resources, service, and docs (G+/)**field, enter `Public IP addresses`. Then, under **Services**, select **Public IP addresses**. The **Public IP addresses** page appears. See image.
4. On the **Public IP addresses** page, click **Create**. The **Create public IP address** page appears. See image.
5. On the **Create public IP address** page, on the **Basics** tab, under **Project details**, configure the following settings:
  - **Subscription**: Select your desired subscription.
  - **Resource group**: Select your desired resource group to apply policies to the public IP address.
6. Under **Instance details**, select a region for the public IP address.
7. Under **Configuration details**, configure the following settings: See image.
  - **Name**: Enter a name for the public IP address.
  - **IP Version**: Select **IPv4**.
  - **SKU**: Select **Standard** or **Basic**.
  - **Availability zone**: Select your desired availability zone.
  - **Tier**: Select **Regional** or **Global**.
  - **IP address assignment**: Select **Static**.
  - **Routing preference**: Select **Microsoft network** or **Internet**, depending on your preference.
  - **Idle timeout (minutes)**: The default idle timeout is set to 4 minutes.
  - **DNS name label**: (Optional) Choose a DNS name label.
8. Click **Next : Tags >**.
9. On the **Tags** tab, assign your desired name/value pairs, and then click **Review + create**.
10. On the **Review + create** tab, click **Create**. See image.
11. On the **Public IP addresses** page, navigate to the public IP address you created, and then click the name.
12. On your public IP address's **Overview** page, click **Associate**. The **Associate public IP address** window appears. See image.
13. In the **Associate public IP address** window, configure the following settings:
  1. **Resource type**: Select **Network interface**.
  2. **Network interface**: Select the network interface of your bastion host.
14. Click **OK** to confirm the association. See image.
15. In the **Search resources, service, and docs (G+/)**field, enter `Route tables`. Then, under **Services**, select **Route tables**. The **Route tables** page appears. See image. Before creating or configuring your route table, identify your [public IP Address](https://ip.zscaler.com). This is the address that your SSH management traffic comes from.
16. On the **Route tables** page, select the name of the route table associated with your bastion host.
17. On your route table's **Overview** page, in the left-side navigation, under **Settings**, select **Routes**. See image.
18. On the **Routes** page, click **Add**.
19. In the **Add route** window, configure the following settings:
  - **Route name**: Enter a name for your route.
  - **Destination type**: Select **IP Addresses**.
  - **Destination IP addresses/CIDR ranges**: Enter your public IP address.
  - **Next hop type**: Select **Internet**.
  - **Next hop address**: Leave as default.
20. Click **Add** to confirm the route. See image.
21. In the **Search resources, service, and docs (G+/)**field, enter `Network security groups`. Then, under **Services**, select **Network security groups**. The **Network security groups** page appears. See image.
22. On the **Network security groups** page, select the name of the network security group associated with your bastion host.
23. On your network security group's **Overview** page, in the left-side navigation, under **Settings**, select **Inbound security rules**.
24. On the **Inbound security rules** page, click **Add**.
25. In the **Add inbound security rule** window, configure the following settings:
  - **Source**: Select **IP Addresses**.
  - **Source IP addresses/CIDR ranges**: Enter your source IP addresses/CIDR ranges.
  - **Source port ranges**: Enter your source port ranges.
  - **Destination**: Select **IP Addresses**.
  - **Service**: Select **SSH**.
  - **Destination port ranges**: This field is automatically set to **22**.
  - **Protocol**: This field is automatically set to **TCP**.
  - **Action**: Select **Allow**.
  - **Priority**: Enter a number to designate the priority of this rule.
  - **Name**: Enter a name for this rule.
  - **Description**: (Optional) Enter a description of the rule.
26. Click **Add** to confirm the inbound security rule configuration. See image.
27. Using your preferred SSH client, SSH from the management host to the Cloud Connector. The administrative login for the appliance is `zsroot`. The administrative login for the bastion host varies depending on the operating system (OS) selected. For Linux terminal SSH clients using a Linux (Ubuntu) bastion host, the command is `ssh -i mySshKey.pem zsroot@10.0.50.106 -o "proxycommand ssh -W %h:%p -i mySshKey.pem ubuntu@100.64.0.1`.

Cloud Connector appliances have a dedicated management interface installed, by default, in the same subnet as the Service Interface. This option leverages SSH as the connection protocol. Hence, you must have access to the SSH key pair used when instantiating the appliances.

To access the appliance management interface remotely:

1. Log in to the Microsoft Azure portal.
2. On the Azure dashboard, navigate to the **Search resources, service, and docs (G+/)** field. See image.
3. In the **Search resources, service, and docs (G+/)**field, enter `Public IP addresses`. Then, under **Services**, select **Public IP addresses**. The **Public IP addresses** page appears. See image.
4. On the **Public IP addresses** page, click **Create**. The **Create public IP address** page appears. See image.
5. On the **Create public IP address** page, on the **Basics** tab, under **Project details**, configure the following settings:
  - **Subscription**: Select your desired subscription.
  - **Resource group**: Select your desired resource group to apply policies to the public IP address.
6. Under **Instance details**, select a region for the public IP address.
7. Under **Configuration details**, configure the following settings: See image.
  - **Name**: Enter a name for the public IP address.
  - **IP Version**: Select **IPv4**.
  - **SKU**: Select **Standard** or **Basic**.
  - **Availability zone**: Select your desired availability zone.
  - **Tier**: Select **Regional** or **Global**.
  - **IP address assignment**: Select **Static**.
  - **Routing preference**: Select **Microsoft network** or **Internet**, depending on your preference.
  - **Idle timeout (minutes)**: The default idle timeout is set to 4 minutes.
  - **DNS name label**: Choose a DNS name label.
8. Click **Next : Tags >**.
9. On the **Tags** tab, assign your desired name/value pairs, and then click **Review + create**.
10. On the **Review + create** tab, click **Create**. See image.
11. On the **Public IP addresses** page, navigate to the public IP address you created, and then click the name.
12. On your public IP address's **Overview** page, click **Associate**. The **Associate public IP address** window appears. See image.
13. In the **Associate public IP address** window, configure the following settings:
  - **Resource type**: Select **Network interface**.
  - **Network interface**: Select the network interface of your management interface.
14. Click **OK** to confirm the association. See image.
15. In the **Search resources, service, and docs (G+/)**field, enter `Route tables`. Then, under **Services**, select **Route tables**. The **Route tables** page appears. See image. Before creating or configuring your route table, identify your [public IP address](https://ip.zscaler.com). This is the address that your SSH management traffic comes from.
16. On the **Route tables** page, select the name of the route table associated with your management interface.
17. On your route table's **Overview** page, in the left-side navigation, under **Settings**, select **Routes**. See image.
18. On the **Routes** page, click **Add**.
19. In the **Add route** window, configure the following settings:
  - **Route name**: Enter a name for your route.
  - **Destination type**: Select **IP Addresses**.
  - **Destination IP addresses/CIDR ranges**: Enter your public IP address.
  - **Next hop type**: Select **Internet**.
  - **Next hop address**: Leave as default.
20. Click **Add** to confirm the route. See image.
21. In the **Search resources, service, and docs (G+/)**field, enter `Network security groups`. Then, under **Services**, select **Network security groups (classic)**. The **Network security groups** page appears. See image.
22. On the **Network security groups** page, select the name of the network security group associated with your management interface.
23. On your network security group's **Overview** page, in the left-side navigation, under **Settings**, select **Inbound security rules**.
24. On the **Inbound security rules** page, click **Add**.
25. In the **Add inbound security rule** window, configure the following settings:
  - **Source**: Select **IP Addresses**.
  - **Source IP addresses/CIDR ranges**: Enter your source IP addresses/CIDR ranges.
  - **Source port ranges**: Enter your source port ranges.
  - **Destination**: Select **IP Addresses**.
  - **Service**: Select **SSH**.
  - **Destination port ranges**: This field is automatically set to **22**.
  - **Protocol**: This field is automatically set to **TCP**.
  - **Action**: Select **Allow**.
  - **Priority**: Enter a number to designate the priority of this rule.
  - **Name**: Enter a name for this rule.
  - **Description**: (Optional) Enter a description of the rule.
26. Click **Add** to confirm the inbound security rule configuration. See image.
27. Using your preferred SSH client, SSH from the management host to the Cloud Connector. The administrative login for the appliance is `zsroot`. For Linux terminal SSH clients, the command is `ssh -i mySshKey.pem zsroot@100.64.0.1`.

Microsoft Azure offers a feature known as a bastion subnet. This feature allocates a small percentage of available IP addresses in a subnet to the bastion service and provides an entry point into your cloud network for management purposes.

To access the CLI via the bastion subnet:

1. Log in to the Microsoft Azure Portal.
2. On the Azure dashboard, navigate to the **Search resources, service, and docs (G+/)** field. See image.
3. In the **Search resources, service, and docs (G+/)**field, enter `Virtual machines`. Then, under **Services**, select **Virtual machines**. The **Virtual machines** page appears. See image.
4. On the **Virtual machines** page, select your desired Cloud Connector appliance.
5. On the Cloud Connector appliance **Overview** page, click **Connect**. See image.
6. Select **Bastion**, then click **Use Bastion**. See image. Ensure that the service is created within the VNet and Management subnet of your appliance so the appropriate connectivity exists.
7. Under **Create Bastion**, click **Deploy Bastion**. See image.
8. After your bastion has deployed, return to your Cloud Connector appliance **Overview** page.
9. On the **Overview** page, under **Operations**, select **Bastion**. See image.
10. In the bastion window, configure the following settings:
  - **Username**: Enter `zsroot`.
  - **Authentication Type**: Select **SSH Private Key from Local File**.
  - **Local File**: Navigate to and select your SSH Key.
11. Click **Connect**. See image.

[Image: Navigating to the Search field in the Microsoft Azure Portal]

[Image: Navigating to the Public IP addresses page in the Microsoft Azure Portal]

[Image: Creating a public IP address in the Microsoft Azure Portal]

[Image: Adding the public IP address details in Microsoft Azure]

[Image: Reviewing and creating a public IP address in Microsoft Azure]

[Image: Clicking the Associate button for your public IP address in Microsoft Azure]

[Image: Associating the public IP address in Microsoft Azure]

[Image: Navigating to the Route tables page in the Microsoft Azure Portal]

[Image: Selecting Routes on the Overview page of your route table in Microsoft Azure]

[Image: Confirming changes in the Add route window of Microsoft Azure]

[Image: Navigating to the Network security groups page in Microsoft Azure]

[Image: Adding and confirming changes in the Add inbound security rule window of Microsoft Azure]

[Image: Navigating to the Search field in Microsoft Azure]

[Image: Navigating to the Public IP addresses page in Microsoft Azure.]

[Image: Clicking the Create button on the Public IP addresses page in Microsoft Azure.]

[Image: The Create public IP address page in Microsoft Azure.]

[Image: Reviewing and creating a public IP address in Microsoft Azure.]

[Image: Clicking the Associate button for your public IP address in Microsoft Azure.]

[Image: Associating the public IP address in Microsoft Azure.]

[Image: Navigating to the Route tables page in Microsoft Azure.]

[Image: Selecting Routes on the Overview page of your route table in Microsoft Azure.]

[Image: Confirming changes and adding a route in the Route window of Microsoft Azure.]

[Image: Navigating to the Network security groups page in Microsoft Azure.]

[Image: Configuring settings to add an inbound security rule in Microsoft Azure.]

[Image: Navigating to the Search field in Microsoft Azure.]

[Image: Navigating to the Virtual machines page in Microsoft Azure.]

[Image: Clicking Connect on the Overview page of the Cloud Connector appliance in Microsoft Azure.]

[Image: Clicking Use Bastion under Bastion in Microsoft Azure.]

[Image: Clicking Deploy Bastion under Create Bastion in Microsoft Azure.]

[Image: Selecting Bastion under Operations in Microsoft Azure.]

[Image: Configuring your Bastion settings and clicking Connect in Microsoft Azure.]

[Image: Selecting the Enable IP forwarding checkbox in the IP Settings section of the Azure Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/troubleshooting-zscaler-client-connector-vdi","lastmod":"2026-12-16T08:57Z","nid":"1494866"} -->
## Troubleshooting Zscaler Client Connector for VDI

- Source: https://help.zscaler.com/zero-trust-cloud/troubleshooting-zscaler-client-connector-vdi
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Client Connector for VDI Management > Troubleshooting Zscaler Client Connector for VDI
- Last modified: 2026-12-16T08:57Z
- Summary: Information on various issue that may occur in Zscaler Client Connector for VDI and their solutions.

This article provides troubleshooting information and guidelines for Zscaler Client Connector for Virtual Desktop Infrastructure (VDI) deployment. You can review issues and corresponding solutions for Zscaler Client Connector for VDI. You can export logs by launching Zscaler Client Connector for VDI in Admin mode by clicking on the system tray icon in the bottom right of the screen. The logs are exported and stored in the ZCCVDI logs directory (`%ProgramData%/ZCCVDI`). If you cannot reach a solution, contact Zscaler Support. Additionally, ensure that you bypass services you want to keep local to Microsoft Azure or Citrix. To learn more about bypasses, see [Configuring VDI Forwarding Profiles](https://help.zscaler.com/cloud-branch-connector/configuring-vdi-forwarding-profiles).

- Registration
- Authentication
- Data Path

## Collecting Data for Troubleshooting

The following table shows the data required for troubleshooting Zscaler Client Connector VDI issues:

| Issue | ZCCVDI Logs | Server Side Logs | Client Side Pcaps | Server Side Pcaps | Client-Side Process Monitor Logs |
| --- | --- | --- | --- | --- | --- |
| Zscaler Client Connector for VDI Connection Error | Required | Not Required | Required | Good to Collect | Good to Collect |
| Zscaler Client Connector for VDI Authentication issues | Required | Not Required | Required | Not Required | Good to Collect |
| Zscaler Client Connector for VDI traffic-related issues | Required | Required | Required | Required | Good to Collect |
| Private Access related issues | Required | Required | Required | Required | Not Required |
| Azure Virtual Desktop related issues | Required | Good to Collect | Required | Required | Not Required |
| Zscaler Client Connector for VDI Browser Pop-up issue | Required | Not Required | Required | Not Required | Required |
| Zscaler Client Connector for VDI driver issues | Required | Not Required | Good to Collect | Not Required | Required |

The following registration troubleshooting flow chart leads you through various Zscaler Client Connector for VDI situations and potential solutions.

See image.

The following table lists Zscaler Client Connector for VDI registration issues and their corresponding troubleshooting actions:

| Potential Causes | Troubleshooting Action |
| --- | --- |
| Zscaler Client Connector for VDI is experiencing location fetch errors | Location fetch errors can occur for multiple reasons, including location API failing, invalid certificate, etc. Collect Zscaler Client Connector for VDI's logs and contact Zscaler Support. |
| Timeout exception | Check the connectivity to any Zscaler API endpoint URL or the Cloud Connector IP connectivity from the client machine. |
| The Zscaler Cloud & Branch Connector service interface is unreachable or Cloud & Branch Connector is displayed inactive | Test whether the Cloud & Branch Connector service interface is reachable with and without Zscaler Client Connector for VDI. To learn more, see the [Cloud Connector troubleshooting documentation](https://help.zscaler.com/cloud-branch-connector/troubleshooting). |
| The Zscaler Client Connector for VDI onboard parameter is not set | Ensure that the onboarding behavior is set to either `1` or `0`. The default is `1`, which allows Zscaler Client Connector for VDI to onboard itself to the Workload Communications (WLC) tenant. Setting the behavior to `0` disables this automatic behavior. To learn more, see [Customizing Zscaler Client Connector for VDI with Install Options for MSI](https://help.zscaler.com/cloud-branch-connector/customizing-zscaler-client-connector-vdi-install-options-msi). |
| Routing is not configured for `185.46.212.80` | By default, Zscaler Client Connector for VDI connects to `185.46.212.80`. Ensure that a route is configured for this destination pointing toward the Cloud Connector, Branch Connector, or a load balancer. |
| Invalid token or provisioning URL issue or 401 API response | Ensure that you use the correct and valid token from the Zscaler Admin Console. |
| Zscaler Client Connector for VDI Agent goes to connection error after authentication | Ensure that the driver is running properly by running the following command: `sc query zsawdrv` |

The following authentication troubleshooting flow chart guides you through various Zscaler Client Connector for VDI situations and potential solutions.

See image.

The following table lists Zscaler Client Connector for VDI authentication issues and their corresponding troubleshooting actions.

| Potential Causes | Troubleshooting Action |
| --- | --- |
| User authentication is failing. | User authentication can fail for multiple reasons: When the VDI environment completes a backup and restoration of the roaming profile, Zscaler Client Connector for VDI stores and reads the user configuraton file in the roaming profile. This restoration process can take time. Configure the `CONFIGREADTIMEOUT` parameter so that Zscaler Client Connector for VDI waits a minimum of 0 and a maximum of 300 seconds for profiles to restore.; If the virtual machine (VM) loads more slowly than Zscaler Client Connector for VDI, a timeout issue might occur. Configure the timeout parameter to wait for the window to load completely before showing the authentication page. To learn more, see [Customizing Zscaler Client Connector for VDI with Install Options for MSI](https://help.zscaler.com/cloud-branch-connector/customizing-zscaler-client-connector-vdi-install-options-msi). |
| Integrated Windows Authentication (IWA) is failing. | IWA relies on browser and/or Internet settings, so review your configured settings and refer to the [Microsoft documentation](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sso-quick-start). |
| Okta ADSSO authentication is failing. | Refer to the [Okta documentation](https://help.okta.com/en-us/content/topics/directory/configuring_agentless_sso.htm). |
| Profile backup and restore is not working. | Ensure that the backup and restore IP addresses are bypassed. |
| FSLogix is not able to restore the user profile. | Ensure that all FSLogix IP addresses are bypassed. |
| Zscaler Client Connector for VDI is not able to reach the identity provider (IdP). | Ensure that there is a bypass from the Zscaler Admin Console and FQDN bypasses from the Cloud Connector. |
| Zscaler Client Connector for VDI is not able to reach Zscaler authentication domains. | Ensure that all Zscaler authentication domains are bypassed. |
| You do not see the correct user when navigating to `ip.zscaler.com`. | Ensure that all bypasses and authentications are functioning. Collect the packet captures and ensure that traffic is tunneled properly. |

- Internet & SaaS
- Private Access

The following Internet & SaaS data path troubleshooting flow chart guides you through various Zscaler Client Connector for VDI situations and potential solutions.

See image.

To learn more about routing traffic through `185.46.212.80`, see [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-client-connector-vdi)

The following table lists Zscaler Client Connector for VDI Internet & SaaS data path issues and their corresponding troubleshooting actions.

| Potential Causes | Troubleshooting Action |
| --- | --- |
| The incorrect tunnel mode is configured for Zscaler Client Connector for VDI. | You can configure Point-to-Point (P2P) or Any-to-Any (A2A) tunneling mode for Zscaler Client Connector for VDI. To determine which tunneling mode is appropriate, see [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-client-connector-vdi) A2A tunneling mode is not recommended and is being deprecated. |
| Traffic is not reaching Internet & SaaS. | Review the Cloud Connector session insights to verify whether the traffic is forwarded to Internet & SaaS. To learn more, see the [Cloud Connector troubleshooting documentation](https://help.zscaler.com/cloud-branch-connector/troubleshooting). |
| Traffic is not reaching Cloud Connector or Branch Connector. | Ensure that workload routes are properly configured to send the traffic to Cloud Connector and the traffic forwarding rule is configured to send traffic to Internet & SaaS. |
| The incorrect policy is applied in Internet & SaaS. | In the Zscaler Admin Console, check the Internet & SaaS insights logs and match them with the rule preceding the correct rule. |

The following Private Access data path troubleshooting flow chart guides you through various Zscaler Client Connector for VDI situations and potential solutions.

See image.

To learn more about P2P and A2A tunneling modes, see [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-client-connector-vdi)

The following table lists Zscaler Client Connector for VDI Private Access data path issues and their corresponding troubleshooting actions.

| Potential Causes | Troubleshooting Action |
| --- | --- |
| Server Message Block (SMB), Kerberos, Windows network, DNS, ICMP, or network file system (NFS) traffic are not able to reach the destination application. | SMB, Kerberos, Windows network, DNS, ICMP, and NFS traffic are treated as system user traffic by Zscaler Client Connector for VDI. Ensure that Private Access has a correct access policy configured for the system user. This is a Windows limitation, not a Zscaler limitation. |
| Traffic is not reaching Cloud Connector or Branch Connector. | Ensure that workload routes are properly configured to send the traffic to Cloud Connector and the traffic forwarding rule is configured to send traffic to Private Access. |
| The incorrect access policy is applied in Private Access. | Ensure that the access policy is configured with the client type as Zscaler Client Connector for VDI. If the access policy contains user attributes, enable System for Cross-domain Identity Management (SCIM). SAML is not supported. |
| The incorrect application segment is selected in Private Access. | Check the application segment configuration in Private Access to verify that it is correct. |
| Synthetic IP pool is not included in the VDI forwarding profile. | Ensure that the VDI forwarding policy includes synthetic IP pools in the Include list. |
| DNS requests are not being received. | Ensure that Cloud Connector is seeing DNS requests and able to match them to the Private Access application or FQDN. To learn more, see [Step-by-Step Configuration Guide for Zscaler Client Connector for VDI](https://help.zscaler.com/cloud-branch-connector/step-step-configuration-guide-zscaler-client-connector-vdi). |

[Image: Registration troubleshooting for Zscaler Client Connector for VDI]

[Image: Authentication troubleshooting for Zscaler Client Connector for VDI]

[Image: ZIA data path troubleshooting for Zscaler Client Connector for VDI]

[Image: ZPA data path for Zscaler Client Connector for VDI]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/tunnel-data-types-filters","lastmod":"2026-12-24T20:06Z","nid":"1420661"} -->
## Tunnel Data Types and Filters

- Source: https://help.zscaler.com/zero-trust-cloud/tunnel-data-types-filters
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Tunnel Data Types and Filters
- Last modified: 2026-12-24T20:06Z
- Summary: Information on tunnel, location, and VPN credential data types to define traffic information in a dashboard or when analyzing charts in Tunnel Insights.

You can use tunnel data types and filters to define the tunnel traffic information that you want to view when analyzing charts on an Insights page. To learn more about how to analyze your traffic insights, see [Analyzing Traffic Using Insights](https://help.zscaler.com/cloud-branch-connector/analyzing-traffic-using-insights).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud**> **Tunnel Insights** and select a data type to view from the menu above the chart and apply filters that you choose from the **Add Filter** menu in the left-side navigation.
See image.

[Image: Tunnel Insights filters page in the Zscaler Admin Console]

The **Location** filter lists 200 results at a time. It provides search fields where you can enter characters and narrow the results to match your input.

## Data Types and Filters

The following are the tunnel data types and their filters:

- **Location**: Use this filter to view metrics associated with a specific location. The default option for this filter is **All Zscaler Locations**. You can search for specific locations.
- **Tunnel Destination IP**: Use this filter to view metrics associated with a destination IP address. If you want to filter by multiple IP addresses, you can enter them individually, separated by commas (e.g., 192.0.2.0, 192.0.2.1).
- **Tunnel Source IP**: Use this filter to view metrics associated with a source IP address. If you want to filter by multiple IP addresses, you can enter them individually, separated by commas (e.g., 192.0.2.0, 192.0.2.1).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/tunnel-insights-logs-columns","lastmod":"2026-12-20T21:11Z","nid":"1420681"} -->
## Tunnel Insights Logs: Columns

- Source: https://help.zscaler.com/zero-trust-cloud/tunnel-insights-logs-columns
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > Tunnel Insights Logs: Columns
- Last modified: 2026-12-20T21:11Z
- Summary: Information on the different columns in the Tunnel Insights Logs page in the Zscaler Admin Console.

You can customize your tunnel logs using the columns. To learn more about logs, see [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **Tunnel Insights**. Click the **Logs**tab, located in the top-left corner of the page. You can view the following Tunnel Logs columns:

- **Authentication Algorithm**: The authentication algorithm used for IPSec Phase 1 and Phase 2.
- **Authentication Type**: The method IPSec peers used to authenticate each other.
- **Bytes Received**: The total bytes of data that the Zscaler service received through the tunnel from the organization in the one-minute sample interval.
- **Bytes Sent**: The total bytes of data that the Zscaler service sent through the tunnel to the organization in the one-minute sample interval.
- **Cipher**: The ciphers used for the control and data channel of the tunnel.
- **Cipher Protocol**: The protocol that the tunnel uses (i.e., TLS or DTLS).
- **Cloud Connector Name**: The Cloud Connector name.
- **Encryption Algorithm**: The encryption algorithm used to encrypt handshakes (IPSec Phase 1) and data (IPSec Phase 2).
- **Event Reason**: The reason that the status change occurred for a tunnel.
- **Event Time**: The date and time the event occurred.
- **IKE Phase 2 SPI**: The Security Parameter Index (SPI) for the IKE SA established in Phase 2.
- **Initiator Cookie**: The initiator's cookie value used during the IPSec IKE Phase 1 message exchange.
- **IPSec Protocol**: Protocols used in establishing the IPSec VPN tunnel.
- **Keep Alive Packets**: The Keep-Alive packet ensures that the SSL VPN connection remains open even when the device is inactive.
- **Life Bytes**: The total number of life bytes that is transmitted over an IPSec SA before it expires.
- **Location**: The location associated with the tunnel.
- **Log Time**: The date and time the event was logged.
- **Log Type**: The type of tunnel logs.
- **No.**: The item number.
- **P2 Policy Dest IP - End**: The end destination IP address specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Dest IP - Start**: The start destination IP address specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Dest Port - End**: The end destination port number specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Protocol**: The protocol specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Src IP - End**: The end source IP address specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Src IP - Start**: The start source IP address specified in the IPSec Phase 2 policy proposal.
- **P2 Policy Src Port - Star**t: The start source port number specified in the IPSec Phase 2 policy proposal.
- **Packets Received**: The total number of packets that the Zscaler service received through the tunnel from the organization in the one-minute sample interval.
- **Packets Sent**: The total number of packets that the Zscaler service sent through the tunnel to the organization in the one-minute sample interval.
- **Policy Direction**: The direction in which the IPSec Phase 2 policies (allowed subnets/ports/protocols) are proposed. The following directions appear under this column:
  - Inbound: From the organization's IPSec gateway to the Zscaler service.
  - Outbound: From the Zscaler service to the organization's IPSec gateway.
- **Responder Cookie**: The responder's cookie value used during the IPSec IKE Phase 1 message exchange.
- **Session ID**: A cryptographically generated random number that is unique per tunnel.
- **Source Port**: The port number of the tunnel from which the tunnel is initiated.
- **Tunnel Destination IP**: The destination IP address that the tunnel is destined to.
- **Tunnel Lifetime**: The time after an IKE expires for the IPSec VPN tunnel.
- **Tunnel Source IP**: The source IP address from which the tunnel is initiated.
- **Tunnel Status**: The status of the tunnel.
- **Tunnel Type**: The type of networking tunnel.
- **Vendor ID**: The vendor associated with the tunnel.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/tunnel-insights-logs-filters","lastmod":"2026-12-23T03:17Z","nid":"1420686"} -->
## Tunnel Insights Logs: Filters

- Source: https://help.zscaler.com/zero-trust-cloud/tunnel-insights-logs-filters
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Analytics & Monitoring > Insights > Logs > Tunnel Insights Logs: Filters
- Last modified: 2026-12-23T03:17Z
- Summary: Information on the different filters in the Tunnel Insights logs page in the Zscaler Cloud & Branch Connector Admin Portal.

Filters define the traffic information that you view in your Tunnel Insights logs. To learn more about logs, see [About Insights Logs](https://help.zscaler.com/cloud-branch-connector/about-insights-logs).

From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer** > **Zero Trust Cloud** > **Tunnel Insights**. Choose the **Logs**tab, located in the top left corner of the page. You can select the following Tunnel Insights Logs filters:

- **Service Location**: Use this filter to view metrics associated with a specific service location.
- **Location**: Use this filter to view metrics associated with a specific location. The default option for this filter is All. You can search for specific locations.
- **Tunnel Destination IP**: Use this filter to view metrics associated with a destination IP address. If you want to filter by multiple IP addresses, you can enter:
  - An individual IP addresses separated by commas (e.g., `192.0.2.0, 192.0.2.1`).
  - A range of IP addresses (e.g., `192.0.2.0-192.0.2.100`).
  - A subnet mask (e.g., `192.0.2.0/24`).
- **Tunnel Source IP**: Use this filter to view metrics associated with a source IP address. If you want to filter by multiple IP addresses, you can enter:
  - An individual IP addresses separated by commas (e.g., `192.0.2.0, 192.0.2.1`).
  - A range of IP addresses (e.g., `192.0.2.0-192.0.2.100`).
  - A subnet mask (e.g., `192.0.2.0/24`).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-cloud-branch-connector-software-updates","lastmod":"2026-11-25T00:58Z","nid":"1547178"} -->
## Understanding Cloud & Branch Connector Software Updates

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-cloud-branch-connector-software-updates
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Understanding Cloud & Branch Connector Software Updates
- Last modified: 2026-11-25T00:58Z
- Summary: Information on Cloud & Branch Connector software updates within the Zscaler Admin Console.

When you deploy Cloud & Branch Connectors, they automatically update to the [latest software versions](https://help.zscaler.com/zero-trust-cloud/about-cloud-connector-groups) based on the schedule. Cloud & Branch Connectors check for new software versions every week, and if one is available, they upgrade automatically. By default, the upgrade window starts every Sunday at midnight (local time of the deployed Cloud or Branch Connector). When a new version is available, connectors in a Cloud Connector group or Branch Connector group are updated in a sequence, one at a time, so the group keeps forwarding traffic. While updating, the connector restarts and becomes temporarily unavailable, and the traffic is handled by other connectors in the group.

After deployment, you can view the release channel and upgrade status of virtual machines (VMs) on the [Upgrade Manager page](https://help.zscaler.com/zero-trust-cloud/about-upgrade-manager).

## Package Updates vs. Full Image Refresh or Redeployment

The weekly upgrade delivers most new software as package or repo updates. However, kernel, OS-level, or platform changes are not a part of the package repo and require a full image refresh by redeploying the connector from the latest image. The method of the image refresh depends on how the connector is deployed:

- Autoscaling group (AWS) / Scale sets (Azure) / Managed Instance Group (MIG) autoscaling (GCP)
- Individually deployed connectors (single virtual machine)

This is an easy and effectively automatic method. Instances are launched from a template or image, and you can choose the latest image by recycling instances. For example, an instance refresh in AWS or rolling the scale set includes the latest image with no manual rebuild. By default, the deployment templates pull the latest Cloud Connector image from the marketplace.

Images are refreshed only when deployed, and there is no automatic recycling. Zscaler recommends that you redeploy individually deployed Cloud Connectors at least once a year with the latest image to align with operating system (OS) or platform changes.

## About Cloud & Branch Connector OS Management

Zscaler delivers the Cloud & Branch Connector as a managed appliance image and is responsible for maintaining and upgrading both the connector software and the underlying OS. You are not responsible for patching the connector OS. However, deployments on your own cloud or hypervisor infrastructure for the host (e.g., networking and access to upgrade endpoints) is your organization's responsibility.

Service level agreement commitments for critical OS security patches are governed by Zscaler's agreement. To learn more, see [Zscaler SLA & Support](https://www.zscaler.com/legal/sla-support).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-cloud-connector-deployments-amazon-web-services-auto-scaling-groups","lastmod":"2026-12-08T20:06Z","nid":"1529197"} -->
## Understanding Cloud Connector Deployments with Amazon Web Services Autoscaling Groups

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-cloud-connector-deployments-amazon-web-services-auto-scaling-groups
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Cloud Connector Deployment Management > Cloud Connector Deployment Management for AWS > Understanding Cloud Connector Deployments with Amazon Web Services Autoscaling Groups
- Last modified: 2026-12-08T20:06Z
- Summary: Information about Autoscaling Groups with Zscaler Cloud Connector.

An AWS Elastic Compute Cloud (EC2) Autoscaling deployment dynamically adds Cloud Connector virtual machines (VMs), which are EC2 instances, to an Autoscaling group to meet the current load, and removes Cloud Connector VMs from the group when the load decreases. You define the desired capacity and the minimum and maximum number of VMs in the group.

Autoscaling also constantly monitors the health of each VM in the group. It removes unhealthy VMs from the group and replaces them with healthy ones. If someone manually terminates a VM that is part of an autoscaling group from the Amazon EC2 Console, the VM is likewise replaced.

When deploying and using autoscaling groups (ASGs), take note of the following:

- Only deploy an ASG with an ASG template or a non-ASG with a non-ASG template.
- Stopping or rebooting a VM that is part of an ASG from the Amazon E2 Console could cause the VM to be terminated.
- If you provision a non-ASG URL for a Cloud Connector and try to configure a Cloud Connector in ASG mode, Cloud Connector rejects the deployment.

AWS autoscaling provides the following benefits:

- Dynamically scales the number of VMs in the autoscaling group to match demand.
- Automatically removes unhealthy VMs and replaces them with healthy ones.
- Deploys VMs across availability zones for high availability. A Gateway Load Balancer (GWLB) distributes traffic among the VMs.

This article describes AWS autoscaling and how it works in a Cloud Connector deployment. The deployment template prompts you to configure certain autoscaling settings mentioned in this article. After deployment, you can modify the settings in the [Amazon EC2 Console](https://console.aws.amazon.com/ec2/). For information about the deployment template and the deployment steps, see [Deployment Templates for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector) and [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services). For comprehensive autoscaling information, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

## Topology

The following sections provide a diagram depicting the topology of an autoscale deployment and a description of its components and flow.

- Topology diagram
- Topology details

[Image: Diagram showing a Cloud Connector Auto Scaling deployment in AWS]

- The workload servers and the autoscaling group are deployed in separate subnets in the VPC. They are deployed into a single regional availability zone to simplify the management of resources. Alternatively, you can deploy multiple autoscaling groups in multiple availability zones to provide additional reliability and redundancy.
- A GWLB is deployed in front of the Cloud Connectors. It is the entry point for traffic from the endpoints to the security stack. After the security stack is deployed, in the route tables in the workload subnets, you define a route that steers traffic to the GWLB. To learn more, see [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services).
- A NAT gateway used for outbound traffic from the Cloud Connectors is deployed in a public subnet in the availability zone. The NAT gateway has a dedicated IP address associated with it.
- The following services run in the AWS namespace associated with your account. Zscaler Lambda; CloudWatch; EventBridge
- After a termination event, Lambda initiates a REST API call to the Zscaler Admin Console so the terminated VM can be removed from the Cloud Connector group.

The Zscaler Lambda function:

- Evaluates custom health metrics published by each VM. If the VM does not publish health metrics, Lambda treats missing data points as unhealthy by default. If you want Lambda to ignore missing data points, change the value of the `MISSING_DATAPOINTS_UNHEALTHY` environment variable in the Lambda console (Functions > <Auto Scaling group function> > Configuration > Environment variables).
- Cleans up the Zscaler cloud resources associated with the VM when the VM is terminated. This includes resources allocated to Internet & SaaS (ZIA) and Private Access (ZPA).
- Ensures smooth termination of autoscaling lifecycle events after cleaning up the cloud resources.
- Manages the termination of VMs in a warm pool.

The following conditions trigger Lambda via AWS EventBridge:

- **Periodic execution**: Triggered every minute to check VM health.
- **EC2 instance termination events**: Triggered asynchronously after a VM termination event completes.
- **EC2 lifecycle termination events**: Triggered asynchronously after a lifecycle termination event completes.

After any of these events triggers the Zscaler Lamba function, it runs for a maximum of three minutes and then terminates automatically.

Amazon CloudWatch monitors your AWS resources and security stack in real time. CloudWatch collects and stores logs, displays data on the CloudWatch dashboard, and triggers alarms based on specific metrics identified in the logs.

For additional information about CloudWatch, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

- Metrics
- Alarms
- Logs

A metric is a time-ordered set of data points that is published to CloudWatch. The metric is the entity being monitored, and the data points are evaluation periods during which metric values change over time. Amazon EC2 autoscaling metrics that collect information about autoscaling groups are in the `AWS/AutoScaling` namespace. Amazon EC2 instance metrics that collect CPU and other usage data from VMs in autoscaling groups are in the `Zscaler/Cloud Connectors` namespace.

CloudWatch enables you to create the following types of alarms:

- **Metric Alarm**: Monitors a single CloudWatch metric or the result of a math expression based on CloudWatch metrics. The alarm performs one or more actions based on a metric and target value during a number of data points. By default, the number of data points is 10, so if the metric value reaches the threshold for 10 consecutive minutes, the alarm is triggered. An alarm's possible actions include performing an Amazon EC2 autoscaling action, performing an Amazon EC2 action, and sending a notification to EventBridge. The Target Tracking Policy automatically configures the CloudWatch alarms for scale-out and scale-in events. A high alarm triggers a scale-out event, and a low alarm triggers a scale-in event.
- **Composite Alarm**: Includes a rule expression that considers the status of other alarms you created. The composite alarm goes into an Alarm state if all the rule conditions are met. The rule expression can include metric alarms or other composite alarms.

The AWS CloudWatch Logs service allows you to monitor, store, and access logs from Amazon EC2 instances and other systems, applications, and AWS services in a centralized way. The CloudWatch Logs service presents all your logs from any source as a single and consistent flow of events sorted by date and time. This makes it easy to view logs, search logs for specific error codes or patterns, filter logs based on specific fields, and archive logs securely for future analysis.

You can also query your logs with a powerful query language, audit and mask sensitive information in logs, and use filters or an embedded log format to generate metrics from logs. For more information, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

This EC2 service generates events based on state changes, such as the termination of a VM. Amazon EventBridge listens for the events and routes them from sources to targets based on predefined rules. For example, the EC2 Lifecycle Termination rule sends a termination event to the Lambda function that handles lifecycle termination.

## Scale-Out and Scale-In

Each Cloud Connector independently reports custom CPU utilization metrics to Amazon CloudWatch at one-minute intervals to advertise the load it is handling. AWS autoscaling uses the aggregate CPU utilization of all VMs in the autoscaling group to determine when to trigger scale-out and scale-in events and how aggressively to do so.

Autoscaling uses custom CPU metrics instead of VM-level metrics because custom metrics provide more detailed and precise information about CPU usage.

- Scaling Policy
- Cooldown Period and Tolerance
- Capacity and Sizing
- Examples

A Target Tracking Scaling Policy, which is a type of Dynamic Scaling Policy, manages scale-out and scale-in events. The policy defines when to increase or decrease the *desired capacity* of the group based on the aggregate custom CPU utilization metric for all VMs in the group and a target value defined in the policy. The policy defines what action to take when an Alarm-level CloudWatch alarm is triggered. You can view the policy on the details page for the autoscaling group in the EC2 Portal.

The Target Tracking Policy has a default target value of 80%. The policy automatically configures the CloudWatch alarms for scale-out and scale-in events:

- **Scale-Out**: A scale-out event is triggered automatically if the aggregate CPU utilization is more than 80% for 180 seconds (three minutes).
- **Scale-In**: A scale-in event is triggered automatically if the aggregate CPU utilization is less than 80% for 900 seconds (15 minutes).

In logs and reports, the CPU utilization metric is displayed as `smedge_cpu_utilization`.

Target Tracking provides the following safeguards:

- **Cooldown Period:** When a scale-out or scale-in event occurs, autoscaling automatically applies a cooldown period, during which it ignores new metric changes to give the system time to stabilize. By default, the cooldown period is 300 seconds (5 minutes).
- **Tolerance Level**: Autoscaling adds *error bands* around the target level. This margin prevents small fluctuations from triggering scale-out or scale-in actions. For example, with the 80% target level, autoscaling does not act immediately when the metric reaches 80.1% or 79.9%.

During deployment, you configure the maximum size, minimum size, and desired capacity for an autoscaling group. When a scaling event happens, autoscaling automatically determines the number of VMs to add or remove to bring the metric closer to the target value. The autoscaling group adjusts the desired capacity based on that target level.

The desired capacity cannot exceed the maximum size or fall below the minimum size defined for the group. For example, suppose the desired capacity is two VMs, the minimum size is one, and the maximum size is 10. Eight scale-out events bring the desired capacity to the maximum size of 10 VMs. Scale-out actions stop. If another spike occurs, traffic responses could be delayed or random traffic could be dropped.

The following examples show how an autoscaling group with a Target Tracking Policy can change the desired capacity of an autoscaling group:

- **Initial State (3 VMs)**
  1. The VMs report CPU utilizations of 80%, 90%, and 85%, so the aggregate CPU utilization is 85%.
  2. Because the aggregate is slightly above the 80% target, the system waits through the cooldown period to see whether the condition persists.
  3. The condition persists for a few minutes after the cooldown period ends, so a scale-out action is triggered, increasing the desired capacity to 4 VMs.
- **State After Scale-Out (4 VMs)**
  1. The VMs report CPU utilizations of 50%, 40%, 25%, and 35%, so the aggregate CPU utilization is 37.5%.
  2. The aggregate is well below the 80% target, but autoscaling does not immediately scale in. Instead, it waits through the cooldown period and checks whether the low utilization remains consistent and significantly below target.
  3. If the low utilization is confirmed, a scale-in event reduces the desired capacity back to 3 VMs.
- **Stable State (2 VMs)**
  1. The VMs report CPU utilizations of 65% and 55%, so the aggregate CPU utilization is 60%.
  2. Although the aggregate is below the 80% target, it is close enough that autoscaling considers the system stable.
  3. No scale-out or scale-in action is triggered, because this level of utilization efficiently uses the current capacity.

## Health Monitoring

Autoscaling uses health checks to determine the status of a VM in the InService state.

- Health Checks
- Grace Period

- Amazon EC2 Status Checks evaluate whether the VM is running and look for underlying hardware or software issues that might compromise the VM. Autoscaling performs these status checks at one-minute intervals. If all checks pass, the overall status of the VM is **OK**. If one or more checks fail, the overall status is **Impaired**.
- Custom Health Checks expand the scope of health monitoring.Each Cloud Connector posts an individual custom health metric at one-minute intervals to the `Zscaler/Cloud Connectors` custom namespace in CloudWatch. The custom metric value is 0 for an unhealthy VM or 100 for a healthy VM. The Lambda function evaluates recent health data using sliding window logic with the following configurable environment variables: If either the 5- or 7-minute threshold is crossed, the VM is determined to be unhealthy.
  - The size of the sliding window. The default value is 10 consecutive minutes.
  - The amount of time the VM was in an unhealthy state. The default value for defining a VM as unhealthy is 5 consecutive minutes.
  - The tolerance for flapping values in the sliding window. The default value is 7 unhealthy counts in 10 consecutive minutes.

In logs and reports, the custom health metric is displayed as `cloud_connector_aggr_health`.

A new Cloud Connector has a specific amount of time after it is in service before AWS autoscaling checks its health status. This gives the VM time to boot up and become healthy before autoscaling can determine it to be unhealthy and terminate it. This amount of time is called a grace period. By default, the grace period is 900 seconds (15 minutes). If the VM is healthy after the grace period ends, it remains in service. Otherwise, autoscaling makes an API call to remove the VM from the Zscaler Admin Console and it is then terminated.

## Lifecycle Management

- Warm Pool
- Lifecycle Hooks

A warm pool contains pre-initialized VMs that are ready to start handling traffic. This reduces latency caused by situations such as long boot times. When a scale-out event happens, the autoscaling group draws from its warm pool to meet the new desired capacity. VMs that leave the warm pool count toward the desired capacity of the group. This process is called a warm start.

The VMs in the warm pool are in either the **Stopped**or **Running**state, based on your selection during deployment. Keeping the VMs in a **Stopped**state saves on cost, because you only pay for VMs that are running. In the Zscaler Admin Console, stopped VMs are shown as inactive (red).

- Warm Pool Sizing Options
- Warm Pool Reuse Policy

The following warm pool sizing options are available:

- By default, the size of a warm pool is dynamic, being calculated as the difference between the autoscaling group's maximum capacity and its desired capacity. For example, if the desired capacity of your autoscaling group is 5 and the maximum capacity is 8, the initial size of the warm pool is 3.
- During deployment, you can use the `MaxGroupPreparedCapacity` option to specify a custom value that is greater than the current capacity for the group. In this case, the warm pool size is the difference between the custom value and the desired capacity of the group. For example, if the desired capacity of your autoscaling group is 6, the maximum capacity is 18, and the custom value is 8, the size of the warm pool is 2. This option is useful for managing the cost-effectiveness of warm pools for large autoscaling groups.
- To set the warm pool size to a static value, set a warm pool minimum size during deployment. This ensures that a certain number of warmed VMs are always available to handle traffic. No minimum size is set by default.

By default, when a scale-in event happens, AWS autoscaling terminates a VM and then launches a new VM into the warm pool to replace it. You can instead enable the reuse policy during deployment. The reuse policy returns VMs that are already configured and able to handle traffic to the warm pool.

An autoscaling group takes custom actions to keep a VM in a wait state due to a lifecycle hook. There are two types of lifecycle hooks available for VMs in autoscaling groups:

- **Launch Lifecycle Hook**:Triggered when a new VM in an autoscaling group is about to be launched. The custom actions perform any necessary initialization or configuration steps before the VM goes into service.
- **Termination Lifecycle Hook**: Triggered when a VM in an autoscaling group is about to be terminated. The custom actions perform any necessary cleanup or data backup steps before the VM is terminated.

The lifecycle depends on whether the VM is active or in a warm pool.

- Active VM Lifecycle
- Warm VM Lifecycle

The following sections describe the lifecycle of an active VM during its launch and termination.

- Launch Lifecycle
- Termination Lifecycle

Autoscaling launches a VM into an autoscaling group in response to any of the following events:

- An increase in demand triggers a scale-out action.
- An unhealthy VM is terminated and needs replacing.
- You manually increase the size of the group.

The launch lifecycle proceeds as follows:

1. The autoscaling group starts to launch the VM and puts it into the **Pending**state.
2. The launch lifecycle hook puts the VM in the **Pending:Wait** state and performs the custom actions associated with the hook, including registering the VM and reporting that the VM is healthy. The VM remains in that state for 30 minutes (the Zscaler default value). If it completes the custom actions before 30 minutes elapse, the autoscaling group continues the launch process.
3. The VM enters the **Pending:Proceed** state.
4. The autoscaling group moves the VM into the **InService**state.

Autoscaling terminates a VM in response to any of the following events:

- A decrease in demand triggers a scale-in action.
- Lambda determines that a VM is unhealthy.
- You manually decrease the size of the group.

The termination lifecycle proceeds as follows:

1. The autoscaling group starts to terminate the VM and puts it into the **Terminating**state.
2. The termination lifecycle hook puts the VM into the **Terminating:Wait** state and performs the custom actions associated with the hook. These actions include making an API call to remove the VM from the Cloud Connector Group in the Zscaler Admin Console and notifying the autoscaling group that the VM is ready to be terminated. The VM remains in that state for 15 minutes (the Zscaler default value). If the custom actions complete before 15 minutes elapse, the autoscaling group continues the termination process.
3. When the autoscaling group receives the notification from the lifecycle hook that the custom actions are complete, it moves the VM into the **Terminating:Proceed** state.
4. The autoscaling group moves the VM into the **Terminated** state.

You can use lifecycle hooks with warm pools. Reasons for using them include ensuring there is enough time for VMs entering the warm pool to initialize and for VMs leaving the warm pool to become ready to handle traffic.

The lifecycle of a VM in a warm pool is as follows:

This description applies to warm pools where VMs are configured to be in a **Stopped**state. If VMs are configured to be in a **Running**state, the state is **Warmed:Running** instead of **Warmed:Stopped**.

1. The new VM in the warm pool starts up and enters the **Warmed:Pending** state.
2. After the VM enters the **Warmed:Pending:Wait** state, it pauses to perform a custom action.
3. The VM waits for the custom action to complete before the VM stops and enters the **Warmed:Stopped** state.
4. A launch event such as a scale-out action occurs.
5. After the VM reaches the **Pending:Wait** state, it pauses to perform a custom action.
6. When the custom action completes, the VM restarts and enters the **InService** state.

If traffic is high enough to deplete the warm pool, the autoscaling group can launch a VM directly into itself, if the group is not at its maximum capacity. If the autoscaling group launches a VM directly, the VM pauses only to perform a custom action when it enters the **Pending:Wait** state.

## Viewing Metrics and Logs

- Autoscaling group details
- Activity History
- CloudWatch Metrics
- CloudWatch Logs
- Zscaler Admin Console

The details page for an autoscaling group contains comprehensive information about the group, such as the capacity overview, configuration settings, scaling policy, instance management, activity history, metrics, and so on.

To view autoscaling group details:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view activity.

See image.

[Image: Capacity overview section in the Amazon EC2 Console showing sections for Desired capacity, Scaling limits, Desired capacity type, and Status. Below this section, the Details, Integrations, Automatic scaling, Instance management, Instance refresh, Activity, and Monitoring tabs provide additional details.]

You can see the current status of a scaling action that is in progress and whether it was successful.

To view activity history:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view activity.
4. On the details page for the autoscaling group, click the **Activity**tab.
5. Scroll to the **Activity history** section.

You can view autoscaling group metrics in the Amazon EC2 Console and the CloudWatch console.

To view the metrics from the details page of an autoscaling group:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view metrics.
4. On the autoscaling group details page, click the **Monitoring**tab.
5. (Optional) If you want to see monitoring graphs of aggregated VM metrics for the group, click the **EC2**tab.

See image.

[Image: Viewing Auto Scaling group metrics from the Amazon EC2 Console]

To view metrics on the CloudWatch dashboard:

1. Open the [CloudWatch console](https://console.aws.amazon.com/cloudwatch/).
2. Do one of the following:
  - Go to **Dashboards**> **Custom dashboards** > <Your Dashboard>.
  - Go to **Dashboards**> **Automatic dashboards** > **AutoScaling**.

See image.

[Image: Viewing Auto Scaling metrics from the CloudWatch Dashboard]

Lambda writes logs to Amazon CloudWatch in a designated log group that contains log streams for each invocation of the Lambda function.

To view the logs:

1. In the Lambda console, open the **Functions**page.
2. Locate and then select the Lambda function.
3. Click the **Monitor**tab and scroll to the **CloudWatch Logs** section.

See image.

[Image: Tables in the Lambda console listing invocations, with columns for #, Timestamp, Request ID, Log Stream, Billed duration, and Memory.]

By default, CloudWatch retains the logs for three days. You can change the retention period via the **Actions**menu on the Log groups page in the CloudWatch console.

The autoscaling group name and instance IDs in the Amazon EC2 Console map to the Cloud Connector Group name and VM names in the Zscaler Admin Console. You can view the status of each VM in the Zscaler Admin Console.

To view the status:

1. Go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Groups.** The value of the **Auto Scaling** column is **true**if the Cloud Connector Group maps to an AWS autoscaling group.
2. Go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Overview**and scroll to the **Geo View** section. Active VMs in the group are displayed in green. Inactive VMs in the group are displayed in orange. You can watch the status of the VMs change as they are added to or removed from an autoscaling group. Click a VM to see its details. See image. [Image: The Geo View section of the Monitoring page in the Zscaler Admin Console.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-cloud-connector-deployments-azure-virtual-machine-scale-sets","lastmod":"2026-11-01T23:53Z","nid":"1528441"} -->
## Understanding Cloud Connector Deployments with Azure Virtual Machine Scale Sets

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-cloud-connector-deployments-azure-virtual-machine-scale-sets
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Cloud Connector Deployment Management > Cloud Connector Deployment Management for Azure > Understanding Cloud Connector Deployments with Azure Virtual Machine Scale Sets
- Last modified: 2026-11-01T23:53Z
- Summary: Information about Azure Virtual Machine Scale Sets (VMSS) deployment with Zscaler Cloud Connector

An Azure Virtual Machine Scale Sets (VMSS) deployment dynamically adds Cloud Connector virtual machines (VMs) to a scale set to meet the current load when it increases, and it removes Cloud Connector VMs from the scale set when the load decreases. For example, consider an Azure Virtual Desktop deployment, where users log in to their own virtual workstations at the beginning of the work day and log out at the end of the day. This causes fluctuations in the number of users and the amount of traffic flow during these periods.

VMSS also constantly monitors the health of each VM in the scale set. It removes unhealthy VMs from the scale set and replaces them with healthy ones. If someone manually terminates a VM that is part of a scale set from the Azure portal, the VMSS likewise replaces the VM.

Stopping or rebooting a VM that is part of a scale set from the Azure portal could cause the VM to be terminated.

VMSS provides the following benefits:

- Dynamically scales the number of VMs in the scale set to match demand.
- Automatically removes unhealthy VMs and replaces them with healthy ones.
- Deploys VMs across availability zones for high availability. The Internal Load Balancer (ILB) distributes traffic among the VMs.

This article describes VMSS and how it works in a Cloud Connector deployment. The deployment template prompts you to configure certain VMSS settings mentioned in this article. For information about the deployment template and the deployment steps, see [Deployment Templates for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector#azure-terraform) and [Deploying Zscaler Cloud Connector with Microsoft Azure](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-microsoft-azure). For comprehensive VMSS information, refer to the [Azure product documentation](https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/).

## Topology

The following sections provide a diagram depicting the topology of a VMSS deployment and a description of its components and flow.

- Topology diagram
- Topology details

[Image: Diagram showing a Cloud Connector Virtual Machine Scale Sets (VMSS) deployment in Azure]

- The security stack is deployed into its own Security Resource Group to simplify the management of resources. Zscaler recommends that you deploy the security stack into its own Security VNet and that you peer Workload VNets with it. After the security stack is deployed, route tables in the Workload VNets should have a user-defined route steering traffic to the ILB in front of the Cloud Connectors.
- An Internal Load Balancer (ILB) is deployed in front of the Cloud Connectors and is the entry point for the security stack.
- A VMSS is created in each configured zone to provide high availability across zones.
- A NAT Gateway (NATGW) used for outbound traffic from the Cloud Connectors is deployed in each configured zone and has a dedicated IP address associated with it.
- There are two Azure functions: The Azure Functions communicate with the Cloud Connector API server via REST APIs. Azure Functions do not communicate directly with Cloud Connectors. The Azure Functions app contains Azure Functions and runs a ZIP file to start them. It finds the ZIP file in a new storage account that is created at runtime or from an existing storage account that you specify during deployment.
  - **Health Monitoring**: Uses the custom metrics published by each Cloud Connector to determine whether there are any unhealthy Cloud Connectors that need to be replaced. The function terminates an unhealthy instance and immediately replaces it with a new one. This function runs at one-minute intervals.
  - **Resource Sync**: Ensures that the VMs in a Cloud Connector Group on the Zscaler Admin Console match the VMs in your VMSS. If the function finds a Cloud Connector in the Cloud Connector Group that is not in the VMSS, it cleans up that instance in the Cloud Connector Group to ensure that the two entities are in sync. This function runs at 30-minute intervals.

## Scale-Out and Scale-In

Each Cloud Connector independently reports custom CPU utilization metrics to the Azure Monitor Service at one-minute intervals to advertise the load it is handling. VMSS uses the aggregate CPU utilization of all VMs in the scale set to determine when to trigger scale-out and scale-in events and how aggressively to do so.

Custom CPU metrics provide more detailed information about CPU usage, so Cloud Connector publishes them instead of VM-level metrics.

- Scaling Rules
- Scheduled Scaling

Scaling rules define the parameters for triggering scale-out and scale-in events. Zscaler recommends the following default thresholds and values:

| Parameter | Description | Scale-Out Rule | Scale-In Rule |
| --- | --- | --- | --- |
| CPU utilization threshold | The aggregate percentage of CPU utilization for the VMs in the scale set. | 70% | 50% |
| Duration | The number of consecutive minutes after the threshold is crossed before a scale-out or scale-in event is triggered. | 10 | 10 |
| Cooldown | The number of minutes to wait before triggering another scale-out or scale-in event. Metrics continue to be monitored and reported during the cooldown period. This gives the VMSS time to stabilize and determine how the updated number of VMs impacts the CPU utilization. | 15 | 15 |
| Instance count | The number of VMs to remove or add for a single scale-out or scale-in event. | 1 | 1 |

Examples:

- There are 4 VMs in a scale set. The VMs report CPU utilization of 80%, 60%, 75%, and 90%, so the aggregated CPU utilization for the scale set is 76.25%. The CPU utilization remains higher than the scale-out threshold for 10 consecutive minutes, so a scale-out event adds one VM to the scale set, bringing the number of VMs to 5.
- There are three VMs in a scale set. The VMs report CPU utilization of 50%, 40%, and 35%, so the aggregated CPU utilization for the scale set is 41.7%. The aggregate CPU utilization remains lower than the scale-in threshold for 10 consecutive minutes, so a scale-in event removes one VM from the scale set, bringing the number to two. During the cooldown period, a traffic spike brings the aggregated CPU utilization to 83%, so when the cooldown period ends, a scale-out event adds one VM to the scale set, bringing the number of VMs back to three.
- There are two VMs in a scale set. The VMs report CPU utilization of 65% and 55%, so the aggregated CPU utilization for the VMSS is 60%. No scale-out or scale-in event is triggered because the aggregated CPU utilization remains within the scale-out and scale-in thresholds for 10 consecutive minutes.

In logs and reports, the CPU utilization metric is displayed as `smedge_cpu_utilization`.

If you have predictable load patterns, you can define a schedule for scale-out and scale-in events. This ensures that enough VMs are provisioned before the predicted spike. For example, if a batch job runs every Saturday at 6:00 PM, you could preemptively schedule a scale-out event for 5:45 PM. You can define the following parameters during deployment:

- **Minimum instances**: The minimum number of VMs in the scaling set during the scheduled scaling event.
- **Days of week**: The days of the week when the schedule takes effect.
- **Start time**: The time in hours and minutes to start the scheduled scaling event.
- **End time**: The time in hours and minutes to end the scheduled scaling event.

## Cloud Connector Health Monitoring

Health monitoring includes the following entities:

- **Custom Metric Publishing**: Each Cloud Connector publishes a VM-level custom health metric at one-minute intervals. This metric value is 0 for an unhealthy VM or 100 for a healthy VM.
- **Health Monitoring**: The Health Monitoring function consumes the health metric at one-minute intervals and initiates the termination of a VM that it determines is unhealthy.

In logs and reports, the health metric is displayed as `cloud_connector_aggr_health`.

- Grace Period
- Terminating Unhealthy VMs

A grace period allows a Cloud Connector to boot up before its health is evaluated, and it is potentially terminated. The grace period lasts until one of the following events occurs:

- The VM has been alive for more than 30 minutes.
- The VM reports at least one healthy metric.

After the grace period ends, a Cloud Connector is considered unhealthy if the custom health metric is reported as either:

- **None**or **0** for 7 out of the last 10 samples, starting with the first healthy sample
- **None**or **0** for 5 consecutive samples, starting with the first healthy sample

The Health Monitoring function determines whether a VM is unhealthy. This function terminates an unhealthy VM after the grace period ends and the unhealthy criteria are met. The VM is replaced immediately.

Unhealthy instances are terminated in iterations. In a single iteration, a VMSS can terminate 20% of the instances, or one instance, whichever is greater. The instance to terminate is based on which instance has the most healthy statuses over a 10-sample stretch. If multiple instances have the same number of unhealthy statuses, the instances to terminate are chosen randomly.

## Viewing Metrics and Logs

You can view the following metrics and logs in the [Azure portal](https://portal.azure.us/).

- Metrics
- Functions App Logs

- Cloud Connector Metrics
- VMSS Metrics

- Recent Invocations
- Log Streaming in Real Time
- Application Insights

Cloud Connectors publish health metrics at one-minute intervals and are managed by Application Insights.

To display the metrics:

1. Navigate to **Resource Groups** > <Resource Group> > <VMSS> > <VM> > **Monitoring**> **Metrics**.
2. On the **Metrics**page, click **Add metric**.
3. Select the following parameters:
  - Scope: <VM name>
  - Metric Namespace: **zscaler/cloudconnectors**
  - Metric: **cloud_connector_aggr_health**
  - Aggregation: **Avg** (average)

[Image: Graph showing query for Cloud Connector metrics where you use the Scope, Metric Namespace, Metric, and Aggregation drop-down menus to specify query parameters]

Cloud Connectors in a scale set publish scaling metrics to the Health Monitoring function at one-minute intervals. VMSS consumes metrics from Azure Monitor for scaling decisions. The scaling metrics include `smedge_cpu_utilization`, `smedge_mem_utilization`, `smedge_bytes_in`, and `smedge_bytes_out`. The scaling rules compare the `smedge_cpu_utilization` value with the defined threshold.

To display the VMSS metrics:

1. Navigate to **Resource groups** > <Resource Group> > <VMSS> > <VM> > **Monitoring**> **Metrics**.
2. On the **Metrics**page, click **Add metric**.
3. Select the following parameters:
  - **Scope**: VMSS name
  - **Metric Namespace**: **zscaler/cloudconnectors**
  - **Metric**: **smedge_metrics**
  - **Aggregation**: **Avg** (average)
4. Click **Add filter**.
5. Select the following parameters:
  - **Property**: **metric_name**
  - **Operator**:**=**
  - **Values**: **smedge_cpu_utilization**

[Image: Graph showing query for VMSS metrics where you use the Scope, Metric Namespace, Metric, and Aggregation drop-down menus to specify query parameters]

An Azure invocation is logged each time an Azure function is executed.

To view recent invocations:

1. Go to **Resource groups** > <Resource Group>. The **Resource group** page appears.
2. In the **Name**column on the **Resource**tab, find the Functions App and click it. The **Functions App** page appears.
3. On the **Functions**tab, click the function in the **Name**column. The details page for the Functions app appears.
4. Click the **Invocations**tab and then click the invocation in the **Date**column.

[Image: Viewing recent App Function Invocations in Azure Portal]

You can view logs in real time for functions that are executing.

To view real-time logs:

1. Go to **Resource groups** > <Resource Group>. The **Resource group** page appears.
2. In the **Name**column on the **Resources**tab, find the Functions App and click it in the **Name**column. The **Functions App** page appears.
3. On the **Functions**tab, click the function in the **Name**column. The details page for the Functions app appears.
4. Click the **Logs**tab.

[Image: Viewing real-time App Function logs in the Azure Portal]

The Application Insights feature allows you to perform queries to view specific log messages, executions, time frames, and so on. For example, you can view Health Monitoring function logs that report that the VMSS found no instances to terminate. A specific message is defined when querying the logs, which allows you to refine your search instead of manually going through each invocation or continuously watching the real-time streaming of logs.

To view logs through Application Insights:

1. Go to **Resource groups** > <Resource Group>.
2. On the **Application Insights** page, click **Logs**.
3. Enter a query and then click **Run**. For example, the following query would show you when there are no instances to terminate. `union traces | union exceptions | where timestamp > ago(1d) | where customDimensions['Category'] == 'Function.healthMonitor.User' or customDimensions['Category'] == 'Function.healthMonitor' | where message contains "No instances to terminate on this iteration." | order by timestamp asc | project timestamp, message = iff(message != '', message, iff(innermostMessage != '', innermostMessage, customDimensions.['prop__{OriginalFormat}']))`

[Image: Viewing Health Monitor function logs through Application Insights]

## Access to Azure Resources

Managed identities provide granular access control for Azure resources, which eliminates the need to explicitly store secret credentials within the Azure environment.

Azure Key Vault securely manages credentials for external services such as the Zscaler Admin Console.

Two user-assigned managed identities are required to perform Azure operations:

- Cloud Connector
- Functions App

This managed identity allows Cloud Connectors to perform Azure operations such as network interface discovery and metric publishing. It needs the following roles:

- Network Contributor
- Monitoring Metrics Publisher
- Storage Queue Data Contributor

This managed identity allows the Azure Functions App to make API calls to perform operations such as instance termination, instance replacement, and metric reading. It needs the following roles:

- Network Contributor
- Virtual Machine Contributor
- Monitoring Contributor
- Managed Identity Operator
- Storage Blob Data Reader

User-assigned managed identities allow access to different entities in a VMSS deployment. Ensure that Cloud Connector is not assigned an Azure System-Assigned Managed Identity, because that identity overrides the deployment requirements.

For information about creating managed identities and assigning roles, see [Deploying Zscaler Cloud Connector with Microsoft Azure](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-microsoft-azure).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-cloud-connector-deployments-google-cloud-platform-managed-instance-groups-autoscaling","lastmod":"2026-11-20T12:54Z","nid":"1535452"} -->
## Understanding Cloud Connector Deployments with Google Cloud Platform Managed Instance Groups with Autoscaling

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-cloud-connector-deployments-google-cloud-platform-managed-instance-groups-autoscaling
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Cloud Connector Deployment Management > Cloud Connector Deployment Management for GCP > Understanding Cloud Connector Deployments with Google Cloud Platform Managed Instance Groups with Autoscaling
- Last modified: 2026-11-20T12:54Z
- Summary: Information about Google Cloud Platform autoscaling managed instance group (MIG) deployment with Zscaler Cloud Connector

An AWS Elastic Compute Cloud (EC2) Autoscaling deployment dynamically adds Cloud Connector virtual machines (VMs), which are EC2 instances, to an Autoscaling group to meet the current load, and removes Cloud Connector VMs from the group when the load decreases. You define the desired capacity and the minimum and maximum number of VMs in the group.

Autoscaling also constantly monitors the health of each VM in the group. It removes unhealthy VMs from the group and replaces them with healthy ones. If someone manually terminates a VM that is part of an autoscaling group from the Amazon EC2 Console, the VM is likewise replaced.

When deploying and using autoscaling groups (ASGs), take note of the following:

- Only deploy an ASG with an ASG template or a non-ASG with a non-ASG template.
- Stopping or rebooting a VM that is part of an ASG from the Amazon E2 Console could cause the VM to be terminated.
- If you provision a non-ASG URL for a Cloud Connector and try to configure a Cloud Connector in ASG mode, Cloud Connector rejects the deployment.

AWS autoscaling provides the following benefits:

- Dynamically scales the number of VMs in the autoscaling group to match demand.
- Automatically removes unhealthy VMs and replaces them with healthy ones.
- Deploys VMs across availability zones for high availability. A Gateway Load Balancer (GWLB) distributes traffic among the VMs.

This article describes AWS autoscaling and how it works in a Cloud Connector deployment. The deployment template prompts you to configure certain autoscaling settings mentioned in this article. After deployment, you can modify the settings in the [Amazon EC2 Console](https://console.aws.amazon.com/ec2/). For information about the deployment template and the deployment steps, see [Deployment Templates for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/deployment-templates-zscaler-cloud-connector) and [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services). For comprehensive autoscaling information, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

## Topology

The following sections provide a diagram depicting the topology of an autoscale deployment and a description of its components and flow.

- Topology diagram
- Topology details

[Image: Diagram showing a Cloud Connector Auto Scaling deployment in AWS]

- The workload servers and the autoscaling group are deployed in separate subnets in the VPC. They are deployed into a single regional availability zone to simplify the management of resources. Alternatively, you can deploy multiple autoscaling groups in multiple availability zones to provide additional reliability and redundancy.
- A GWLB is deployed in front of the Cloud Connectors. It is the entry point for traffic from the endpoints to the security stack. After the security stack is deployed, in the route tables in the workload subnets, you define a route that steers traffic to the GWLB. To learn more, see [Deploying Zscaler Cloud Connector with Amazon Web Services](https://help.zscaler.com/cloud-branch-connector/deploying-zscaler-cloud-connector-amazon-web-services).
- A NAT gateway used for outbound traffic from the Cloud Connectors is deployed in a public subnet in the availability zone. The NAT gateway has a dedicated IP address associated with it.
- The following services run in the AWS namespace associated with your account. Zscaler Lambda; CloudWatch; EventBridge
- After a termination event, Lambda initiates a REST API call to the Zscaler Admin Console so the terminated VM can be removed from the Cloud Connector group.

The Zscaler Lambda function:

- Evaluates custom health metrics published by each VM. If the VM does not publish health metrics, Lambda treats missing data points as unhealthy by default. If you want Lambda to ignore missing data points, change the value of the `MISSING_DATAPOINTS_UNHEALTHY` environment variable in the Lambda console (Functions > <Auto Scaling group function> > Configuration > Environment variables).
- Cleans up the Zscaler cloud resources associated with the VM when the VM is terminated. This includes resources allocated to Internet & SaaS (ZIA) and Private Access (ZPA).
- Ensures smooth termination of autoscaling lifecycle events after cleaning up the cloud resources.
- Manages the termination of VMs in a warm pool.

The following conditions trigger Lambda via AWS EventBridge:

- **Periodic execution**: Triggered every minute to check VM health.
- **EC2 instance termination events**: Triggered asynchronously after a VM termination event completes.
- **EC2 lifecycle termination events**: Triggered asynchronously after a lifecycle termination event completes.

After any of these events triggers the Zscaler Lamba function, it runs for a maximum of three minutes and then terminates automatically.

Amazon CloudWatch monitors your AWS resources and security stack in real time. CloudWatch collects and stores logs, displays data on the CloudWatch dashboard, and triggers alarms based on specific metrics identified in the logs.

For additional information about CloudWatch, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

- Metrics
- Alarms
- Logs

A metric is a time-ordered set of data points that is published to CloudWatch. The metric is the entity being monitored, and the data points are evaluation periods during which metric values change over time. Amazon EC2 autoscaling metrics that collect information about autoscaling groups are in the `AWS/AutoScaling` namespace. Amazon EC2 instance metrics that collect CPU and other usage data from VMs in autoscaling groups are in the `Zscaler/Cloud Connectors` namespace.

CloudWatch enables you to create the following types of alarms:

- **Metric Alarm**: Monitors a single CloudWatch metric or the result of a math expression based on CloudWatch metrics. The alarm performs one or more actions based on a metric and target value during a number of data points. By default, the number of data points is 10, so if the metric value reaches the threshold for 10 consecutive minutes, the alarm is triggered. An alarm's possible actions include performing an Amazon EC2 autoscaling action, performing an Amazon EC2 action, and sending a notification to EventBridge. The Target Tracking Policy automatically configures the CloudWatch alarms for scale-out and scale-in events. A high alarm triggers a scale-out event, and a low alarm triggers a scale-in event.
- **Composite Alarm**: Includes a rule expression that considers the status of other alarms you created. The composite alarm goes into an Alarm state if all the rule conditions are met. The rule expression can include metric alarms or other composite alarms.

The AWS CloudWatch Logs service allows you to monitor, store, and access logs from Amazon EC2 instances and other systems, applications, and AWS services in a centralized way. The CloudWatch Logs service presents all your logs from any source as a single and consistent flow of events sorted by date and time. This makes it easy to view logs, search logs for specific error codes or patterns, filter logs based on specific fields, and archive logs securely for future analysis.

You can also query your logs with a powerful query language, audit and mask sensitive information in logs, and use filters or an embedded log format to generate metrics from logs. For more information, refer to the [AWS product documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html).

This EC2 service generates events based on state changes, such as the termination of a VM. Amazon EventBridge listens for the events and routes them from sources to targets based on predefined rules. For example, the EC2 Lifecycle Termination rule sends a termination event to the Lambda function that handles lifecycle termination.

## Scale-Out and Scale-In

Each Cloud Connector independently reports custom CPU utilization metrics to Amazon CloudWatch at one-minute intervals to advertise the load it is handling. AWS autoscaling uses the aggregate CPU utilization of all VMs in the autoscaling group to determine when to trigger scale-out and scale-in events and how aggressively to do so.

Autoscaling uses custom CPU metrics instead of VM-level metrics because custom metrics provide more detailed and precise information about CPU usage.

- Scaling Policy
- Cooldown Period and Tolerance
- Capacity and Sizing
- Examples

A Target Tracking Scaling Policy, which is a type of Dynamic Scaling Policy, manages scale-out and scale-in events. The policy defines when to increase or decrease the *desired capacity* of the group based on the aggregate custom CPU utilization metric for all VMs in the group and a target value defined in the policy. The policy defines what action to take when an Alarm-level CloudWatch alarm is triggered. You can view the policy on the details page for the autoscaling group in the EC2 Portal.

The Target Tracking Policy has a default target value of 80%. The policy automatically configures the CloudWatch alarms for scale-out and scale-in events:

- **Scale-Out**: A scale-out event is triggered automatically if the aggregate CPU utilization is more than 80% for 180 seconds (three minutes).
- **Scale-In**: A scale-in event is triggered automatically if the aggregate CPU utilization is less than 80% for 900 seconds (15 minutes).

In logs and reports, the CPU utilization metric is displayed as `smedge_cpu_utilization`.

Target Tracking provides the following safeguards:

- **Cooldown Period:** When a scale-out or scale-in event occurs, autoscaling automatically applies a cooldown period, during which it ignores new metric changes to give the system time to stabilize. By default, the cooldown period is 300 seconds (5 minutes).
- **Tolerance Level**: Autoscaling adds *error bands* around the target level. This margin prevents small fluctuations from triggering scale-out or scale-in actions. For example, with the 80% target level, autoscaling does not act immediately when the metric reaches 80.1% or 79.9%.

During deployment, you configure the maximum size, minimum size, and desired capacity for an autoscaling group. When a scaling event happens, autoscaling automatically determines the number of VMs to add or remove to bring the metric closer to the target value. The autoscaling group adjusts the desired capacity based on that target level.

The desired capacity cannot exceed the maximum size or fall below the minimum size defined for the group. For example, suppose the desired capacity is two VMs, the minimum size is one, and the maximum size is 10. Eight scale-out events bring the desired capacity to the maximum size of 10 VMs. Scale-out actions stop. If another spike occurs, traffic responses could be delayed or random traffic could be dropped.

The following examples show how an autoscaling group with a Target Tracking Policy can change the desired capacity of an autoscaling group:

- **Initial State (3 VMs)**
  1. The VMs report CPU utilizations of 80%, 90%, and 85%, so the aggregate CPU utilization is 85%.
  2. Because the aggregate is slightly above the 80% target, the system waits through the cooldown period to see whether the condition persists.
  3. The condition persists for a few minutes after the cooldown period ends, so a scale-out action is triggered, increasing the desired capacity to 4 VMs.
- **State After Scale-Out (4 VMs)**
  1. The VMs report CPU utilizations of 50%, 40%, 25%, and 35%, so the aggregate CPU utilization is 37.5%.
  2. The aggregate is well below the 80% target, but autoscaling does not immediately scale in. Instead, it waits through the cooldown period and checks whether the low utilization remains consistent and significantly below target.
  3. If the low utilization is confirmed, a scale-in event reduces the desired capacity back to 3 VMs.
- **Stable State (2 VMs)**
  1. The VMs report CPU utilizations of 65% and 55%, so the aggregate CPU utilization is 60%.
  2. Although the aggregate is below the 80% target, it is close enough that autoscaling considers the system stable.
  3. No scale-out or scale-in action is triggered, because this level of utilization efficiently uses the current capacity.

## Health Monitoring

Autoscaling uses health checks to determine the status of a VM in the InService state.

- Health Checks
- Grace Period

- Amazon EC2 Status Checks evaluate whether the VM is running and look for underlying hardware or software issues that might compromise the VM. Autoscaling performs these status checks at one-minute intervals. If all checks pass, the overall status of the VM is **OK**. If one or more checks fail, the overall status is **Impaired**.
- Custom Health Checks expand the scope of health monitoring.Each Cloud Connector posts an individual custom health metric at one-minute intervals to the `Zscaler/Cloud Connectors` custom namespace in CloudWatch. The custom metric value is 0 for an unhealthy VM or 100 for a healthy VM. The Lambda function evaluates recent health data using sliding window logic with the following configurable environment variables: If either the 5- or 7-minute threshold is crossed, the VM is determined to be unhealthy.
  - The size of the sliding window. The default value is 10 consecutive minutes.
  - The amount of time the VM was in an unhealthy state. The default value for defining a VM as unhealthy is 5 consecutive minutes.
  - The tolerance for flapping values in the sliding window. The default value is 7 unhealthy counts in 10 consecutive minutes.

In logs and reports, the custom health metric is displayed as `cloud_connector_aggr_health`.

A new Cloud Connector has a specific amount of time after it is in service before AWS autoscaling checks its health status. This gives the VM time to boot up and become healthy before autoscaling can determine it to be unhealthy and terminate it. This amount of time is called a grace period. By default, the grace period is 900 seconds (15 minutes). If the VM is healthy after the grace period ends, it remains in service. Otherwise, autoscaling makes an API call to remove the VM from the Zscaler Admin Console and it is then terminated.

## Lifecycle Management

- Warm Pool
- Lifecycle Hooks

A warm pool contains pre-initialized VMs that are ready to start handling traffic. This reduces latency caused by situations such as long boot times. When a scale-out event happens, the autoscaling group draws from its warm pool to meet the new desired capacity. VMs that leave the warm pool count toward the desired capacity of the group. This process is called a warm start.

The VMs in the warm pool are in either the **Stopped**or **Running**state, based on your selection during deployment. Keeping the VMs in a **Stopped**state saves on cost, because you only pay for VMs that are running. In the Zscaler Admin Console, stopped VMs are shown as inactive (red).

- Warm Pool Sizing Options
- Warm Pool Reuse Policy

The following warm pool sizing options are available:

- By default, the size of a warm pool is dynamic, being calculated as the difference between the autoscaling group's maximum capacity and its desired capacity. For example, if the desired capacity of your autoscaling group is 5 and the maximum capacity is 8, the initial size of the warm pool is 3.
- During deployment, you can use the `MaxGroupPreparedCapacity` option to specify a custom value that is greater than the current capacity for the group. In this case, the warm pool size is the difference between the custom value and the desired capacity of the group. For example, if the desired capacity of your autoscaling group is 6, the maximum capacity is 18, and the custom value is 8, the size of the warm pool is 2. This option is useful for managing the cost-effectiveness of warm pools for large autoscaling groups.
- To set the warm pool size to a static value, set a warm pool minimum size during deployment. This ensures that a certain number of warmed VMs are always available to handle traffic. No minimum size is set by default.

By default, when a scale-in event happens, AWS autoscaling terminates a VM and then launches a new VM into the warm pool to replace it. You can instead enable the reuse policy during deployment. The reuse policy returns VMs that are already configured and able to handle traffic to the warm pool.

An autoscaling group takes custom actions to keep a VM in a wait state due to a lifecycle hook. There are two types of lifecycle hooks available for VMs in autoscaling groups:

- **Launch Lifecycle Hook**:Triggered when a new VM in an autoscaling group is about to be launched. The custom actions perform any necessary initialization or configuration steps before the VM goes into service.
- **Termination Lifecycle Hook**: Triggered when a VM in an autoscaling group is about to be terminated. The custom actions perform any necessary cleanup or data backup steps before the VM is terminated.

The lifecycle depends on whether the VM is active or in a warm pool.

- Active VM Lifecycle
- Warm VM Lifecycle

The following sections describe the lifecycle of an active VM during its launch and termination.

- Launch Lifecycle
- Termination Lifecycle

Autoscaling launches a VM into an autoscaling group in response to any of the following events:

- An increase in demand triggers a scale-out action.
- An unhealthy VM is terminated and needs replacing.
- You manually increase the size of the group.

The launch lifecycle proceeds as follows:

1. The autoscaling group starts to launch the VM and puts it into the **Pending**state.
2. The launch lifecycle hook puts the VM in the **Pending:Wait** state and performs the custom actions associated with the hook, including registering the VM and reporting that the VM is healthy. The VM remains in that state for 30 minutes (the Zscaler default value). If it completes the custom actions before 30 minutes elapse, the autoscaling group continues the launch process.
3. The VM enters the **Pending:Proceed** state.
4. The autoscaling group moves the VM into the **InService**state.

Autoscaling terminates a VM in response to any of the following events:

- A decrease in demand triggers a scale-in action.
- Lambda determines that a VM is unhealthy.
- You manually decrease the size of the group.

The termination lifecycle proceeds as follows:

1. The autoscaling group starts to terminate the VM and puts it into the **Terminating**state.
2. The termination lifecycle hook puts the VM into the **Terminating:Wait** state and performs the custom actions associated with the hook. These actions include making an API call to remove the VM from the Cloud Connector Group in the Zscaler Admin Console and notifying the autoscaling group that the VM is ready to be terminated. The VM remains in that state for 15 minutes (the Zscaler default value). If the custom actions complete before 15 minutes elapse, the autoscaling group continues the termination process.
3. When the autoscaling group receives the notification from the lifecycle hook that the custom actions are complete, it moves the VM into the **Terminating:Proceed** state.
4. The autoscaling group moves the VM into the **Terminated** state.

You can use lifecycle hooks with warm pools. Reasons for using them include ensuring there is enough time for VMs entering the warm pool to initialize and for VMs leaving the warm pool to become ready to handle traffic.

The lifecycle of a VM in a warm pool is as follows:

This description applies to warm pools where VMs are configured to be in a **Stopped**state. If VMs are configured to be in a **Running**state, the state is **Warmed:Running** instead of **Warmed:Stopped**.

1. The new VM in the warm pool starts up and enters the **Warmed:Pending** state.
2. After the VM enters the **Warmed:Pending:Wait** state, it pauses to perform a custom action.
3. The VM waits for the custom action to complete before the VM stops and enters the **Warmed:Stopped** state.
4. A launch event such as a scale-out action occurs.
5. After the VM reaches the **Pending:Wait** state, it pauses to perform a custom action.
6. When the custom action completes, the VM restarts and enters the **InService** state.

If traffic is high enough to deplete the warm pool, the autoscaling group can launch a VM directly into itself, if the group is not at its maximum capacity. If the autoscaling group launches a VM directly, the VM pauses only to perform a custom action when it enters the **Pending:Wait** state.

## Viewing Metrics and Logs

- Autoscaling group details
- Activity History
- CloudWatch Metrics
- CloudWatch Logs
- Zscaler Admin Console

The details page for an autoscaling group contains comprehensive information about the group, such as the capacity overview, configuration settings, scaling policy, instance management, activity history, metrics, and so on.

To view autoscaling group details:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view activity.

See image.

[Image: Capacity overview section in the Amazon EC2 Console showing sections for Desired capacity, Scaling limits, Desired capacity type, and Status. Below this section, the Details, Integrations, Automatic scaling, Instance management, Instance refresh, Activity, and Monitoring tabs provide additional details.]

You can see the current status of a scaling action that is in progress and whether it was successful.

To view activity history:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view activity.
4. On the details page for the autoscaling group, click the **Activity**tab.
5. Scroll to the **Activity history** section.

You can view autoscaling group metrics in the Amazon EC2 Console and the CloudWatch console.

To view the metrics from the details page of an autoscaling group:

1. Open the [Amazon EC2 console](https://console.aws.amazon.com/ec2/).
2. In the navigation pane, click **Auto Scaling Groups**.
3. Select the autoscaling group for which you want to view metrics.
4. On the autoscaling group details page, click the **Monitoring**tab.
5. (Optional) If you want to see monitoring graphs of aggregated VM metrics for the group, click the **EC2**tab.

See image.

[Image: Viewing Auto Scaling group metrics from the Amazon EC2 Console]

To view metrics on the CloudWatch dashboard:

1. Open the [CloudWatch console](https://console.aws.amazon.com/cloudwatch/).
2. Do one of the following:
  - Go to **Dashboards**> **Custom dashboards** > <Your Dashboard>.
  - Go to **Dashboards**> **Automatic dashboards** > **AutoScaling**.

See image.

[Image: Viewing Auto Scaling metrics from the CloudWatch Dashboard]

Lambda writes logs to Amazon CloudWatch in a designated log group that contains log streams for each invocation of the Lambda function.

To view the logs:

1. In the Lambda console, open the **Functions**page.
2. Locate and then select the Lambda function.
3. Click the **Monitor**tab and scroll to the **CloudWatch Logs** section.

See image.

[Image: Tables in the Lambda console listing invocations, with columns for #, Timestamp, Request ID, Log Stream, Billed duration, and Memory.]

By default, CloudWatch retains the logs for three days. You can change the retention period via the **Actions**menu on the Log groups page in the CloudWatch console.

The autoscaling group name and instance IDs in the Amazon EC2 Console map to the Cloud Connector Group name and VM names in the Zscaler Admin Console. You can view the status of each VM in the Zscaler Admin Console.

To view the status:

1. Go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Groups.** The value of the **Auto Scaling** column is **true**if the Cloud Connector Group maps to an AWS autoscaling group.
2. Go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Overview**and scroll to the **Geo View** section. Active VMs in the group are displayed in green. Inactive VMs in the group are displayed in orange. You can watch the status of the VMs change as they are added to or removed from an autoscaling group. Click a VM to see its details. See image. [Image: The Geo View section of the Monitoring page in the Admin Portal, where inactive VMs are red and active VMs are green. This gives a visual display of VMs in an Auto Scaling group as their status changes due to Auto Scaling events. A pop-up window shows details about a VM whose image is hovered over.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-cloud-connector-repository-certificate-expiry-and-renewal","lastmod":"2026-12-09T17:16Z","nid":"1546120"} -->
## Understanding Cloud Connector Repository Certificate Expiry and Renewal

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-cloud-connector-repository-certificate-expiry-and-renewal
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Troubleshooting > Cloud Connector Troubleshooting > Understanding Cloud Connector Repository Certificate Expiry and Renewal
- Last modified: 2026-12-09T17:16Z
- Summary: Information on Cloud Connector repository certificate expiry and renewal.

This article provides troubleshooting information and guidelines about the TLS server certificate for Cloud Connector expiration of the software update repository (`pkg-repo.zscaler.com`). When this certificate is renewed, the repository uses a new DigiCert G2 certificate chain. To learn more, see [End-of-Support for Cloud Connector Repository Certificate](https://help.zscaler.com/product-usage-terms/end-support-cloud-connector-repository-certificate).

When updating your virtual machines (VMs) to use the latest marketplace images, consider the following:

- Required Action to Take
- Users Who Are Impacted
- Cloud Connectors Are Not Automatically Updating
- Redeploying Existing Cloud Connectors
- Changes to ASG Deployments
- Verifying that the AWS ASG Launch Template Is Set to Use the Latest Cloud Connector Image
- Verifying that the Azure VMSS Is Set to Use the Latest Cloud Connector Image
- Verifying that the GCP ASGs Are Set to Use the Latest Cloud Connector Image

Existing, active Cloud Connectors update automatically through regularly scheduled upgrades. The Zscaler service monitors upgrade activity across all clouds and users, and regularly generates internal reports to identify any users whose connectors do not appear to be upgrading.

For new Cloud Connector deployments, Zscaler-provided Infrastructure as Code (IaC) templates are designed to use the latest available image version by default. Unless you hard-code older image versions in custom IaC templates, the main requirement is to rerun or refresh your templates so that subsequent deployments use the latest images.

- Amazon Web Services (AWS): Use image version ZS42.1.0 or later (Deployed AMI Name: starts with zs-cc-ga-03092026).
- Microsoft Azure: Use image version 42.1.0 or later.
- Google Cloud Platform (GCP): Use image version zs-cc-ga-03092026 or later.

For autoscaling group (ASG) deployments, you must update your launch/instance template to reference the new marketplace image. If you do not update your launch/instance template, new instances cannot connect to the software update repository.

If you provision a non-ASG URL for a Cloud Connector and try to configure a Cloud Connector in ASG mode, Cloud Connector rejects the deployment.

To determine whether you are impacted:

1. Check your Cloud Connector software version:
  1. In the Zscaler Admin Console, from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to **Zero Trust Cloud** > **Cloud Connector** > **Cloud Connector Groups**. The **Cloud Connector Groups** page appears.
  2. On the **Cloud Connector Groups** page, expand a Cloud Connector group and click the **Edit** icon. The **Edit Cloud Connector** window appears.
  3. In the **Edit Cloud Connector** window, click the **Upgrade Status** tab.
  4. On the **Upgrade Status** tab, in the **Upgrade Information** section, locate the **Current Version**. Cloud Connectors running version 1.146.5 or later have received the automatic CA bundle update and are not affected. To learn more, see [About Cloud Connector Groups](https://help.zscaler.com/cloud-branch-connector/about-cloud-connector-groups).
2. Check your deployment image version. If you are deploying new Cloud Connectors or using ASGs, verify the marketplace image version in your launch configuration. If the image version is older than the fixed versions, you are using an affected image and must update it. To learn more, see [Identifying the Zscaler Cloud Connector Version](https://help.zscaler.com/cloud-branch-connector/identifying-zscaler-cloud-connector-version).

Cloud or Branch Connectors might not update automatically for reasons including:

- Firewall and/or SSL inspection connectivity issues. Users can resolve this issue in their own environment.
- Modifying the scheduled upgrade windows to circumvent automatic updates. Users can resolve this issue by stopping modifying configurations.
- Zscaler-controlled block filtering (per user request and/or Zscaler debugging necessities). To disable filtering, contact Zscaler Support.
- Cloud Connector appliance issues might prevent updates from proceeding (i.e., process errors, crashes, or disk partition space issues). To troubleshoot this issue, contact Zscaler Support.

Existing Cloud Connectors do not need to be redeployed, as long as they remain current by running the latest software through regular, automatic scheduled upgrades.

Some improvements (i.e., performance enhancements, operating system security fixes, and other platform updates) might only be available through newer image releases. Zscaler recommends that all new deployments use the latest marketplace images and that existing instance fleets be refreshed periodically.

Refreshing existing fleets typically involves updating CI/CD deployment pipelines based on the original IaC method used, such as Terraform or CloudFormation, to ensure that future deployments are not unintentionally pinned to older image versions. This is important for autoscaling deployments, where cloud providers might rely on constructs such as launch templates or Virtual Machine Scale Set (VMSS) profiles.

If you use ASGs (AWS ASG, Azure VMSS, or GCP Managed Instance Group (MIG)), you must update your launch/instance template to reference the new marketplace image.

- AWS: Update the AMI ID in your launch template and create a new launch template version. Update your ASG to use the new launch template version.
- Azure: Update the image reference in your VMSS model and trigger a model update.
- GCP: Create a new instance template with the updated image and update your MIG to use the new template.

If you do not update ASG configurations, newly scaled-out instances use the old image, which is unable to connect to the software update repository after expiration.

The Terraform module templates utilize the following `aws_ami` data source. Without modification, this code asks to find the newest (`most_recent`) AMI ID available for the Cloud Connector image product code. The value is outputted to an attribute: `data.aws_ami.cloudconnector.id`.

```
################################################################################
# Locate Latest CC AMI by product code
################################################################################
data "aws_ami" "cloudconnector" {
most_recent = true
filter {
name = "product-code"
values = var.aws_region == "cn-north-1" || var.aws_region == "cn-northwest-1" ? ["axnpwhsb4facossmbm1h9yad6"] : ["2l8tfysndbav4tv2nfjwak3cu"]
#change product code value for China marketplace
}
owners = ["aws-marketplace"]
}
```

The data source attribute is then fed into the `cc_asg module` as the input variable: `ami_id`.

```
# Create the specified CC VMs via Launch Template and Autoscaling Group
module "cc_asg" {
source = "../../modules/terraform-zscc-asg-aws"
ami_id = contains(var.ami_id, "") ? [data.aws_ami.cloudconnector.id] : var.ami_id
```

You can verify the resulting deployment configuration in AWS within the ASG details.

See image.

By rerunning Terraform utilizing the original deployment state details, the AWS launch template where the `image_id` is changed from `ami-0b11365e64b30005e` (old ZS6.1.26.2) to new `ami-07c8a4afe978a3087` (new ZS42.1.0) is shown. AWS is also bumping the launch template version from two to three. Enter `yes` and press enter to apply the change. Applying this change has no effect on running Cloud Connector appliances on the ASGs that are using this launch template.

See image.

If you check the ASG details again, the launch template is still set to use the latest version, and the AMI ID is changed to `ami-07c8a4afe978a3087`.

See image.

Future scale-out or health-based replacement instances are automatically deployed from this new AMI. If you want to proactively refresh your instance, you can mandate instance replacements with this new AMI, either manually or with cloud native tools (i.e., Instance Refresh), which is recommended as a best practice to test and verify.

Updating the launch template does not automatically replace existing EC2 instances. To roll out the new AMI to your running environment, use the following best practices:

- Use the recommended Instance Refresh feature to replace instances in your ASG automatically. This performs a rolling update, ensuring availability is maintained.
- In the AWS Console, navigate to your ASG's Instance Refresh page and click **Start instance refresh**.
- In Terraform, ensure that your `aws_autoscaling_group` resource includes an `instance_refresh` block to automate this process upon launch template updates.
- Manually terminate instances one by one. The ASG automatically launches replacement instances using the new launch template version and thus the new AMI.

To verify that your Azure VMSS uses the latest Cloud Connector image:

1. Deploy a VMSS deployment with Terraform version 24.3.5. See image.
2. In the Azure portal, go to your VMSS deployment.
3. In your VMSS deployment, from the left-side navigation, click **Operating system**.
4. On the **Operating system** page, click **Change image reference**. See image. The **Change image reference** page appears.
5. On the **Change image reference** page, configure the following:
  - **Select image source**: Select **Platform image**.
  - **Image**: Select the latest marketplace image for Zscaler Cloud Connector.
  - **VM architecture**: Select **x64**. See image.
6. Click **Apply** to apply the changes.
7. On the **Scaling** page, in the **Instance limits** section, configure the following:
  - **Minimum**: Enter `3`.
  - **Maximum**: Enter `5`.
  - **Default**: Enter `3`. See image.
8. Save the profile.

On the **Operating system** page, the newly scaled-out instance has the latest marketplace image, and the **Image Reference** shows the version as `latest`.

See image.

To verify that your GCP ASG uses the latest Cloud Connector image:

1. Deploy a GCP ASG deployment with `production-image-cc-gcp-zs42-202601211704`. See image.
2. In the GCP console, on the **Instance templates** page, create a new instance template.
3. On the **Instance templates** page, search for and select your template.
4. On the instance template page, click **Create similar**. See image.
5. On the **Create an instance template** page, in the **Boot disk** section, click **Change**. The **Boot disk** window appears.
6. In the **Boot disk** window, click the **Custom images** tab.
7. From the **Image** drop-down menu, select the marketplace Zscaler GCP image. See image.
8. Save your changes and create the instance template according to your preferences.
9. Navigate to the **Instance Groups** page and select your GCP ASG instance group.
10. On the instance group page, click **Edit**.
11. In the **Instance template & overrides** section, from the **Instance template** drop-down menu, select the new instance template. See image.
12. In the **Group size & autoscaling section**, reconfirm the minimum, maximum, and the metrics values.
13. Click **Save** to update the new template to the GCP ASG deployment.

Scale out a new instance by changing the minimum and maximum values in an instance group. The newly scaled-out instance appears with a newly selected instance template.

See image.

[Image: Verifying the resulting deployment in AWS]

[Image: Configuration changes]

[Image: The launch template using the latest version in AWS]

[Image: VMSS deployment with Terraform version 24.3.5 in Azure]

[Image: The Change image reference page in Azure]

[Image: Instance limits on the Scaling page in Azure]

[Image: Instance deployed with the latest version in Azure]

[Image: A GCP ASG deployment with production-image-cc-gcp-zs42-202601211704.]

[Image: Clicking Create similar on the Instance template page in Azure]

[Image: Selecting the marketplace Zscaler GCP image from the drop-down menu in GCP]

[Image: Selecting the new instance template from from the Instance template drop-down menu in the Instance template & overrides section in Azure]

[Image: The newly scaled-out instance appearing with a newly selected instance template in GCP]

[Image: Selecting Change image reference on the Operating system page in Azure]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-disaster-recovery","lastmod":"2026-11-17T14:44Z","nid":"1539697"} -->
## Understanding Disaster Recovery

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-disaster-recovery
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Administration > Global Profiles > Understanding Disaster Recovery
- Last modified: 2026-11-17T14:44Z
- Summary: Overview information on Disaster Recovery (DR) Gateways with respect to BCC and Global Profiles in Zscaler Admin Console.

The Disaster Recovery (DR) solution is built around two primary, independent operational pillars designed to address different disaster scenarios:

## Automated Failover (Data Plane Outages)

The following list describes the approach for automated failover.

- **Operational focus:** This automated mechanism handles situations where Zscaler's data plane nodes (the Public Service Edges carrying and inspecting traffic) become unreachable, while the control plane remains operational.
- **How it works:** The Cloud Connector constantly monitors the traffic path's health. If the primary path is declared dead, it transparently redirects the egress traffic to a preconfigured, isolated regional Business Continuity Plan (BCP) subcloud.

The following diagrams illustrate three scenarios:

- Traffic is behaving as normal. See image.
- The data plane is unreachable, so traffic falls back to the BCP Subcloud (dedicated fallback destination, available with the BCC SKU). See image.
- The BCP Subcloud is unreachable. See image.

## DNS-Triggered Disaster Recovery (Control-Plane & Regional Outages)

The following list describes the approach for recovering from control plane and regional outages.

- **Operational focus:** This administrator-controlled mechanism addresses control plane outages or macro-level disaster scenarios where the Zscaler Admin Console is unavailable, making policy-level configuration changes impossible.
- **How it works:** Rather than relying on Zscaler's cloud-side systems, the Cloud Connector continuously polls a customer-owned DNS zone. By publishing a standard DNS TXT record containing specialized key-value instructions (e.g., `v=1, k=zia, b=on`), administrators can force DR bypass or failover mode without needing access to the Zscaler Admin Console. For more information, see [About Global Profiles](https://help.zscaler.com/cloud-branch-connector/about-global-profiles).

[Image: Normal traffic behavior diagram]

[Image: BCP sublcoud fallback diagram]

[Image: BCP subcloud unreachable diagram]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-high-availability-and-failover","lastmod":"2026-12-02T07:11Z","nid":"1455436"} -->
## Understanding High Availability and Failover

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-high-availability-and-failover
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Understanding High Availability and Failover
- Last modified: 2026-12-02T07:11Z
- Summary: Information on High Availability and Failover for Zscaler Cloud Connector.

High Availability (HA) is critical to ensure continued secure access to applications for workloads routing through Zscaler Cloud Connector. The various areas to consider when deploying are, but not limited to:

- Using Cloud Connectors to the Zero Trust Exchange (ZTE) HA and failover
- Using cloud native load balancers to support horizontal scaling and failover of Cloud Connectors
- Using cloud provider best practices to ensure HA across availability zones within regions

See image.

[Image: High availability and failover flows for Cloud Connector.]

Blue arrows indicate primary, or active, Internet & SaaS tunnels. Green lines indicate secondary Internet & SaaS tunnels.

## Load Balancing

The Zscaler service integrates with the native load-balancing services offered by respective cloud providers. The load balancers conduct HTTP health probes on a defined port selected during deployment to determine the health of each Cloud Connector. Cloud Connector listens to the configured port for HTTP health probes on the `?cchealth` path from the load balancers. A healthy Cloud Connector has a 200 HTTP response code, and an unhealthy Cloud Connector has a 503 HTTP response code or no response. Health probes ensure that the Cloud Connector VM is functional and can successfully forward workload traffic to Internet & SaaS (ZIA) Public Service Edges or Private Service Edges and Private Access (ZPA) Public Service Edges or Private Service Edges.

Cloud Connectors scale horizontally and are all active, enabling organizations to add more Cloud Connectors into a group to support higher throughput per egress location. New sessions should be sent to healthy Cloud Connectors. In some cases, such as existing connections flowing through a Cloud Connector that becomes unhealthy, the sessions might temporarily fail until the flow ages or times out and the load balancer begins to send the session through a healthy Cloud Connector.

- Health Probe Intervals

Zscaler deployment templates use a recommended default configuration for health check intervals. The Microsoft Azure Load Balancer defaults to 15 seconds, and Amazon Web Services (AWS) Gateway Load Balancer defaults to 30 seconds.

The default settings are optimized to take unhealthy Cloud Connectors out of the rotation efficiently, avoiding network "bumps."

While the default deployment templates are configurable, contact Zscaler Support before changing any settings to ensure an optimal configuration is made.

## Data Plane

The data plane is used to process and forward workload traffic to Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges. The data plane is composed of outbound connections from the service interface of each Cloud Connector.

- Internet Egress (Internet & SaaS)
- Private Apps (Private Access)

By default, each Cloud Connector tenant comes with a default rule to forward internet-bound traffic to Internet & SaaS using automatically selected gateways. Similar to the control plane, the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges are selected using geolocation. It is possible to configure traffic forwarding rules to utilize specific Public Service Edges, Virtual Service Edges, or sub-clouds for various Cloud Connector groups and locations.

Workload traffic that is processed by traffic forwarding rules configured with the Internet & SaaS forwarding method uses the primary gateway as the active tunnel to the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges. The default gateway configuration will fail-close, meaning that internet-bound traffic from workloads is dropped if none of the Cloud Connectors in the same group are able to establish connectivity to any of the Internet & SaaS Service Edges. Customers can change this configuration to fail-open, allowing workloads that are accessing the internet to continue doing so. The fail-open option means the egressing traffic is flowing through Zscaler for inspection and policy control.

In the event of a failed connection, Cloud Connector marks the secondary gateway as the active tunnel and forwards workload traffic via the secondary gateway to the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges. When the primary gateway is healthy again, it is marked as active and Cloud Connector forwards new sessions to the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges via the primary gateway tunnel.

Cloud Connector monitors the gateway connections to ensure the data path exists so that traffic can be inspected at the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges. If the active tunnel forwarding workload traffic to the Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges fails, the Cloud Connector will fail over to the secondary tunnel in approximately 30 seconds.

By default, Cloud Connector automatically tries to connect to a tertiary Internet & SaaS Public Service Edge or Private Service Edge and Private Access Public Service Edge or Private Service Edge if the primary and secondary have failed. This is important to note because Cloud Connector is not limited to just the two Internet & SaaS Public Service Edges or Private Service Edges and Private Access Public Service Edges or Private Service Edges that are selected for tunneling.

To learn more about the Internet & SaaS Gateways, see [About Zscaler Internet Access Gateways](https://help.zscaler.com/cloud-branch-connector/about-zia-gateways).

Cloud Connectors that are enrolled with Private Access automatically establish a secure connection to an optimal Private Access Public Service Edge or Private Service Edge in the ZTE. This secure connection allows for the workloads accessing private applications to be securely tunneled to the Private Access Public Service Edge or Private Service Edge and allows the data path to be connected through App Connectors configured for the accessed application.

Cloud Connector, similar to Zscaler Client Connector, attempts to resolve the most optimal or nearest Private Access Public Service Edge or Private Service Edge for private application access.

## Zero Trust Exchange (ZTE)

Cloud Connector is a Zscaler purpose-built Zero Trust gateway to forward traffic to the ZTE. With over 150 global service locations, the Internet & SaaS and Private Access Public Service Edges enable deployments in almost any region with optimal connectivity.

Organizations can forward users, workload, and Internet of Things (IoT) devices to the ZTE using:

- Zscaler Client Connector
- Cloud Connector
- Branch Connector
- PAC Files (Internet & SaaS only)
- GRE Tunnels (Internet & SaaS only)
- IPSec Tunnels (Internet & SaaS only)

The ZTE HA is identical to the aforementioned forwarding methods.

## Cloud Providers

Zscaler uses the best practices for HA with cloud providers such as AWS and Azure. Regions and availability zones are HA aspects to take into consideration when deploying Cloud Connector.

- Regions
- Availability Zones

In most cases, Cloud Connector is deployed into groups or locations that serve the same internet egress. Whether centralized, using AWS Transit Gateway or Azure Virtual WAN Hub, or decentralized, where each Virtual Private Cloud (VPC) or Azure Virtual Network (VNet) has direct internet access, each region serves a number of different egress points for Cloud Connector and does not affect other regions even if there is a cloud provider outage.

Zscaler recommends deploying at least two Cloud Connectors per availability zone and across at least two availability zones. This takes into account HA without service interruption intra or inter availability zone per egress location.

Zscaler also recommends enabling AWS Gateway Load Balancer (GWLB) cross-zone load balancing for all production deployments. This setting ensures that GWLB VPC endpoints deployed across multiple availability zones can use Cloud Connector in all availability zones instead of only its own.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-namespaces","lastmod":"2026-12-02T06:06Z","nid":"1508906"} -->
## Understanding Namespaces

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-namespaces
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Administration > Cloud Connector Partner Integrations > Understanding Namespaces
- Last modified: 2026-12-02T06:06Z
- Summary: Understanding Namespaces for Amazon Web Services and Microsoft Azure Accounts

User-defined tags and cloud-provider-defined attributes in security policies enable you to apply policies based on workload identities in a dynamic and granular fashion. The Zscaler service creates a mapping between the user-defined tags or cloud-provider-generated attributes and the workload IP address. This mapping is decentralized at the Zscaler Cloud Connector level. With no overlapping Classless Inter-Domain Routing (CIDR) blocks, Cloud Connector maps the IP address to a set of tags. When there are overlapping CIDR blocks, divide the set of maps into a subset. In a subset, every CIDR block is unique to the namespace. Mapping is simple in a deployment that has no overlapping IP addresses and with all of the virtual private clouds (VPCs) in the same account. It is challenging when VPCs are spread across multiple accounts and have overlapping IP addresses.

A namespace is a set of VPC endpoints in Amazon Web Services (AWS) or a set of virtual networks (VNets) in Microsoft Azure. The VPCs or VNets in a namespace should not have overlapping IP addresses. A namespace is used as an additional data point to differentiate between identical source IP addresses when the egress traffic reaches Cloud Connector.

## Namespaces in AWS Accounts

Namespaces allow you to:

- Provide deterministic mapping between tags and source IP addresses when there are overlapping IP addresses.
- Enable the decentralized deployment and inspection in overlapping IP address environments.
- Help apply policies based on user-defined tags in an environment with overlapping IP addresses.

In decentralized deployments, you can have overlapping CIDR blocks that all route to the same Cloud Connector where you assign the IP addresses to the Cloud Connector. Namespaces provide a way to associate the tag with the IP address using a VPC endpoint.

By default, if the user-defined namespace is not detected, all workloads are part of the default namespace. If you want to group VPCs and/or accounts in a namespace, you must assign the same namespace VPC tag for each VPC. The namespace tag key is named `zs:namespace` and has a value of `<namespace_value>`, where `<namespace_value>` is a string you choose.

Namespaces influence AWS accounts by:

- Grouping accounts and/or VPCs that do not have overlapping IP addresses and can communicate to the same set of Cloud Connectors.
- Creating mapping between workload tags and IP addresses even when duplicate IP addresses are detected between accounts and/or VPCs.
- Applying security policies based on tags even when the tags are associated with overlapping IP addresses.

See image.

In the diagram, there are three AWS accounts (Acct_1, Acct_2, and Acct_3). The VPC in Acct_1 has an overlapping IP address range with the VPC in Acct_2. The VPC in Acct_3 is the security VPC that has the Cloud Connectors deployed. You want to use the user-defined tags on workloads in Acct_1 and Acct_2 in Zscaler policies. They tag the Acct_1 VPC with `zs:namespace=project-green`. The AWS admin tags the Acct_2 VPC with `zs:namespace=project-blue`. The Zscaler discovery service reads the accounts and VPC tags to create the following mapping:

| **Endpoint ID** | **Namespace** |
| --- | --- |
| vpce-111 | project-blue |
| vpce-222 | project-blue |
| vpce-333 | project-green |
| vpce-444 | project-green |

The Zscaler discovery service also fetches the IP addresses and the associated tags to create the following mapping for the same IP address present in both VPCs:

| **IP Address** | **VPC Endpoint** | **Tag Index** | **Tag List** |
| --- | --- | --- | --- |
| 172.31.0.1 | vpce-111 | 172.31.0.1+project-green | Tag-A, Tag-B |
| 172.31.0.1 | vpce-444 | 172.31.0.1+project-blue | Tag-C, Tag-D |

## Namespaces in Azure Accounts

In Azure, the discovery service does not know which VNet peers to which Cloud Connector. For example, you have an IP address that sends a list of tags to Cloud Connector. If the discovery service discovers overlapping CIDR blocks within the IP addresses, a namespace must be created. The Cloud Connector requests that specific namespace to receive tags. The Zscaler service needs to maintain separate namespaces for the same subscription, so Cloud Connectors in the same subscription have different namespaces.

Although the location of the Cloud Connector is not an issue for the policy and logs, it is a problem for assigning tags. You can use the namespace assigned to each VNet to route the message from the publish-subscribe mechanism to the correct Cloud Connector. In the diagram below, you can assign `zs:namespace` to Yellow, which applies to the three VNets on the left, and assign `zs:namespace` to Green, which applies to the three VNets on the right. If the VNets are overlapping in different subscriptions, you can create a subscription group. Each subscription group must have a different credential (app registration).

See image.

When deploying applications in Azure, you can reuse the same CIDR block in a deployment. When using VPC peering, you cannot use endpoints to separate traffic. You must duplicate the Cloud Connector group stack.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/understanding-zero-trust-sd-wan-devices","lastmod":"2026-12-15T11:46Z","nid":"1468276"} -->
## Understanding Zero Trust SD-WAN Devices

- Source: https://help.zscaler.com/zero-trust-cloud/understanding-zero-trust-sd-wan-devices
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Physical Devices > Understanding Zero Trust SD-WAN Devices
- Last modified: 2026-12-15T11:46Z
- Summary: Information on Zero Trust SD-WAN Devices for Zscaler Branch Connector.

Enabled by the Zscaler Zero Trust Exchange (ZTE), Zero Trust Software-Defined Wide Area Network (SD-WAN) Devices are hardware devices that use Zero Trust Branch Connectivity to simplify traffic forwarding to Zscaler services. The Zero Trust SD-WAN Device is deployed as a [Zscaler Branch Connector](https://help.zscaler.com/cloud-branch-connector/what-zscaler-branch-connector) virtual machine (VM). It supplies branches and service locations with fast and reliable access to the internet and private applications with a direct-to-cloud architecture.

Branch Connector eliminates the network attack surface by establishing direct branch-to-internet and branch-to-private-app connections using a full proxy architecture. It also simplifies branch communications by eliminating complex routing, virtual private networks (VPNs), and firewalls while allowing for flexible forwarding and simple policy management by using the proven Internet & SaaS (ZIA) and Private Access (ZPA) policy framework.

The Branch Connector forwards all branch communications directly to the ZTE, where you can apply [Internet & SaaS](https://help.zscaler.com/zia/policies) or [Private Access](https://help.zscaler.com/zpa/policies) policies for full security inspection and you can access identity-based control of branch and service location communications. The communications are then forwarded from the ZTE to any destination (the internet, private applications in a public cloud, on-premises service location, etc.).

You can deploy Zero Trust SD-WAN Devices in one of two modes: gateway or non-gateway (one-arm).

In gateway mode, the Zero Trust SD-WAN Device enables direct, secure access from your private network to other geographically distributed parts of your private network, cloud applications, and the internet over one or more internet service provider (ISP) connections. It can also dynamically determine the best quality link, forward specific traffic toward that link, and function as a local router. Local devices can communicate without an external router. You can also deploy the hardware device in gateway mode inside your local area network (LAN) while an existing device connects you to the internet through the wide area network (WAN).

In non-gateway (one-arm) mode, the Zero Trust SD-WAN Device does not connect directly to the internet service provider (ISP). Instead, the Zero Trust SD-WAN Device deploys in the internal network of the organization and provides access from your private network to other geographically distributed parts of your private network, cloud applications, and the internet. Non-gateway (one-arm) mode requires an external router.

## Zero Touch Provisioning

Zero Trust SD-WAN Devices are installed in your organization's on-premises locations and are loaded with the required deployment configurations using [Branch Configuration Templates](https://help.zscaler.com/cloud-branch-connector/about-branch-provisioning-template). You can stage the device configuration in the Zscaler Admin Console before a device is powered on and connected to the on-premises location. When your organization is ready for the ZTE to adopt the device, you’ll change the template status from Staged to Ready to Deploy. After an on-site technician powers up the device and provides it with network connectivity, the device software connects to the Zscaler cloud and authenticates itself. After the authentication is successful, the device is provided with its deployment configuration. This simplified method for loading the deployment configuration on on-premises devices is referred to as Zero Touch Provisioning.

To learn more, see [Deploying Zero Trust SD-WAN Devices](https://help.zscaler.com/cloud-branch-connector/deploying-zero-trust-sd-wan-devices) and [Installing Zero Trust SD-WAN Devices](https://help.zscaler.com/cloud-branch-connector/installing-zero-trust-sd-wan-devices).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/using-sublocation-scopes-group-cloud-connector-workloads-amazon-web","lastmod":"2026-11-01T23:53Z","nid":"1532858"} -->
## Using Sublocation Scopes to Group Cloud Connector Workloads in Amazon Web Services

- Source: https://help.zscaler.com/zero-trust-cloud/using-sublocation-scopes-group-cloud-connector-workloads-amazon-web
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Deployment Management for Virtual Devices > Cloud Connector Deployment Management > Cloud Connector Deployment Management for AWS > Using Sublocation Scopes to Group Cloud Connector Workloads in Amazon Web Services
- Last modified: 2026-11-01T23:53Z
- Summary: Information about how sublocation scopes can group workload traffic in Amazon Web Services (AWS).

This feature is supported in Cloud Connector deployments for locations that are automatically created when Cloud Connectors are deployed with Amazon Web Services (AWS). These locations have the Workload traffic location type.

In a Cloud Connector deployment with Amazon Web Services (AWS), the [location](https://help.zscaler.com/cloud-branch-connector/about-locations) is associated with the Virtual Private Cloud (VPC) containing the Cloud Connectors. [Sublocations](https://help.zscaler.com/zia/understanding-sublocations) are subsets of workloads within a location group, based on criteria such as scope. Sublocation scope types include VPC Endpoint, VPC, Account, and Namespace. You configure sublocations in the Zscaler Admin Console.

All scope types except VPC Endpoint require integration with [workload discovery](https://help.zscaler.com/cloud-branch-connector/configuring-workload-discovery-workloads-amazon-web-services).

Sublocation scopes allow the following:

- You can apply different Cloud Connector and Internet & SaaS (ZIA) policies to workload traffic based on VPC endpoint, VPC, account, or namespace.
- Policy lookup can distinguish between multiple workloads with the same source IP address space, even without using [namespace tags](https://help.zscaler.com/cloud-branch-connector/understanding-namespaces-amazon-web-services-and-microsoft-azure-accounts) or [workload discovery](https://help.zscaler.com/cloud-branch-connector/configuring-workload-discovery-workloads-amazon-web-services).
- Logs can indicate the correct workload when there are overlapping IP address spaces.

Authentication is not supported for the sublocations described in this article. For more information, see the Gateway Options information in [Configuring Sublocations](https://help.zscaler.com/zia/configuring-sublocations).

## Scope Types

All sublocations within a location must be configured with the same criteria: scope only, combination of scope and IP address range, or IP address range only. Combining a scope and IP address range allows you to create more granular sublocations. You can add a scope to existing sublocations that already have a defined IP address range.

- VPC Endpoint
- VPC
- Account
- Namespace

## Sublocation Traffic Mapping

- Deployment Models
- Scope Topology Diagrams
- Traffic Mapping Order

The Zscaler service first attempts to map workload traffic to a sublocation that has a defined scope. If there is no match, the Zscaler service attempts to map workload traffic to a sublocation that has only a defined IP address range. If there is still no match, workload traffic is sent to the default **other**sublocation, which the Zscaler service automatically creates when a location is added. For information about the **other**sublocation, see [Understanding Sublocations](https://help.zscaler.com/zia/understanding-sublocations).

There are three VPC endpoint deployment models:

- Distributed
- Centralized
- Combined

In a distributed VPC endpoint deployment, there is one VPC endpoint or a set of VPC endpoints for each subnet or VPC. In this model, workload traffic from each VPC or subnet is routed to Cloud Connectors through a unique VPC endpoint. Duplicate or overlapping IP address ranges within the same namespace are supported if the subnets are in separate sublocations. For examples of the distributed model, see the VPC Endpoint Scope, VPC Scope, Account Scope, and Namespace Scope topology diagrams in the next section.

In a centralized VPC endpoint deployment, all workload traffic from subnets in spoke VPCs is routed to Cloud Connectors through a shared set of VPC endpoints in a hub VPC. You can create a sublocation based on the hub VPC, but not the spoke VPCs. However, you can use both the hub VPC and a unique IP address range to create more granular sublocations. For an example of the centralized model, see the Scope and IP Address Range topology diagram in the next section.

In a combined VPC endpoint deployment, there are sets of distributed VPCs and sets of centralized VPCs. Duplicate or overlapping IP address ranges are supported across centralized and distributed VPCs and within distributed VPCs. The combined model is the most common model, especially in large deployments.

The following topology diagrams illustrate how scope criteria can group workload traffic.

- VPC Endpoint Scope
- VPC Scope
- Account Scope
- Namespace Scope
- Scope and IP Address Range

In this example, workload traffic in VPC-A is grouped into two sublocations at the VPC endpoint level. You can apply different policies to workload traffic behind VPCE 1 and VPCE 2.

The workload traffic originating from Private Subnet-1 is routed to VPCE 1. The workload traffic originating from Private Subnet-2 is routed to VPCE 2. VCPE 1 and VCPE 2 are connected via AWS Private Link to the Gateway Load Balancer (GWLB), which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic is grouped into two sublocations at the VPC endpoint level]

In this example, workload traffic is grouped into two sublocations at the VPC level. This allows duplicate IP address spaces (172.16.1.0/24 and 172.16.2.0/24) across VPCs because the VPCs are in different sublocations. You can apply different policies to workload traffic behind VPC-A and VPC-B.

The workload traffic originating from Private Subnet-1 and Private Subnet-2 in Availability Zone A is routed to VPCE 1. The workload traffic originating from Private Subnet-1 and Private Subnet-3 in Availability Zone B is routed to VPCE 2. VCPE 1 and VCPE 2 are connected via AWS Private Link to the GWLB, which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic is grouped into two sublocations at the VPC level]

In this example, workload traffic is grouped into two sublocations at the AWS account level. This allows duplicate IP address spaces (172.16.1.0/24, 172.16.2.0/24, 172.16.3.0/24, and 172.16.4.0/24) across accounts because the accounts are in different sublocations. You can apply different policies to workload traffic behind VPC-A and VPC-B (Account 1) and workload traffic behind VPC-C and VPC-D (Account 2).

The workload traffic originating from Private Subnet-1 and Private Subnet-2 in Availability Zone A is routed to VPCE 1. The workload traffic originating from Private Subnet-1 and Private Subnet-3 in Availability Zone B is routed to VPCE 2. VCPE 1 and VCPE 2 are connected via AWS Private Link to the GWLB, which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic is grouped into two sublocations at the AWS account level]

You can apply a [namespace tag](https://help.zscaler.com/cloud-branch-connector/understanding-namespaces-amazon-web-services-and-microsoft-azure-accounts) to one or more VPCs. The workload discovery service discovers the namespace tag and assigns all the workloads in those VPCs to the namespace. Use the Namespace scope to map all workload traffic behind the VPC endpoints in one or more namespaces to a sublocation.

- Namespace Scope Localized to Account Boundaries
- Namespace Scope Across Account Boundaries

In this example, workload traffic is grouped into two sublocations at the namespace level, where two namespaces are under a single account. This allows a duplicate IP address space (172.16.1.0/24) across Account 1 and Account 2, but not within an account. You can apply different policies to the workload traffic behind VPC-A, VPC-B, and VPC-C (Namespace Blue and Namespace Red) and the workload traffic behind VPC-D and VPC-E (Namespace Green).

The workload traffic originating from each private subnet is routed to a unique VPC endpoint. The VPC endpoints are connected via AWS Private Link to the GWLB, which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic is grouped into two sublocations at the namespace level, where two namespaces are under a single account]

In this example, workload traffic is grouped into two sublocations at the namespace level, where one namespace spans two accounts. This allows duplicate IP address spaces (172.16.2.0/24) within an account, because VPC-B and VPC-C are in different namespaces. You can apply different policies to the workload traffic behind VPC-A and VPC-B, and the workload traffic behind VPC-C, VPC-D, and VPC-E. The same namespace tag is assigned to the VPCs in each namespace.

The workload traffic originating from each private subnet is routed to a unique VPC endpoint. The VPC endpoints are connected via AWS Private Link to the GWLB, which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic is grouped into two sublocations at the namespace level, where one namespace spans two accounts]

You can create a sublocation using both a scope and IP address range for greater granularity. This is particularly useful in a centralized deployment model, where you cannot create a sublocation based on spoke VPCs because they do not have VPC IDs or endpoints.

In this example, Sublocation 1a has the hub VPC and 172.16.1.0/16 as criteria. Sublocation 1b has the hub VPC and 172.16.2.0/16 as criteria. Sublocation 1c has the hub VPC and 172.16.3.0/16 as criteria. You can apply different policies to workload traffic originating from each of these sublocations.

The workload traffic originating from each spoke VPC is routed to the AWS Transit Gateway, which passes traffic to and from the endpoint subnet in the hub VPC. The VPC endpoint is connected via AWS Private Link to the GWLB, which passes traffic to and from the Cloud Connectors in the security VPC.

[Image: Topology diagram showing how workload traffic grouped by VPC in one sublocation is subdivided into other sublocations based on IP address range]

Use the VPC Endpoint scope to map workloads from one or more VPC endpoints to a sublocation. This is the only scope that does not use the workload discovery service, so the **VPC Endpoint** field is not dynamically populated. You must copy and paste each VPC endpoint ID into the field. In this example from the Zscaler Admin Console, one VPC endpoint is mapped to the sublocation. Logs show the workload traffic originating from this VPC endpoint.

[Image: Internet & SaaS configuration of VPC Endpoint scope where one VPC endpoint is mapped to a sublocation" title]

Use the VPC scope to map workloads in one or more VPCs to a sublocation. This scope uses the [workload discovery service](https://help.zscaler.com/cloud-branch-connector/configuring-workload-discovery-workloads-amazon-web-services), which discovers the workloads in the selected accounts and dynamically populates the **VPC**drop-down menu. In this example from the Zscaler Admin Console, two VPCs are mapped to the sublocation. Logs show the workload traffic originating from these VPCs.

The **Account** drop-down menu is a filter for the **VPC**list, not a scope.

[Image: Internet & SaaS configuration of VPC scope where two VPCs are mapped to a sublocation]

Use the Account scope to map workloads in one or more AWS accounts to a sublocation. The **Account**drop-down menu lists the accounts you can select. This scope uses the workload discovery service, which discovers the workloads in the selected account or accounts. In this example from the Zscaler Admin Console, all VPC endpoints in this account are mapped to the sublocation. Logs shows the workload traffic originating from this account.

[Image: Internet & SaaS configuration of Account scope where one account is mapped to a sublocation]

Use the Namespace scope to map workloads in one or more [namespaces](https://help.zscaler.com/cloud-branch-connector/understanding-namespaces-amazon-web-services-and-microsoft-azure-accounts) to a sublocation. This scope uses the workload discovery service, which discovers the workloads in the selected accounts and dynamically populates the **Namespace**drop-down menu. In this example from the Zscaler Admin Console, all VPC endpoints in the selected namespace are mapped to the sublocation. Logs show the workload traffic originating from this namespace.

The **Account** drop-down menu is a filter for the **Namespace**list, not a scope.

[Image: Internet & SaaS configuration of Namespace scope where a namespace with two accounts mapped to a sublocation]

In the [Amazon VPC console](https://console.aws.amazon.com/vpc/), you must assign the same namespace tag to each VPC in a namespace.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/what-zero-trust-gateways","lastmod":"2026-11-01T23:53Z","nid":"1517756"} -->
## What Are Zero Trust Gateways?

- Source: https://help.zscaler.com/zero-trust-cloud/what-zero-trust-gateways
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zero Trust Gateway Management > What Are Zero Trust Gateways?
- Last modified: 2026-11-01T23:53Z
- Summary: Introductory information, key features, and benefits of Zero Trust Gateways accessible in the Zscaler Admin Console.

The Zscaler Zero Trust Gateway service transforms how you can secure your workloads and workload traffic deployed in public clouds. Built on the Zscaler Zero Trust Exchange (ZTE), the Zero Trust Gateway service simplifies cloud workload security for enterprises.

## Key Features and Benefits

The Zero Trust Gateway service shares [Zscaler Cloud Connector features and benefits](https://help.zscaler.com/cloud-branch-connector/what-zscaler-cloud-connector). Additionally, the following are key Zero Trust Gateway features and benefits:

- Simplifies operations to install, configure, and manage workload security as a SaaS service in Amazon Web Services (AWS) and Google Cloud Platform (GCP).
- Offers consistent and comprehensive threat and data protection with common security policies and cloud-scale TLS inspection.
- Reduces the attack surface by connecting applications instead of networks and applying least-privilege access.
- Supports cloud-to-cloud, cloud-to-data-center, and region-to-region implementations, which reduces operational costs and complexity.
- Secures workload connections to the internet or to other workloads.
- Reduces cost by allowing traffic forwarded to the Zero Trust Gateway to egress to the internet and/or Zscaler cloud from the Zscaler AWS or GCP account.
- Eliminates lateral threat movement.
- Provides Layer 4 security controls for east-west traffic, including subnet-to-subnet and virtual private cloud (VPC)-to-VPC communication in the AWS cloud. Layer 4 controls are also used to secure ingress traffic for public applications hosted in AWS, offering a unified view for flow-level visibility and control and the added flexibility of leveraging tag-based policies for Layer 4 controls.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/what-zscaler-branch-connector","lastmod":"2026-12-02T07:11Z","nid":"1420881"} -->
## What Is Zscaler Branch Connector?

- Source: https://help.zscaler.com/zero-trust-cloud/what-zscaler-branch-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > What Is Zscaler Branch Connector?
- Last modified: 2026-12-02T07:11Z
- Summary: Introductory information about Zscaler Branch Connector.

Enabled by the Zscaler Zero Trust Exchange (ZTE), Zscaler Branch Connector is a virtual machine (VM) that simplifies traffic forwarding to Zscaler services. The Zero Trust Software-Defined Wide Area Network (SD-WAN) is deployed as a Branch Connector VM. This supplies branches and service locations with fast and reliable access to the internet and private applications with a direct-to-cloud architecture. Branch Connector works similarly to [Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/what-zscaler-cloud-connector).

Branch Connector eliminates the network attack surface by establishing direct branch-to-internet and branch-to-private app connections using a full proxy architecture. It also simplifies branch communications by eliminating complex routing, virtual private networks (VPNs), and firewalls while allowing for flexible forwarding and simple policy management by using the proven Internet & SaaS (ZIA) and Private Access (ZPA) policy framework.

All branch communications forward directly to the ZTE, where [Internet & SaaS](https://help.zscaler.com/zia/policies) or [Private Access](https://help.zscaler.com/zpa/policies) policies can be applied for full security inspection and access identity-based control of branch and service location communications. The communications then forward from the ZTE to any destination (i.e., internet, private applications in a public cloud, on-premises service location, etc.).

## Key Features and Benefits

The following are some key Branch Connector features and benefits:

- **Enables Zero Trust Everywhere**: All users, devices, servers, Internet of Things (IoT), and Operational Technology (OT) have explicit access based on continuous identity and context validation.
- **Secure Connection**: Every office, service location, multi-cloud, and SaaS is secured by building a foundation for connectivity that enables east-west segmentation, preventing lateral threat movement.
- **Eliminates Attack Surfaces**: Branches and service locations connect directly to each other through the ZTE, independent of their underlying corporate network, VPN, or WAN.
- **Purpose-Built, Multi-tenant Proxy Architecture**: Holds, inspects, and enforces policy.
- **Delivers High-Performance Inspection**: Uses a single scan multi-action (SSMA) architecture for an optimal inspection.
- **Enforcement**: Finely grained forwarding policies for internet and non-internet traffic using Internet & SaaS or Private Access.
- **Standardized Policy**: Policy across branches, service locations, and multi-cloud locations is uniform. This includes policy management, traffic monitoring, and log tracking.
- **Device Classification**: Allows deeper visibility into behavior for better access control policies.
- **Predefined Template**: Allows zero touch provisioning and automated deployment.
- **Granular Forwarding Policy**: Applies to internet and private application traffic to Internet & SaaS, Private Access, or Direct (bypassing Zscaler services).
- **Service Continuity**: Ensures high availability automatic failover with N+1 redundancy.
- **Centralized Visibility and Granular Logging**: Provides device health and traffic monitoring information.
- **Identity and Application-Based Communication**: Users move from network-based VPN connectivity to zero trust security.
- **Elimination of Legacy Products**: Eliminates legacy castle-and-moat architecture without compromising security, so there is no need for legacy products (i.e., Squid proxies, NAT gateways, IPSs, etc.).
- **Scalable Connectivity**: Accessible where necessary with centralized, automated policy management to simplify branch and service location communications.

## Zero Trust SD-WAN and Branch Connector Use Cases

The Zero Trust SD-WAN and Branch Connector capabilities are as follows:

- **Direct Internet Access Enablement for Branches**: As organizations migrate apps to the cloud, on-premises networking and security model effectiveness decreases. Zero Trust SD-WAN is a purpose-built solution for branch transformation, where branches communicate with any destination independent from their underlying network.
- **Site-to-Site VPN Replacement**: Connect your branches directly to private applications without extending your WAN or relying on VPNs. Applications are hidden behind the branches and access is restricted via the ZTE to a set of named entities. Identity, context, and policy adherence are verified before access is allowed, eliminating the risk of lateral movement.
- **Shadow IoT and OT Visibility**: Undiscoverable devices create blind spots when they connect to office networks, causing vulnerability and a broader attack surface. Zero Trust SD-WAN identifies and classifies devices to give IT teams visibility into behavior for better access control policies.
- **Zero Trust for Server, IoT, and OT Connectivity**: To maximize production uptime and avoid disruptions, IoT and OT assets must be regularly accessed by employees and third-party vendors. Zero Trust SD-WAN for IoT provides remote desktop access to internal Remote Desktop Protocol (RDP) and Secure Shell (SSH) target systems without installing a client on a device.
- **Mergers and Acquisitions**: With Zero Trust SD-WAN, networks can remain separate, and branch locations can connect to private applications without disruption.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/what-zscaler-client-connector-vdi","lastmod":"2026-12-16T11:30Z","nid":"1472116"} -->
## What Is Zscaler Client Connector for VDI?

- Source: https://help.zscaler.com/zero-trust-cloud/what-zscaler-client-connector-vdi
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Client Connector for VDI Management > What Is Zscaler Client Connector for VDI?
- Last modified: 2026-12-16T11:30Z
- Summary: Information on Zscaler Client Connector for VDI, its key features, and how it works.

Zscaler Client Connector for Virtual Desktop Infrastructure (VDI) is a lightweight Windows application that runs in the user space of the VDI session host to authenticate multiple concurrent users, forward traffic to Zscaler Cloud Connector or Zscaler Branch Connector, and exchange user context within the Cloud Connector or Branch Connector. Using Zscaler Client Connector for VDI, users can get all the benefits of the Zscaler service through granular, policy-based access to internet resources from a single point.

To enable this feature, contact Zscaler Support.

Zscaler Client Connector for VDI allows you to inspect all ports and protocols for multisession, nonpersistent VDI deployments in the public cloud and on-premises data centers. Organizations can apply granular threat- and data-protection policies per individual user session, enabling those organizations to maintain common security policies across all environments.

[Image: The Zscaler Client Connector for VDI window with Connectivity, Diagnostics, and More on the left-side navigation and a table showing the Username, Service Status, Authentication Status, Server IP, Client IP, Total Bytes Sent, and Total Bytes Received.]

## Key Features and Benefits

The following are some key features and benefits of Zscaler Client Connector for VDI:

- **Authentication**: The application supports all authentication mechanisms that the Zscaler service supports.
- **Remote access**: Users can connect to Zscaler Client Connector for VDI from any location.
- **Reduced cost**: With processing established on the server, hardware requirements for end devices are significantly lower.
- **Security**: In a VDI environment, data lives on the server rather than on your end device.
- **Centralized management**: The centralized format of Zscaler Client Connector for VDI allows for easy updates or configurations for all the virtual desktops within a system.
- **Endpoint DLP support**: Users can configure Zscaler Endpoint Data Loss Prevention (DLP) with Zscaler Client Connector for VDI to protect their organization from data loss in multisession VDI environments.

Endpoint DLP support is in Limited Availability (LA). To learn more, contact Zscaler Support

## How Does Zscaler Client Connector for VDI Work?

The Zscaler Client Connector for VDI tunnels traffic through UDP encapsulation to the local Cloud Connector or Branch Connector. These tunnels carry both user session data in the payload and user context information in the UDP header. These tunnels are stateless, which ensures that they can fail over to other active appliances if a Cloud Connector or Branch Connector fails.

Enabled by the Zero Trust Exchange (ZTE), Cloud Connector and Branch Connector are virtual machines (VMs) that act as a gateway to the Zscaler cloud to simplify traffic forwarding to Zscaler services. Cloud & Branch Connectors automatically establish geographically proximate tunnels to Internet & SaaS. Cloud Connectors operate within cloud environments such as Amazon Web Services (AWS), Microsoft Azure, and the Google Cloud Platform (GCP). Branch Connectors operate within on-premises environments such as VMware ESXi or Linux KVM. The Cloud & Branch Connectors aggregate tunnels from Zscaler Client Connector for VDI in addition to encrypting and forwarding traffic to the ZTE. Zscaler Client Connector for VDI connects on TCP 443 for the control channel, UDP 7443 for the data channel to Cloud Connector, and TCP 9090 on the Cloud Connector service endpoint for policy updates.

Common services handle operations such as the Active Directory service, DHCP, DNS resolution, Network Location Awareness (NLASVC), Server Message Block (SMB) file download, Windows DNS client API, Windows Ping, Winlogon service, and traffic from a Windows service. For example, DNS queries are resolved using the DNS client service. Similarly, SMB traffic is handled by the LanmanWorkstation service, where services run under the `NT AUTHORITY\SYSTEM` user account. When the Zscaler driver intercepts the connections that these services initiate, Windows gives the Zscaler driver `NT AUTHORITY\SYSTEM` as the user ID for these services.

[Image: How Zscaler Client Connector for VDI works]

Zscaler Client Connector for VDI has multiple ways in which to establish tunnels for routing and forwarding to the Cloud Connector or Branch Connector. Its key components are:

- Point-to-Point (P2P) Tunneling Mode: The P2P Tunneling Mode is the default mode of operation for Zscaler Client Connector for VDI and Cloud & Branch Connector tunnels. With P2P, the tunnel is created with a fixed destination IP address and destination port. The source port is copied from the inner header. Use this mode if you want to have fixed IP addresses for outer header tunnels and destination IP addresses must be known. As part of the Zscaler Client Connector for VDI deployment, a Zscaler anycast Global VIP address (185.46.212.80) is used as the destination IP address for the outer header. You must configure routing so that the next hop for the Global VIP points to the Cloud Connector or Branch Connector load balancer. Additionally, when Zscaler Client Connector for VDI is enabled, enter the client IP address as the session persistence setting for the Cloud Connector load balancer in Azure. If you deploy Zscaler Client Connector for VDI with Private Access, Zscaler recommends using P2P and 2-tuple tunneling. To learn more, see [Step-by-Step Configuration Guide for Zscaler Client Connector for VDI](https://help.zscaler.com/cloud-branch-connector/step-step-configuration-guide-zscaler-vdi-agent).
- Any-to-Any (A2A) Tunneling Mode: The A2A Tunneling Mode copies the inner header of the packet to the outer encapsulated header. This mode provides better load balancing because the source IP address, destination IP address, and source port are preserved. This results in better traffic distribution across multiple Cloud & Branch Connector instances. A2A Tunneling Mode requires a default route pointing to the Cloud Connector or Branch Connector because the destination IP addresses are dynamic. A2A Tunneling Mode is not recommended and is being deprecated.
- Maximum Transmission Unit (MTU): By default, Zscaler Client Connector for VDI uses an MTU of 1,400 bytes. If any additional tunneling or encapsulation is present within your network, you might need to adjust the MTU from within the [VDI Template](https://help.zscaler.com/cloud-branch-connector/about-vdi-agent-templates).
- SSL Inspection: If you want to provide SSL Inspection, ensure that Zscaler Client Connector for VDI has automatically installed the Zscaler[Root CA certificate](https://help.zscaler.com/zia/about-root-certificates) or your organization’s Root CA certificate.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/what-zscaler-cloud-connector","lastmod":"2026-12-02T07:11Z","nid":"1420636"} -->
## What Is Zscaler Cloud Connector?

- Source: https://help.zscaler.com/zero-trust-cloud/what-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > What Is Zscaler Cloud Connector?
- Last modified: 2026-12-02T07:11Z
- Summary: Introductory information about Zscaler Cloud Connector.

Enabled by the Zero Trust Exchange (ZTE), Zscaler Cloud Connector is a virtual machine (VM) that simplifies traffic forwarding to Zscaler services. It extends the capabilities of Internet & SaaS (ZIA) and Private Access (ZPA) to cloud-native workloads, which allows enterprises to secure cloud workload communications over any network.

The ZTE enables workloads to communicate with each other and have a granular security policy applied. The communication might be from private workloads (e.g., Infrastructure as a Service (IaaS), physical service location) to public workloads (e.g., SaaS/internet), or between private workloads (e.g., IaaS to IaaS, IaaS to physical service location).

Internet & SaaS is used when a private workload is communicating to a public workload through the ZTE. Private Access is used when two private workloads are communicating with each other through the ZTE. To learn more, see the [Step-by-Step Configuration Guide for Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/step-step-configuration-guide-zscaler-cloud-connector).

## Key Features and Benefits

The following are some key Cloud Connector features and benefits:

- **Security**: Secures all inbound and outbound traffic to the internet. The security capabilities that are available through the Internet & SaaS platform for server internet access are Secure Sockets Layer (SSL), Intrusion Prevention System (IPS), Firewall, Data Loss Prevention (DLP), etc.
- **Connectivity**: Provides seamless connectivity from private or public cloud applications to the internet.
- Performance: Ensures better end-user experience and application performance by peering into relationships with SaaS providers (e.g., Microsoft Office 365, Amazon Web Services (AWS), and Microsoft Azure).
- **Reduces Cost**: Consolidates multiple products (e.g., Squid proxies, firewalls, third-party NAT appliances, URL filtering, etc.) into a single solution. Additionally, the same policy applied to user traffic can be applied across the cloud infrastructure.
- **Highly Scalable**: Eases implementation across 1,000 service accounts in public clouds and a single solution scales to connect 10K+ server environments in public clouds (AWS, Azure, etc.).
- **Ease of Deployment**: Fully orchestrated deployment for AWS and Azure using Terraform, CloudFormation, and Azure Resource Manager.
- **Real-Time Visibility**: Dashboards and Insights provide unparalleled visibility into your users and applications, and the health of your organization’s applications and servers.
- **Mergers and Acquisitions**: Securely integrates public cloud accounts/networks with the same consistent security controls and enables connectivity between merged/acquired organizations' cloud networks without having to directly connect them or worry about overlapping IP space.
- **Layer 4 Security Controls**: Cloud Connector provides Layer 4 security controls for east-west traffic, including subnet-to-subnet and virtual private cloud (VPC)-to-VPC communication across cloud providers such as AWS, Azure, and Google Cloud Platform (GCP). Layer 4 controls are also used to secure ingress traffic for public applications hosted in AWS, Azure, and GCP. This arrangement offers a unified view for flow-level visibility and control and the added flexibility of leveraging tag-based policies for Layer 4 controls.

In the realm of networking, organizations ask how to secure traffic entering the cloud, but not traffic that is within, exiting, or transitioning between clouds. As users operate between multiple service providers, this attack surface grows. Cloud Connector enables the following use cases:

- **Workloads-to-Internet Communication**: Applications might need to access an internet or SaaS destination (third-party APIs, software updates, etc.) with a scalable, reliable security solution that inspects all transactions, applying advanced threat prevention and DLP controls.
- **Workload-to-Workload Communication**: Public clouds and corporate service locations for multi-cloud or hybrid cloud connectivity deliver better security and a simplified operational model compared to traditional solutions like proxies, virtual firewalls, Intrusion Detection System (IDS), and IPS.

The following image demonstrates how Cloud Connector functions with AWS, Azure, and GCP.

[Image: The functionality of Cloud Connector with AWS, Azure, and GCP]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/what-zscaler-zero-trust-sd-wan","lastmod":"2026-12-02T07:11Z","nid":"1478621"} -->
## What Is Zscaler Zero Trust SD-WAN?

- Source: https://help.zscaler.com/zero-trust-cloud/what-zscaler-zero-trust-sd-wan
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Physical Devices > What Is Zscaler Zero Trust SD-WAN?
- Last modified: 2026-12-02T07:11Z
- Summary: Information about Zscaler Zero Trust SD-WAN

Zscaler Zero Trust SD-WAN (software-defined wide area network) provides branches, on-premises service locations, and public clouds with fast and reliable access to the internet and private applications with a direct-to-cloud architecture that features strong security and operational simplicity. The solution eliminates lateral threat movement by connecting users and IoT/OT devices to applications through the Zscaler Zero Trust Exchange (ZTE).

Zscaler Cloud and Branch Connector traffic is securely forwarded directly to the ZTE, where you can apply Internet & SaaS (ZIA) or Private Access (ZPA) policies depending on traffic destination for full security inspection and access identity-based control of cloud, branch, and service location communications.

By combining lightweight virtual machines or plug-and-play devices with the ZTE, Zero Trust SD-WAN provides secure inbound and outbound zero trust networking for sites and clouds, without overlay routing, additional firewall appliances, or policy inconsistencies. Fully integrated with the ZTE, Zero Trust SD-WAN enables robust security and simplifies branch network management.

To learn more, see [What Is Zscaler Branch Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-branch-connector), [What Is Zscaler Cloud Connector?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-cloud-connector), [What Is Zscaler Private Access?](https://help.zscaler.com/zpa/what-zscaler-private-access), [Understanding the Zscaler Cloud Architecture for Internet & SaaS](https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture), and [Understanding Zero Trust Branch Devices](https://help.zscaler.com/cloud-branch-connector/understanding-zero-trust-branch-devices).

## Key Features and Benefits

The following are some key Zero Trust SD-WAN features and benefits:

- Enables zero trust everywhere for all users, devices, servers, and IoT/OT, regardless of location or cloud.
- Improves application performance by replacing complex site-to-site VPNs with a simple direct-to-cloud architecture that improves application performance and increases productivity.
- Minimizes the internet attack surface by placing private applications behind the ZTE, where they can’t be discovered or attacked from the internet.
- Prevents lateral threat movement by connecting directly to applications, not the network.
- Enables organizations to discover and classify shadow IoT devices with automatic device classification based on traffic profiles.
- Simplifies secure access to OT resources with clientless browser-based access to SSH/RDP/VNC ports on OT assets.
- Enforces finely grained forwarding policies for internet and non-internet traffic using Internet & SaaS or Private Access.
- Introduces plug-and-play deployment with zero touch provisioning, which simplifies deployment and reduces time to integration.

## Zero Trust SD-WAN Use Cases

The following are some key Zero Trust SD-WAN use cases:

- Site-to-site VPN replacement: Connect branches directly to private applications in service locations or public clouds without extending your WAN or relying on VPNs, both of which increase a network’s attack surface. Applications are hidden from discovery behind the branches, and access is restricted via the ZTE to a set of named entities. Identity, context, and policy adherence of the specified participants are all verified before access is allowed, prohibiting lateral movement elsewhere in the network.
- Mergers and acquisitions: Merging multiple networks can be challenging and time-consuming. Problems range from overlapping IP addresses and routing issues to increased security risk from an enlarged network attack surface. With Zero Trust SD-WAN, networks can remain separate, and branch locations or clouds in one environment can quickly connect to private applications in another, without disruption.
- Direct internet access enablement for branches: On-premises networking and security models become less effective as organizations migrate their apps to the public cloud and build cloud-native apps. Zero Trust SD-WAN is a purpose-built solution for branch transformation, ushering in a new model that enables branches to communicate with any destination securely and independently from the underlying network.
- Zero Trust for server, IoT/OT connectivity: Employees and third-party vendors must regularly access IoT/OT assets to maximize production uptime and avoid disruptions from equipment and process failures. Zero Trust SD-WAN for IoT/OT and Privileged Remote Access (PRA) provide fully isolated, clientless remote desktop access to Remote Desktop Protocol (RDP) and Secure Shell (SSH) Protocol target systems—without having to install a client on devices using jump hosts and legacy VPNs.
- Shadow IoT/OT discovery and visibility: IT teams face blind spots when unsanctioned, undiscoverable devices connect to branch office networks, increasing device vulnerability, and creating a broader attack surface. The Zscaler service identifies and classifies devices to give IT teams deeper visibility into behavior for better access control policies.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zero-trust-branch-connectivity-zscaler-branch-connector","lastmod":"2026-12-02T07:11Z","nid":"1514256"} -->
## Zero Trust Branch Connectivity with Zscaler Branch Connector

- Source: https://help.zscaler.com/zero-trust-cloud/zero-trust-branch-connectivity-zscaler-branch-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Zero Trust Branch Connectivity with Zscaler Branch Connector
- Last modified: 2026-12-02T07:11Z
- Summary: The Zero Trust Branch Connectivity with Zscaler Branch Connector reference architecture guide that steers you through the architecture process, and provides technical deep dives into specific platform functionality and integrations.

The Zscaler Reference Architecture series delivers best practices based on real-world deployments. The recommendations in this series were developed by Zscaler's transformation experts from across the company. This guide will steer you through the architecture process and provide technical deep dives into specific platform functionality and integrations. The Zscaler Reference Architecture series is designed to be modular, so this guide will show you how to configure a different aspect of the platform in order to allow you meet your specific policy goals.

Zscaler Branch Connector takes a different approach to the SD-WAN model. It starts with a Zero Trust approach to the branch office, using the Secure Access Service Edge (SASE) model. Leveraging both Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA), users gain access to applications, not networks. Designed to be deployed anywhere, from small branches to large campuses and service locations, Zscaler Branch Connector simplifies connecting your devices with the Zscaler cloud, the Zero Trust Exchange (ZTE).

[Zero Trust Branch Connectivity with Zscaler Branch Connector](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-branch-connectivity-zscaler-branch-connector/Zero-Trust-Branch-Connectivity-with-Zscaler-Branch-Connector.pdf) [Download PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-branch-connectivity-zscaler-branch-connector/Zero-Trust-Branch-Connectivity-with-Zscaler-Branch-Connector.pdf)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zero-trust-sd-wan-devices-wall-and-rack-mount-instruction-manual","lastmod":"2026-12-11T13:29Z","nid":"1478656"} -->
## Zero Trust SD-WAN Devices Wall and Rack Mount Instruction Manual

- Source: https://help.zscaler.com/zero-trust-cloud/zero-trust-sd-wan-devices-wall-and-rack-mount-instruction-manual
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Branch Connector Management > Deployment Management for Physical Devices > Zero Trust SD-WAN Devices Wall and Rack Mount Instruction Manual
- Last modified: 2026-12-11T13:29Z
- Summary: Instructions for wall and rack mounting the Zero Trust SD-WAN Devices.

After you receive the Zscaler Branch Connector hardware, you can mount the [Zero Trust SD-WAN Device](https://help.zscaler.com/cloud-branch-connector/understanding-zero-trust-sd-wan-devices) in the following locations:

- The Zero Trust SD-WAN Device 400: Rack posts using the rack mount kit.
- The Zero Trust SD-WAN Device 600: Rack posts using the rack mount kit.
- The Zero Trust SD-WAN Device 800:
  - Rack posts using the rack mount kit.
  - The wall, using the wall mount kit. Only available upon request.

Mounting on a rack or wall optimizes your workspace and makes your Zero Trust SD-WAN Device more accessible for [installation](https://help.zscaler.com/cloud-branch-connector/installing-zero-trust-sd-wan-devices) and[deployment](https://help.zscaler.com/cloud-branch-connector/deploying-zero-trust-sd-wan-devices). It protects your device from any external damage and helps streamline the organization of your cables and power adapters. Additionally, rack or wall mounting helps ensure proper airflow, preventing overheating and dust accumulation caused by restricted ventilation. Proper airflow also maintains a cleaner environment, prolonging the lifespan of the device.

## Instruction Manuals

- Zero Trust SD-WAN Device 400 Instruction Manual
- Zero Trust SD-WAN Device 600 Instruction Manual
- Zero Trust SD-WAN Device 800 Instruction Manual

- Package Contents
- Rack Mount the Device

The rack mount kit contains the following items:

- 1 rack mount bracket
- 5 cable ties
- 3 A screws for attaching the bracket to the device
- 4 B screws for mounting the device on the rack

To rack mount your Zero Trust SD-WAN Device 400:

1. Place the device in the middle of the rack mounting bracket with the device's rear panel facing away from the bracket.

[Image: Placing the device in the rack mounting bracket]

1. On the back of the mount, secure the device to the rack mounting bracket with three screws.

[Image: Securing the device to the rack mount bracket using three screws]

1. Turn over the device and rack mounting bracket and place the power adapter next to the device, in the adapter holder section.
2. Secure the power adapter with two zip ties. Secure the cables with one zip tie.

[Image: Securing power adapter and cables with zip ties]

1. Attach the power adapter connector to the device's rear panel.

[Image: Attaching the power adapter connector to the device rear panel]

1. Hold the device and lift carefully to insert the device into the rack. Zscaler recommends installing a shelf in the rack to support the device. Attach the brackets to the rail rack using rack mounting screws.

[Image: Inserting the device in the rack]

- Package Contents
- Rack Mount the Device

The rack mount kit contains the following items:

- 2 rack mount brackets
- 6 A screws for attaching the brackets to the device
- 4 B screws for mounting the device on the rack

To rack mount the Zero Trust SD-WAN Device 600:

1. Align one ear bracket to the screw holes on the side panel of the device and attach the bracket using three A screws.

[Image: Attaching ear bracket to side panel of device]

1. Secure the other ear bracket to the other side of the device.

[Image: Attaching second ear bracket to side panel of device]

1. Place the adapter in the adapter holder. Then position the adapter bracket so that the holes align with the two B screws.

[Image: Placing the adapter in the adapter holder and positioning the adapter bracket]

1. Attach the adapter holder to the left side of the device and secure it with two A screws.

[Image: Attaching adapter holder to left side of device]

1. Secure the adapter's cable onto the adapter holder.

[Image: Securing the adapter cable to the adapter holder]

1. Zscaler recommends installing a shelf in the rack to support the device. Attach the brackets to the rail rack using rack mounting screws. Hold the device and lift carefully to insert the device into the rack.

[Image: Installing the device to the rack]

- Package Contents
- Wall Mount the Device
- Rack Mount the Device

The wall mount kit contains the following items:

- 2 wall mount brackets
- 4 white wall plugs
- 4 A screws for attaching the brackets to the device
- 4 B screws for mounting the device on the rack

The wall mount kit is available only by request.

The rack mount kit contains the following items:

- 2 rack mount brackets
- 6 A screws for attaching the brackets to the device
- 4 B screws for mounting the device on the rack

To wall mount the Zero Trust SD-WAN Device 800:

1. Turn the device over and attach the wall brackets onto the bottom side of the device. Secure with the four provided screws.

[Image: Attaching wall brackets to the device.]

1. On the wall, measure the exact place where you want to mount the device. Drill four holes that align with the four mounting holes on the brackets.

[Image: Drilling four holes aligned with the four mounting brackets]

1. Insert the four white wall plugs into the holes you drilled into the wall.
2. Insert the long screws into the wall plugs.

[Image: Inserting long screws into wall plugs]

1. Align the four screw holes on the device's wall brackets with the four long screws installed on the wall.

[Image: Aligning four screw holes with four long screws on wall]

1. Secure the four screws in the bracket holes and push the device downward to lock the screws into position.

[Image: Locking four bracket screws into position]

To rack mount the Zero Trust SD-WAN Device 800:

1. Align one ear bracket to the screw holes on the side panel of the device and secure the bracket using three A screws.

[Image: Securing ear bracket to the side panel of the device]

1. Secure the other ear bracket to the other side of the device.

[Image: Securing second ear bracket to the other side of device]

1. Place the adapter in the adapter holder. Then position the adapter bracket so that the holes align with the two B screws.

[Image: Positioning adapter and adapter holder]

1. Attach the adapter holder to the side of the device and secure it with two A screws.

[Image: Attaching adapter holder to device]

1. Secure the adapter's cable onto the adapter holder.

[Image: Securing adapter cable to adapter holder]

1. Hold the device and lift carefully to insert the device into the rack. Zscaler recommends installing a shelf in the rack to support the device. Attach the brackets to the rail rack using rack mounting screws.

[Image: Installing the device on the rack]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zero-trust-security-aws-workloads-zscaler-cloud-connector","lastmod":"2026-11-01T23:53Z","nid":"1420871"} -->
## Zero Trust Security for AWS Workloads with Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/zero-trust-security-aws-workloads-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Reference Architecture > Zero Trust Security for AWS Workloads with Zscaler Cloud Connector
- Last modified: 2026-11-01T23:53Z
- Summary: The Zero Trust Security for Amazon Web Services (AWS) Workloads with Zscaler Cloud Connector reference architecture guide that steers you through the architecture process, and provides technical deep dives into specific platform functionality and integrations.

The Zscaler Reference Architecture series delivers best practices based on real-world deployments. The recommendations in this series were developed by Zscaler's transformation experts from across the company. This guide will steer you through the architecture process and provide technical deep dives into specific platform functionality and integrations. The Zscaler Reference Architecture series is designed to be modular, so this guide will show you how to configure a different aspect of the platform in order to allow you meet your specific policy goals.

Zscaler Cloud Connector ensures that cloud workloads adhere to organizational security policy when accessing both public and private endpoints. This is achieved by intelligently forwarding traffic to the Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA) platforms. Cloud Connector also enables multi-cloud connectivity and enforces a security policy for cloud-to-cloud traffic. Cloud Connector is delivered in several form factors. It is available as a virtual appliance in both Amazon Web Services (AWS) and Microsoft Azure, as well as VMs for on-premises deployment. This guide walks you through the AWS deployment. To learn more about the Azure deployment, see [Zero Trust Security for Azure Workloads with Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/zero-trust-security-azure-workloads-zscaler-cloud-connector).

[Download English PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-aws-workloads-zscaler-cloud-connector/zero-trust-security-for-aws-workloads-with-zscaler-cloud-connector.pdf)

[Download Japanese PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-aws-workloads-zscaler-cloud-connector/Zero-Trust-Security-AWS-Zscaler-v20230724_ja-JP.pdf)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zero-trust-security-azure-workloads-zscaler-cloud-connector","lastmod":"2026-11-01T23:53Z","nid":"1420866"} -->
## Zero Trust Security for Azure Workloads with Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/zero-trust-security-azure-workloads-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Cloud Connector Management > Reference Architecture > Zero Trust Security for Azure Workloads with Zscaler Cloud Connector
- Last modified: 2026-11-01T23:53Z
- Summary: The Zero Trust Security for Azure Workloads with Zscaler Cloud Connector reference architecture guide that steers you through the architecture process, and provides technical deep dives into specific platform functionality and integrations.

The Zscaler Reference Architecture series delivers best practices based on real-world deployments. The recommendations in this series were developed by Zscaler's transformation experts from across the company. This guide will steer you through the architecture process and provide technical deep dives into specific platform functionality and integrations. The Zscaler Reference Architecture series is designed to be modular, so this guide will show you how to configure a different aspect of the platform in order to allow you meet your specific policy goals.

Zscaler Cloud Connector ensures that cloud workloads adhere to organizational security policy when accessing both public and private endpoints. This is achieved by intelligently forwarding traffic to the Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA) platforms. Cloud Connector also enables multi-cloud connectivity and enforces a security policy for cloud-to-cloud traffic. Cloud Connector is delivered in several form factors. It is available as a virtual appliance in both Amazon Web Services (AWS) and Microsoft Azure, as well as VMs for on-premises deployment. This guide walks you through the Azure deployment. To learn more about the AWS deployment, see [Zero Trust Security for AWS Workloads with Zscaler Cloud Connector](https://help.zscaler.com/cloud-branch-connector/zero-trust-security-aws-workloads-zscaler-cloud-connector).

[Download English PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-azure-workloads-zscaler-cloud-connector/Zero-Trust-Security-for-Azure-Workloads-with-Zscaler-Cloud-Connector.pdf)

[Download Japanese PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-azure-workloads-zscaler-cloud-connector/Zero-Trust-Security-Azure-Zscaler-v20230715_ja-JP.pdf)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zero-trust-security-gcp-workloads-zscaler-cloud-connector","lastmod":"2026-11-01T23:53Z","nid":"1474436"} -->
## Zero Trust Security for GCP Workloads with Zscaler Cloud Connector

- Source: https://help.zscaler.com/zero-trust-cloud/zero-trust-security-gcp-workloads-zscaler-cloud-connector
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Reference Architecture > Zero Trust Security for GCP Workloads with Zscaler Cloud Connector
- Last modified: 2026-11-01T23:53Z
- Summary: The Zero Trust Security for Google Cloud Platform (GCP) Workloads with Zscaler Cloud Connector reference architecture guide that steers you through the architecture process, and provides technical deep dives into specific platform functionality and integrations.

The Zscaler Reference Architecture series delivers best practices based on real-world deployments. The recommendations in this series were developed by Zscaler's transformation experts from across the company. This guide will steer you through the architecture process and provide technical deep dives into specific platform functionality and integrations. The Zscaler Reference Architecture series is designed to be modular, so this guide will show you how to configure a different aspect of the platform in order to allow you meet your specific policy goals.

Zscaler Cloud Connector ensures that cloud workloads adhere to organizational security policy when accessing both public and private endpoints. This is achieved by intelligently forwarding traffic to the Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA) platforms. Cloud Connector also enables multi-cloud connectivity and enforces a security policy for cloud-to-cloud traffic. This guide walks you through the Google Cloud Platform (GCP) deployment.

[Zero Trust Security for GCP Workloads with Zscaler Cloud Connector](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-gcp-workloads-zscaler-cloud-connector/Zero-Trust-Security-for-GCP-Workloads-with-Zscaler-Cloud-Connector.pdf) [Download PDF](https://help.zscaler.com/downloads/cloud-branch-connector/reference-architecture/zero-trust-security-gcp-workloads-zscaler-cloud-connector/Zero-Trust-Security-for-GCP-Workloads-with-Zscaler-Cloud-Connector.pdf)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zscaler-client-connector-vdi-processes-allowlist","lastmod":"2026-11-01T23:53Z","nid":"1516321"} -->
## Zscaler Client Connector for VDI Processes to Allowlist

- Source: https://help.zscaler.com/zero-trust-cloud/zscaler-client-connector-vdi-processes-allowlist
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Zscaler Client Connector for VDI Management > Zscaler Client Connector for VDI Processes to Allowlist
- Last modified: 2026-11-01T23:53Z
- Summary: Information on Zscaler Client Connector for VDI binaries and processes that the users' devices should allowlist.

Zscaler recommends that you allowlist Zscaler Client Connector for VDI processes that permit Virtual Desktop Infrastructure (VDI) binaries and processes. You can only allowlist in Windows. To learn more about Zscaler Client Connector for VDI, see [What Is Zscaler Client Connector for VDI?](https://help.zscaler.com/cloud-branch-connector/what-zscaler-client-connector-vdi)

## Allowlist Processes

The file paths to allowlist for Zscaler Client Connector for VDI are:

- `%ProgramFiles%\ZCCVDI\ZCCVDIHelper.exe`
- `%ProgramFiles%\ZCCVDI\ZCCVDIService.exe`
- `%ProgramFiles%\ZCCVDI\ZCCVDIUI\ZCCVDIUI.exe`
- `%ProgramFiles%\ZCCVDI\ThirdParty\WebView2\MicrosoftEdgeWebview2Setup.exe`
- `%ProgramData%\ZCCVDI`

## Bypasses for Firewall

If you have a firewall managed by group policy object (GPO), you can configure firewall rules on your endpoint protection product for `ZCCVDI.exe` processes for all ports, protocols, network interfaces, and network addresses (e.g., `0.0.0.0/0`).

- `ZCCVDIUI.exe: Outbound`
- `ZCCVDIService.exe: Outbound`

## Processes Usage

The following list describes what each process is used for:

- **ZCCVDIHelper**: An internal process used by other Zscaler Client Connector for VDI processes.
- **ZCCVDIUI**: The user interface of the application.
- **ZCCVDIService**: The main service that manages all other internal services.
- **ProgramData\ZCCVDI**: The directory that stores logs and configuration for Zscaler Client Connector for VDI.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2024","lastmod":"2026-11-01T23:53Z","nid":"1478781"} -->
## Zscaler Client Connector for VDI Release Summary (2024)

- Source: https://help.zscaler.com/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2024
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zscaler Client Connector for VDI Release Notes > Zscaler Client Connector for VDI Release Summary (2024)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Client Connector for VDI release summary for updates deployed, per OS and version, in 2024 on Zscaler Cloud & Branch Connector.

This article provides a summary of all new features and enhancements released per operating system (OS) for the Zscaler Client Connector for VDI on Zscaler Cloud & Branch Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2025","lastmod":"2026-11-01T23:53Z","nid":"1516236"} -->
## Zscaler Client Connector for VDI Release Summary (2025)

- Source: https://help.zscaler.com/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2025
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zscaler Client Connector for VDI Release Notes > Zscaler Client Connector for VDI Release Summary (2025)
- Last modified: 2026-11-01T23:53Z
- Summary: Zscaler Client Connector for VDI release summary for updates deployed, per OS and version, in 2025 on Zscaler Cloud & Branch Connector.

This article provides a summary of all new features and enhancements released per operating system (OS) for the Zscaler Client Connector for VDI on Zscaler Cloud & Branch Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2026","lastmod":"2026-12-09T10:19Z","nid":"1534300"} -->
## Zscaler Client Connector for VDI Release Summary (2026)

- Source: https://help.zscaler.com/zero-trust-cloud/zscaler-client-connector-vdi-release-summary-2026
- Product: Zero Trust Cloud
- Path: Zero Trust Cloud Help > Release Notes > Zscaler Client Connector for VDI Release Notes > Zscaler Client Connector for VDI Release Summary (2026)
- Last modified: 2026-12-09T10:19Z
- Summary: Zscaler Client Connector for VDI release summary for updates deployed, per OS and version, in 2026 on Zscaler Cloud & Branch Connector.

This article provides a summary of all new features and enhancements released per operating system (OS) for the Zscaler Client Connector for VDI on Zscaler Cloud & Branch Connector.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/about-network-events","lastmod":"2026-10-21T21:06Z","nid":"1518096"} -->
## About Network Events

- Source: https://help.zscaler.com/zscaler-cellular/about-network-events
- Product: Cellular
- Path: Cellular Help > Network Events and Logins Monitoring > About Network Events
- Last modified: 2026-10-21T21:06Z
- Summary: Information on the Network Events page.

The Network Events page offers a centralized interface for monitoring and analyzing network activity across all Zscaler SIMs provisioned to your organization. It provides detailed insights into network events and authorization events for each SIM. This comprehensive logging enables you to troubleshoot efficiently and ensure seamless connectivity.

The Network Events page provides the following benefits and enables you to:

- Track SIM transitions between online and offline states to ensure consistent network availability and performance.
- Access detailed logs of authorization events and connectivity changes to quickly identify and resolve issues.
- Gain centralized insights into network activity across all provisioned SIMs, improving oversight and management efficiency.

## About the Network Events Page

On the Network Events page (Infrastructure > Cellular> Network Events), you can do the following:

1. Apply time filters to view log entries specific to that period.
2. Refresh the page to fetch and show the latest data. This action does not remove the applied filters.
3. [Add or remove columns from the table.](https://help.zscaler.com/unified/using-tables#hide)
4. Show or hide filtering options.
5. [Filter network events based on different parameters](https://help.zscaler.com/unified/using-tables).
6. View a list of records of network events for all SIMs provisioned to your organization. For each record, you can see:
  - **ICCID**: The Integrated Circuit Card Identifier is a globally unique identifier assigned to each SIM card. It is used to track and manage the SIM within the network infrastructure. Click to view [detailed information](https://help.zscaler.com/zscaler-cellular/viewing-network-event-details) for each network event.
  - **Recorded at**: The date and time when the network event occurred.
  - **EID**: The Embedded Identity Document is a unique identifier for eSIMs. This is shown only if eSIMs are listed.
  - **IMSI**: The International Mobile Subscriber Identity is a unique number assigned to each mobile subscriber. It is used to identify the user on the mobile network.
  - **Country**: The geographical location (country) where the event was recorded.
  - **Operator**: The network operator handling the connectivity.
  - **Category**: The type of event (session start, session end, online/offline status, or authorization).
  - **Event Status**: The status of the network event.
  - **Event Sub Status**: The additional status details of the network event.
7. Limit the number of records displayed per page. You can choose to display 10, 25, 50, or 100 records per page.
8. Go to a specific page using the page number or move to the next or previous page.

[Image: A table with columns for Date, ICCID, EID, etc. along with annotations for highlighting available options]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/about-sim-location-groups","lastmod":"2026-10-27T09:16Z","nid":"1534048"} -->
## About SIM Location Groups

- Source: https://help.zscaler.com/zscaler-cellular/about-sim-location-groups
- Product: Cellular
- Path: Cellular Help > Anomaly Detection > About SIM Location Groups
- Last modified: 2026-10-27T09:16Z
- Summary: Explaining the Zscaler Cellular Anomaly detection SIM Location Groups.

SIM Location Groups help you to manage and monitor SIM-enabled devices based on their geographic zone. You can enforce geofencing policies and detect anomalies in device movement. You can create groups based on the number of devices that need to be tracked within a specific geographic zone.

SIM Location Groups provide the following benefits and enable you to:

- Define geographic zones that can be linked to SIM-enabled IoT devices.
- Use in anomaly detection policies to monitor device movement and detect deviations from assigned zones.
- Define geographical areas and set device limits per group.
- Identify unauthorized activity, enforce security controls, and maintain compliance.

## About the SIM Location Groups Page

On the SIM Location Groups page (Infrastructure > Cellular> SIM Location Groups), you can do the following:

1. Search for SIM location group by name.
2. [Add a new group](https://help.zscaler.com/zscaler-cellular/adding-sim-location-group).
3. Refresh the page to fetch and show the latest data. This action does not remove the applied filters.
4. Add or remove columns from the table.
5. View the group details. For each group, you can see:
  - **Group Name**: Name of the SIM Location Group. Click to view: See image.
    - Tracking details
    - Assigned Policies
  - **Tracked Devices:**Number of SIM devices being tracked within the group.
  - **Action:**Option to delete a SIM Location Group.

[Image: View SIM Location Groups page]

- A map view showing the geofencing area along with distance radius in kilometers and miles.
- The tracking status of devices, which is defined relative to a boundary:
  - Inside & Tracked: SIMs are located within the area and actively monitored.
  - Inside & Untracked: SIMs are present but not tracked.
  - Outside & Tracked: SIMs are outside the area yet still under active monitoring.

The policy assigned to the group, including anomaly name, type, enabled status, and current running status.

[Image: View Group details]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/about-sims","lastmod":"2026-10-30T11:01Z","nid":"1519081"} -->
## About SIMs

- Source: https://help.zscaler.com/zscaler-cellular/about-sims
- Product: Cellular
- Path: Cellular Help > SIMs > About SIMs
- Last modified: 2026-10-30T11:01Z
- Summary: Information about the SIMs page in the Zscaler Cellular Edge Admin Portal.

A Zscaler SIM—both physical SIMs and eSIMs—serves as the gateway for a cellular-connected device to access the Zero Trust Exchange (ZTE). It is a data-only SIM that integrates directly with the ZTE, providing seamless security for IoT devices such as vending machines, EV chargers, machinery, and tablets/kiosks where agent-based solutions are not feasible. You can view details and statuses, and manage Zscaler SIMs provisioned to your organization, in the Zscaler Admin Console.

Zscaler SIMs provide the following benefits and enable you to:

- View critical information for each device, such as ICCID, IMEI, IP address, and data usage, and track its status and connectivity.
- Identify high-usage or offline devices. Use this information to address issues proactively and ensure seamless connectivity or update the SIM status.

## About the SIMs Page

On the SIMs page (Infrastructure > Cellular > SIMs), you can do the following:

1. View the total data usage across all SIMs in the current view. If filters are applied, the Total Usage field shows only the data across the SIMs that match the applied filters.
2. Update the [SIM Status](https://help.zscaler.com/zscaler-cellular/changing-status-zscaler-sims) or [IMEI](https://help.zscaler.com/zscaler-cellular/changing-imei-association-zscaler-sims) for multiple SIMs. This option is displayed only when a SIM is selected.
3. Download the SIM details as a CSV file for the current view. If filters are applied, the CSV file contains the SIM details shown for the selected filters.
4. Refresh the page to fetch and show the latest data. This action does not remove the applied filters.
5. [Add or remove columns from the table](https://help.zscaler.com/unified/using-tables#hide).
6. Show or hide filtering options.
7. [Filter the SIMs page based on different parameters](https://help.zscaler.com/unified/using-tables).
8. View the list of all Zscaler SIMs provisioned for your organization. For each SIM, you can see:
  - **ICCID**: The Integrated Circuit Card Identifier is a globally unique identifier assigned to each SIM. It is used to track and manage the SIM within the network infrastructure.
  - **EID**: The Embedded Identity Document for the eSIM.
  - **IMEI**:The International Mobile Equipment Identity is a unique identifier for the mobile device associated with the SIM, used to identify and manage the devices in the network.
  - **IMSI**: The International Mobile Subscriber Identity is a unique number assigned to each mobile subscriber, to identify the user on the mobile network.
  - **MSISDN**: The Mobile Station International Subscriber Directory Number is the associated mobile number of the SIM, if applicable.
  - **IP Address**: The IP address assigned to the device using the SIM, allowing it to connect and communicate over the internet.
  - **Form Factor**: The type of SIM, indicating whether it is a physical SIM or an eSIM.
  - **Device Manufacturer**: The name of the company that produces the device associated with the SIM.
  - **Device Model**: The full official identifier of the type of device associated with the SIM.
  - **Device Type**: The category of the device associated with the SIM (e.g., router, modem, and IoT gateway).
  - **Operating System**: The operating system running on the device associated with the SIM.
  - **Usage**: The amount of data consumed during the session (the duration between the start of the network connection and its termination), displayed in MB or GB.
  - **Status**: The operational state of the SIM, either **Active**(available for use) or **Inactive**(not in use).
  - **Country**: The country where the SIM is located.
  - **Tags**: The tags associated with the SIM. You can click a specific tag to filter the SIMs page and display only the SIMs that have the tag associated with them.
  - **Connection**: The connectivity state of the SIM.
    - **Online**:The SIM isconnected to the network.
    - **Offline**: The SIM is disconnected from the network.
    - **Inventory**: The SIM is ready for assignment, or if already assigned, awaiting profile registration on a device. This option applies only to eSIMs. If an eSIM was originally assigned to a user and then released back to the inventory, the connection state might not be updated on the SIMs page. You can refresh the connection state by viewing the eSIM details.
9. [View detailed information for each SIM](https://help.zscaler.com/zscaler-cellular/viewing-sim-details).
10. [Edit status](https://help.zscaler.com/zscaler-cellular/changing-status-zscaler-sims), [update the IMEI](https://help.zscaler.com/zscaler-cellular/changing-imei-association-zscaler-sims), or [update tags](https://help.zscaler.com/zscaler-cellular/managing-tags-zscaler-sims) for a particular SIM.
11. Limit the number of records displayed per page. You can choose to display 10, 25, 50, or 100 entries per page.
12. Go to a specific page or move to the next or previous page.

[Image: SIMs page with annotations showing various options]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/about-zscaler-cellular-audit-logs","lastmod":"2026-11-07T06:06Z","nid":"1539636"} -->
## About Zscaler Cellular Audit Logs

- Source: https://help.zscaler.com/zscaler-cellular/about-zscaler-cellular-audit-logs
- Product: Cellular
- Path: Cellular Help > Audit Logs > About Zscaler Cellular Audit Logs
- Last modified: 2026-11-07T06:06Z
- Summary: Information regarding Audit Logs for Zscaler Cellular.

Zscaler Cellular audit logs allow you to view a record of all administrative actions performed in the Zscaler Cellular configurations. It helps track configuration changes, identify who performed an action, and understand when the action occurred.

Zscaler Cellular audit logs provide the following benefits and enable you to:

- Gain visibility into all administrative actions performed in the Zscaler Cellular environment
- Track who performed an action and when it occurred
- Quickly identify and troubleshoot configuration changes
- Maintain an auditable record of system activity
- Filter and analyze logs to investigate specific events efficiently

## About the Zscaler Cellular Audit Logs Page

On the Zscaler Cellular Audit Logs page (Data Explorer > Audit Logs > Cellular), you can do the following:

1. Apply time filters to view log entries specific to that period.
2. Refresh the table data.
3. Add or remove columns from the table.
4. Show or hide filtering options.
5. [Apply filters based on specific parameters](https://help.zscaler.com/unified/using-tables). For each parameter, you can specify a value to filter the table data.
6. View audit log entries based on the applied filters. For each log entry, you can view:
  - **Timestamp**: The date and time when the action occurred.
  - **Principal ID**: The user or system that performed the action.
  - **Action**: The type of operation performed, such as Create or Update.
  - **Resource Type**: The type of resource affected (for example, Tag, SIM to Tag Mapping, or Anomaly Policy).
  - **Resource Name**: The name of the affected resource.
  - **Resource ID**: The unique identifier of the resource.
  - **View Changes**: View details of the configuration changes. See image.
7. Limit the number of records displayed per page. You can choose to display 10, 25, 50, or 100 entries per page.
8. Go to a specific page or move to the next or previous page.

[Image: The Zscaler Cellular Audit Logs page]

[Image: Viewing audit log changes]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/adding-sim-location-group","lastmod":"2026-10-27T09:16Z","nid":"1534049"} -->
## Adding a SIM Location Group

- Source: https://help.zscaler.com/zscaler-cellular/adding-sim-location-group
- Product: Cellular
- Path: Cellular Help > Anomaly Detection > Adding a SIM Location Group
- Last modified: 2026-10-27T09:16Z
- Summary: Explaining how to add a SIM Location Group.

For Zscaler Cellular anomaly detection, creating a [SIM Location Group](https://help.zscaler.com/zscaler-cellular/about-sim-location-groups) serves as the initial step in enabling anomaly detection. Within each group, you can define the geofencing area and specify the number of tracked devices according to your requirements. After the group is created, it can be added to a policy. When the policy is enabled, the system monitors the movement of tracked devices and raises a violation if any device crosses the defined geofence area.

To learn more, see [Understanding Anomaly Detection](https://help.zscaler.com/zscaler-cellular/understanding-anomaly-detection).

## Adding a SIM Location Group

To add a SIM Location Group:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**>**SIM Location Groups**.
2. Click **Add New**.
3. In the **Add SIM Location Group**drawer: See image.
  1. **ICCID**: From the drop-down menu, select the Integrated Circuit Card Identifier (ICCID) associated with a SIM card you want to add to the Location Group.
  2. **Tags**: From the drop-down menu, select a predefined tag. Tags are labels assigned to a SIM or group of SIMs to facilitate identification and filtering. ICCID and tags are optional. Use them if you need to include specific devices and already have their details.
  3. Create a geographical zone on the map using the mouse cursor. To reset the map to the default global view, click **Reset View**.
  4. **Group Name:** Enter a name for the group.
4. Click **Add Group.** The group is created and displayed on the [SIM Location Groups](https://help.zscaler.com/zscaler-cellular/about-sim-location-groups) page.

[Image: Adding a SIM Location Group]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/changing-imei-association-zscaler-sims","lastmod":"2026-11-03T20:06Z","nid":"1524936"} -->
## Changing the IMEI Association for Zscaler SIMs

- Source: https://help.zscaler.com/zscaler-cellular/changing-imei-association-zscaler-sims
- Product: Cellular
- Path: Cellular Help > SIMs > Changing the IMEI Association for Zscaler SIMs
- Last modified: 2026-11-03T20:06Z
- Summary: How to update the IMEI associated with a Zscaler SIM.

You can modify the IMEI associated with a Zscaler SIM provisioned to your organization from the SIMs page.

To change the IMEI association for a Zscaler SIM:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **SIMs**. The **SIMs**page appears.
2. On the **SIMs**page, you can:
  - Modify the IMEI association for a single SIM
  - Modify the IMEI association for multiple SIMs

1. Locate the SIM card for which you want to change the IMEI association.
2. In the **Manage**column, click the **Lock**icon. See image. Alternatively, you can go to the SIM Details page by clicking the **ICCID**link and select the **Update IMEI Lock/Unlock**option from the **Update**drop-down menu in the top-right corner. See image. The **Update IMEI Lock/Unlock**drawer appears.
3. In the **Update IMEI Lock/Unlock**drawer: See image.
  - If you want to create a new IMEI association or update an existing association, enter the new IMEI values separated by commas in the **IMEI Lock Value (comma separated)** field. You can lock a SIM card to a particular IMEI. To do this, enable **Lock**while creating or updating an IMEI association.; Updating the lock status without changing the IMEI value is allowed for existing associations.
  - If you want to unlock an IMEI from a SIM card, disable **Lock**.
4. Click **Save**. The IMEI association for the SIM card is updated. The lock is not immediate. After initiation, the SIM enters a pending lock state and might take approximately 15 to 30 minutes to transition into the locked state.

1. Locate and select the SIM cards whose IMEI associations you want to change.
2. Click **Update**and select **Update IMEI Lock/Unlock**. See image. The **Update IMEI Lock/Unlock**drawer appears.
3. In the **Update IMEI Lock/Unlock**drawer: See image.
  - If you want to create new IMEI associations or update existing associations, enter the new IMEI values separated by commas in the **IMEI Lock Value (comma separated)** field. You can lock a SIM card to a particular IMEI. To do this, enable **Lock**while creating or updating IMEI associations.; Updating the lock status without changing the IMEI value is allowed for existing associations.
  - If you want to unlock IMEIs from SIM cards, disable **Lock**.
4. Click **Save**. The IMEI associations for the selected SIM cards are updated. The lock is not immediate. After initiation, the SIM enters a pending lock state and might take approximately 15 to 30 minutes to transition into the locked state.

[Image: Option to update IMEI for a SIM card highlighted]

[Image: The SIM Details page, showing widgets for basic information, current data usage, and a usage graph. The Update drop-down menu shows options for Update Status, Update IMEI, and Update Tags. The Update IMEI option is highlighted.]

[Image: Updating IMEI for a single SIM]

[Image: Option to update IMEI from the Update drop-down menu when multiple SIM cards are selected]

[Image: Updating IMEI for multiple SIMs]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/changing-status-zscaler-sims","lastmod":"2026-10-30T11:01Z","nid":"1519086"} -->
## Changing the Status of Zscaler SIMs

- Source: https://help.zscaler.com/zscaler-cellular/changing-status-zscaler-sims
- Product: Cellular
- Path: Cellular Help > SIMs > Changing the Status of Zscaler SIMs
- Last modified: 2026-10-30T11:01Z
- Summary: How to modify the status of Zscaler SIMs.

You can modify the status of the Zscaler SIMs—both physical SIMs and eSIMs—provisioned to your organization from the SIMs page.

To change the status of Zscaler SIMs:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **SIMs**. The **SIMs**page appears.
2. On the **SIMs**page, you can:
  - Modify the status of a single SIM
  - Modify the status of multiple SIMs

1. Locate and select the SIM card whose status you want to modify.
2. In the **Manage**column, click the **Edit**icon. See image. Alternatively, you can go to the **SIM** **Details**page by clicking the **ICCID**link and select **Update Status**from the **Update**drop-down menu in the top-right corner. See image. The **Update Status** window appears.
3. In the **Update Status** window: The SIMs are activated or deactivated based on your selection.
  1. Select the **Active**or **Inactive**status to either activate or inactivate the SIM. See image.
  2. Click **Save**.

1. Locate and select the SIM cards whose status you want to modify. See image. The SIM cards you select must be of the same status.
2. Click **Update**and select **Update Status**. See image. The **Update Status** window appears.
3. In the **Update Status** window: The SIMs are activated or deactivated based on your selection.
  1. Select the **Active**or **Inactive**status to either activate or inactivate the SIM. See image.
  2. Click **Save**.

[Image: A table with columns for ICCID, IMEI, IMSI, etc. with the Edit icon highlighted]

[Image: The SIM Details page, with the Update drop-down menu showing the Update Status option]

[Image: Radio buttons for Active and Inactive statuses, with Save and Cancel buttons below]

[Image: Selecting multiple SIMs on the SIMs page]

[Image: Choosing the option to update SIM status from the Update drop-down menu when multiple SIM cards are selected]

[Image: Updating status for multiple SIMs]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/configuring-and-updating-credentials-cellular-edge-deployment","lastmod":"2026-10-21T21:06Z","nid":"1519071"} -->
## Configuring and Updating Credentials for Zscaler Cellular Service Deployment

- Source: https://help.zscaler.com/zscaler-cellular/configuring-and-updating-credentials-cellular-edge-deployment
- Product: Cellular
- Path: Cellular Help > Dashboard, Deployment, and Configuration > Configuring and Updating Credentials for Zscaler Cellular Service Deployment
- Last modified: 2026-10-21T21:06Z
- Summary: How to configure or update Cloud & Branch Connector credentials to deploy Cellular Service.

Zscaler requires your organization's Cloud & Branch Connector credentials to initiate deployment of Zscaler Cellular Service across regions. You must set up Cloud & Branch Connector credentials to allow Zscaler to deploy Cellular Services.

To configure Cloud & Branch Connector credentials:

If you change the super admin credentials of the Cloud & Branch Connector Admin Portal, then you must update the credentials on the Configuration page in the Zscaler Admin Console. Failure to update credentials in the Zscaler Admin Console can lead to service disruption, affecting connectivity of your cellular devices that use Zscaler SIMs.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Administration**> **API**>**Cloud & Branch Connector API**. See image.
2. Copy the API Key and save it for future use.
3. Go to **Infrastructure**> **Cellular**> **Configuration**.
4. On the **Configuration**page: See image.
  1. **Branch Connector Username**: Enter the username of the super admin for the Cloud & Branch Connector Admin Portal.
  2. **Branch Connector Password**: Enter the password of the super admin for the Cloud & Branch Connector Admin Portal.
  3. **Branch Connector API Key**: Enter the API key copied in the previous step.
5. Click **Save**.

[Image: Obtaining Cloud & Branch Connector API key from the  Zscaler Admin Console]

[Image: Updating the Branch Connector credentials]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/configuring-geofence-anomaly-detection-policies","lastmod":"2026-10-27T09:15Z","nid":"1534050"} -->
## Configuring Geofence Anomaly Detection Policies

- Source: https://help.zscaler.com/zscaler-cellular/configuring-geofence-anomaly-detection-policies
- Product: Cellular
- Path: Cellular Help > Anomaly Detection > Configuring Geofence Anomaly Detection Policies
- Last modified: 2026-10-27T09:15Z
- Summary: Explaining how to configure a new network detection anomaly policy for Zscaler Cellular Anomaly Detection.

In Zscaler Cellular Anomaly Detection, you can configure the Geofence Anomaly Detection Policy. This policy allows administrators to define and manage rules that detect anomalies based on SIM Location Groups. It is designed to monitor device activity within a specified geofence area, and when a device moves outside its assigned boundary, the system triggers an anomaly.

To learn more, see [Understanding Anomaly Detection.](https://help.zscaler.com/zscaler-cellular/understanding-anomaly-detection)

## Prerequisites

Before configuring an anomaly detection policy, create [SIM Location Groups](https://help.zscaler.com/zscaler-cellular/about-sim-location-groups).

## Configuring a Geofence Anomaly Detection Policy

To add a new anomaly detection policy:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **Anomaly Dashboard**.
2. Click **Add Policy**.
3. On the **Add Policy**page: Geofencing is the only policy type currently available. See image.
  1. Select the checkbox next to the **SIM Group Name** and click the **SIM Group Name** to add it to your policy.
  2. In the **Policy Details** tab:
    - **Rule Name:**Enter the name of the rule.
    - **Add Description** (Optional): Enter a description of the rule.
    - **Rule Status**: Enable or disable the status.
  3. In the **Group Details** tab, you can see a map view with the geofencing details, device status, and assigned policy details, including anomaly type and current status.
4. Click **Add Policy**. You are redirected to the [Anomaly Dashboard](https://help.zscaler.com/zscaler-cellular/viewing-anomaly-detection-dashboard). In the **Enabled** column, click the **Enable** toggle to run the policy.

[Image: Geofence Anomaly Detection Policy Configuration page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/deploying-new-cellular-edges","lastmod":"2026-10-21T21:06Z","nid":"1518161"} -->
## Deploying New Cellular Edges

- Source: https://help.zscaler.com/zscaler-cellular/deploying-new-cellular-edges
- Product: Cellular
- Path: Cellular Help > Dashboard, Deployment, and Configuration > Deploying New Cellular Edges
- Last modified: 2026-10-21T21:06Z
- Summary: How to request deployment of additional Cellular Edges.

Deploying additional Cellular Edges ensures that your devices have seamless and secure connectivity to the Zscaler cloud in the designated regions where you need additional coverage or capacity. Zscaler Cellular offers coverage expansion in three regions: AMER (North and South America), EMEA (Europe, Middle East, and Africa), and APAC (Asia-Pacific). Deploying more Cellular Edges allows you to expand the reach of your Zscaler Cellular services, improve performance by reducing latency, and ensure reliable network access for IoT devices and other connected systems. On the Deployment Regions Page, you can identify regions requiring deployment and submit requests for provisioning new Cellular Edges.

Before requesting new Cellular Edges, ensure that you have a subscription for the region where you want to deploy them.

To request deployment of new Cellular Edges:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **Deployment Regions**. The**Deployment Regions**page appears.
2. Locate the **Choose region** section in the lower-left corner of the page, and select the region where you want new Cellular Edges. See image.
3. Click **Request Deployment**. The request to deploy new Cellular Edges is submitted to Zscaler.

[Image: Deployment Regions page with the option to select a region highlighted]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/managing-assignment-and-activation-esims","lastmod":"2026-11-03T20:06Z","nid":"1532654"} -->
## Assigning and Activating eSIMs

- Source: https://help.zscaler.com/zscaler-cellular/managing-assignment-and-activation-esims
- Product: Cellular
- Path: Cellular Help > SIMs > Assigning and Activating eSIMs
- Last modified: 2026-11-03T20:06Z
- Summary: How to manage assignment and activation for eSIMs from the Zscaler Admin Console.

You can manage eSIMs provisioned for your organization in the Zscaler Admin Console. After provisioning, the eSIMs are listed on the SIMs page. You can view the SIM details and assign or activate it.

This feature is in limited availability. To access this feature, contact your Zscaler Account team.

## Assigning an eSIM

After eSIMs are provisioned to your organization, you need to assign them to users.

To assign an eSIM to a user:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **SIMs**. The **SIMs**page appears.
2. Locate the eSIM you want to assign to a user and click the link in the **ICCID**column. See image. The **SIM Details** page appears. See image.
3. On the **SIM Details** page, go to the **eSIM Info** widget and do the following: See image. The eSIM is recorded as assigned to the specified user. You can activate or modify the assignment, if required.
  1. **Assign Recipient**: Enter the name or email address of the user to whom you want to assign the eSIM.
  2. Click **Assign**.

If you want to modify the assigned user, click **Reassign**, enter the name or email address of the new user, and click **Update**. The eSIM installed on the previous user's device must be manually uninstalled before reassigning it to the new user. To learn more about uninstalling eSIMs, refer to the official user manual for the device.

## Activating an eSIM

After assigning an eSIM to a user, you must activate the eSIM.

To activate an eSIM:

1. Go to **Infrastructure**> **Cellular**> **SIMs**. The **SIMs**page appears.
2. Locate the eSIM that you want to activate and click the link in the **ICCID**column. The **SIM Details**page appears.
3. On the **SIM Details**page, go to the **eSIM Info** widget and click **View QR Details**. See image.
4. In the **SIM QR Info** window, scan the QR code from the device that needs the eSIM to be activated. Alternatively, copy the activation code and enter it manually into the device. See image. For detailed steps on how to scan the QR code or enter the activation code manually on the device, refer to the official device manual.

[Image: SIMs page with the link to view the details of an eSIM]

[Image: SIM Details page of an eSIM]

[Image: eSIM Info widget showing the option to assign a user]

[Image: eSIM Info widget showing the option to view QR details for activating the eSIM]

[Image: eSIM activation with QR code and activation code]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/managing-tags-zscaler-sims","lastmod":"2026-10-30T11:01Z","nid":"1524941"} -->
## Managing Tags for Zscaler SIMs

- Source: https://help.zscaler.com/zscaler-cellular/managing-tags-zscaler-sims
- Product: Cellular
- Path: Cellular Help > SIMs > Managing Tags for Zscaler SIMs
- Last modified: 2026-10-30T11:01Z
- Summary: How to create and manage tags for Zscaler SIMs.

You can add tags to your Zscaler SIMs to group and classify them based on your business requirements. You can use tags to view all SIMs that have the tag associated with them by clicking that tag on the [SIMs page](https://help.zscaler.com/zscaler-cellular/about-sims) or [SIM Details page](https://help.zscaler.com/zscaler-cellular/viewing-sim-details).

To add tags to Zscaler SIMs:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **SIMs**.
2. In the table, locate the SIM card to which you want to add tags and click the **Update Tags** icon in the **Manage**column. See image. Alternatively, you can go to the **SIM Details**page by clicking the **ICCID**link and select the **Update Tags** option from the **Update**drop-down menu in the top-right corner. See image. The **Update Tags**window appears.
3. In the **Update Tags**window:
  - If you want to associate an existing tag with the SIM card, enter some or all of the characters of the tag name in the **Tags**field and select an existing tag from the drop-down menu. Repeat this process to add more tags as required. See image.
  - If you want to associate a new tag with the SIM card, enter a new name in the **Tags**field, and click **Add New Tag**. See image.
4. Click **Update**. The selected tags are associated with the SIM card.

[Image: A table wih columns for ICCID, IMEI, IMSI, etc. with the option to update tags highlighted]

[Image: The SIM Details page with the Update drop-down menu showing the option to update tags]

[Image: Adding an existing tag]

[Image: Adding a new tag]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/release-upgrade-summary-2025","lastmod":"2026-01-28T01:26Z","nid":"1515641"} -->
## Release Upgrade Summary (2025)

- Source: https://help.zscaler.com/zscaler-cellular/release-upgrade-summary-2025
- Product: Cellular
- Path: Cellular Help > Release Notes > Release Upgrade Summary (2025)
- Last modified: 2026-01-28T01:26Z
- Summary: Zscaler Cellular Release Upgrade Summary for service updates deployed in 2025.

This article provides a summary of all new features and enhancements for Zscaler Cellular.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/release-upgrade-summary-2026","lastmod":"2026-11-09T06:40Z","nid":"1534297"} -->
## Release Upgrade Summary (2026)

- Source: https://help.zscaler.com/zscaler-cellular/release-upgrade-summary-2026
- Product: Cellular
- Path: Cellular Help > Release Notes > Release Upgrade Summary (2026)
- Last modified: 2026-11-09T06:40Z
- Summary: Zscaler Cellular Release Upgrade Summary for service updates deployed in 2026.

This article provides a summary of all new features and enhancements for Zscaler Cellular.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/step-step-configuration-guide-zscaler-sim","lastmod":"2026-06-14T20:08Z","nid":"1519076"} -->
## Step-by-Step Configuration Guide for Zscaler SIMs

- Source: https://help.zscaler.com/zscaler-cellular/step-step-configuration-guide-zscaler-sim
- Product: Cellular
- Path: Cellular Help > Step-by-Step Configuration Guide for Zscaler SIMs
- Last modified: 2026-06-14T20:08Z
- Summary: A step-by-step configuration guide for configuring Zscaler SIM for your organization.

This guide takes you through the configuration steps you need to complete to begin using Zscaler SIMs for your organization. Each step guides you through essential tasks, ensuring that you are fully equipped to secure and monitor your IoT and mobile devices. Before you begin configuring Zscaler SIMs, Zscaler recommends reading the following articles to learn more about Zscaler Cellular:

- [What Is Zscaler Cellular?](https://help.zscaler.com/zscaler-cellular/what-zscaler-cellular)
- [Understanding the Zscaler Cellular Architecture](https://help.zscaler.com/zscaler-cellular/understanding-zscaler-cellular-architecture)

## Configuring Zscaler SIMs

- Step 1: Set Up Your Account
- Step 2: Configure Credentials for Cellular Edge Deployment
- Step 3: Deploy Cellular Edges
- Step 4: Configure Polices
- Step 5: Deploy Zscaler SIMs
- Step 6: Monitor SIM Usage

After Zscaler SIM service is enabled for your organization, a tenant is provisioned in Internet & SaaS (ZIA), Private Access (ZPA), Cloud & Branch Connector, Zscaler Cellular, and Authentication Service. The Zscaler service sends you an email with details such as the URL to access and set up Authentication Service. To learn more, see [Signing In to the Zscaler Admin Console](https://help.zscaler.com/unified/signing-zscaler-admin-console).

After completing the setup, log in to the Zscaler Admin Console.

Before you can set up Zscaler SIMs, you must go to the Zscaler Admin Console and enter the credentials for the Cloud & Branch Connector Admin Portal. To learn how to obtain and configure credentials, see [Configuring and Updating Credentials for Cellular Edge Deployment](https://help.zscaler.com/zscaler-cellular/configuring-and-updating-credentials-cell-edge-deployment).

Based on your subscriptions, deploy Cellular Edges in your preferred regions. To learn how to request Cellular Edge deployment, see [Deploying New Cellular Edges](https://help.zscaler.com/zscaler-cellular/deploying-new-cell-edges).

After this request, Zscaler starts deploying and setting up the necessary hardware and software systems to enable egress points for your IoT and mobile devices.

After successful deployment of Cellular Edges, configure necessary policies in the Zscaler Admin Console as required using parameters relating to mobile and IoT devices. The Cellular Edge appears as a location in Internet & SaaS. If you have different types of locations or devices, you can configure it with sublocations.

Insert the Zscaler SIMs supplied to you into your mobile or IoT devices. The Zscaler SIMs automatically connect with the Zscaler cloud.

In the Zscaler Admin Console, monitor the devices and data usage to gather insights into the cellular traffic.

To learn more, see:

- [Understanding the Zscaler Cellular Dashboard](https://help.zscaler.com/zscaler-cellular/understanding-zscaler-cellular-dashboard)
- [About SIMs](https://help.zscaler.com/zscaler-cellular/about-sims)
- [About Network Events](https://help.zscaler.com/zscaler-cellular/about-network-events)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/understanding-anomaly-detection","lastmod":"2026-10-27T09:16Z","nid":"1532771"} -->
## Understanding Anomaly Detection

- Source: https://help.zscaler.com/zscaler-cellular/understanding-anomaly-detection
- Product: Cellular
- Path: Cellular Help > Anomaly Detection > Understanding Anomaly Detection
- Last modified: 2026-10-27T09:16Z
- Summary: Detailed information about anomaly detection.

The anomaly detection leverages metadata, geolocation insights, and network usage patterns to continuously monitor tracked devices and detect when they move beyond a defined geofence area. This detection framework plays a critical role in identifying potential theft, unauthorized movements, or breaches of safety protocols. Administrators configure SIM Location Groups to define geofences within each group. After being linked to a policy and enabled, Zscaler Cellular tracks the device's activity in real time and flags any movement outside the permitted boundary as a violation. This strengthens security, improves operational reliability, and ensures compliance across the connected environment.

You can help detect anomalies using the following features:

- SIM Location Groups
- Anomaly Dashboard

The Anomaly Dashboard provides detailed visibility into policy configurations. It detects anomalies when devices operate beyond the designated geofence area, signaling breaches of active policies. These policies are based on predefined SIM Location Groups, enabling efficient threat detection and streamlined operational control.

See image.

To learn more, see [Viewing the Anomaly Dashboard](https://help.zscaler.com/zscaler-cellular/viewing-anomaly-detection-dashboard).

[Image: Anomaly Detection Dashboard]

Administrators set up SIM Location Groups by defining a specific geofence area for each group and assigning the number of SIM-enabled devices to be monitored within that boundary. These groups form the basis for network anomaly detection policies, enabling the system to track device activity and flag any unauthorized movements or violations. You can view groups on the SIM Location Groups page.

See image

To learn more, see [About the SIM Location Groups](https://help.zscaler.com/zscaler-cellular/about-sim-location-groups).

[Image: SIM Location Groups page with the table containing Group Name, Tracked Devices, and Action column.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/understanding-zscaler-cellular-architecture","lastmod":"2026-03-27T21:06Z","nid":"1518221"} -->
## Understanding the Zscaler Cellular Architecture

- Source: https://help.zscaler.com/zscaler-cellular/understanding-zscaler-cellular-architecture
- Product: Cellular
- Path: Cellular Help > Understanding the Zscaler Cellular Architecture
- Last modified: 2026-03-27T21:06Z
- Summary: Understanding the Zscaler Cellular Architecture Securing IoT and mobile devices with Zscaler SIM and Cellular Edge.

Zscaler Cellular is a transformative solution designed to address the complexities of securing cellular-connected IoT and mobile devices. By leveraging the Zscaler Zero Trust Exchange (ZTE), it extends Zero Trust principles to the cellular domain, ensuring secure, scalable, and efficient connectivity for diverse use cases. This article outlines the Zscaler Cellular architecture and how its components work together to deliver robust security and operational simplicity.

## Key Architectural Components

The key architectural components of Zscaler Cellular are:

### Zscaler SIM

A Zscaler SIM serves as the gateway for a cellular-connected device to access the ZTE. It is a data-only SIM card that integrates directly with the ZTE, providing seamless security for IoT devices such as vending machines, EV chargers, machinery, and tablets/kiosks where agent-based solutions are not feasible. It provides:

- **Secure Traffic Forwarding**: Cellular traffic is routed directly to the ZTE for inspection, policy enforcement, and visibility.
- **Agentless Security**: Devices connected via Zscaler SIMs do not require additional software agents, simplifying deployment and management.
- **Policy Enforcement**: Zscaler SIMs enable you to enforce security policies based on IP address, IMEI, or IMSI via Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA).
- **Anomaly Detection**: Telemetry data from Zscaler SIMs helps identify abnormal behavior in IoT and mobile deployments.

### Zscaler Cellular Edge

Cellular Edge is an intelligent mechanism to forward traffic from or to a Zscaler SIM to the ZTE. It is an egress point to funnel cellular traffic to the Zero Trust Exchange (ZTE) for inspection and policy enforcement. It provides:

- **Traffic Aggregation**: Funnels cellular traffic to the ZTE for inspection and policy application.
- **Bidirectional Traffic Control**: Ensures secure communication between devices and their endpoints.
- **High Availability**: Supports continuous service delivery with its failover infrastructure.
- **Telemetry Insights**: Delivers granular data on SIM traffic, enabling detailed analytics and reporting.

[Image: Illustration of Zscaler Cellular Architecture]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/understanding-zscaler-cellular-dashboard","lastmod":"2026-10-21T21:06Z","nid":"1518151"} -->
## Understanding the Zscaler Cellular Dashboard

- Source: https://help.zscaler.com/zscaler-cellular/understanding-zscaler-cellular-dashboard
- Product: Cellular
- Path: Cellular Help > Dashboard, Deployment, and Configuration > Understanding the Zscaler Cellular Dashboard
- Last modified: 2026-10-21T21:06Z
- Summary: Information on the Zscaler Cellular Dashboard.

The Zscaler Cellular Dashboard (Infrastructure > Cellular > Dashboard) provides a centralized view of your organization's SIM card usage, network activity, and connectivity metrics. It offers a graphical representation of key metrics and real-time insights into your deployed SIM cards and their connection to the Zscaler cloud.

See image.

## Widgets

The Zscaler Cellular Dashboard provides the following widgets:

- Total SIMs
- Used SIMs
- SIMs State Overview
- Global Map
- Total Usage Graph
- Usage by top 10 SIMs
- Usage by top 20 Countries

This widget displays the total number of SIM cards provisioned for your organization. You can click the numerical value representing the number of SIMs to go the [SIMs page](https://help.zscaler.com/zscaler-cellular/about-sims) and see all SIM cards provisioned for the organization.

See image.

This widget shows the number of SIM cards that are actively transmitting data. You can click the numerical value representing the number of used SIMs to go the [SIMs page](https://help.zscaler.com/zscaler-cellular/about-sims) with appropriate filters applied. When you click the numerical value, the SIMs page displays with the Status parameter set to Active, ensuring that only the SIMs cards that are active are displayed.

See image.

This widget provides an overview of the current state of the SIM cards in the network. It categorizes SIMs into the following statuses:

- **Activated**: The number of SIM cards currently active and in use. You can click the numerical value representing the number of active SIMs to go the [SIMs page](https://help.zscaler.com/zscaler-cellular/about-sims) to see all SIM cards that are currently active. When you click the numerical value, the SIMs page is displayed by applying the filter with the Status parameter set to Active, ensuring that only the SIMs cards that are active are displayed.
- **Inactive**: The number of SIM cards that are not in use or have been deactivated. You can click the numerical value representing the number of inactive SIMs to go the [SIMs page](https://help.zscaler.com/zscaler-cellular/about-sims) to see all SIM cards that are currently inactive. When you click the numerical value, the SIMs page is displayed by applying the filter with the Status parameter set to Inactive, ensuring that only the SIMs cards that are inactive are displayed.

See image.

This widget displays the geographical distribution of active SIM cards on a world map with country granularity. Each blue dot represents active connections in a specific region, providing a global view of your SIM deployments.

See image.

This widget shows data usage as a line and bar graph showing daily data usage trends over the selected period. The graph provides both a visual breakdown of usage spikes and a view of overall trends. In the top-left corner of this widget, the cumulative data usage for all SIM cards within the selected date range is shown. You can customize the date range by selecting a default range (**Today**, **Yesterday**, **Last 7 Days**, **Last 30 Days**, **This Month**, or **Last** **Month**) or selecting start and end dates for a custom range.

To download the graph data for the specified date range, click the **Menu**icon in the top-right corner of the graph, and select a download option based on the preferred format (**Download as SVG**, **Download as PNG**, or **Download as CSV**).

See image.

This widget displays the top 10 SIMs with the highest data consumption within the selected date range. Each SIM is identified by its unique number, and its corresponding data usage is visualized as a bar chart. You can customize the date range by selecting a default range (**Today**, **Yesterday**, **Last 7 Days**, **Last 30 Days**, **This Month**, or **Last** **Month**) or selecting start and end dates for a custom range.

To download the graph data for the specified date range, click the **Menu**icon in the top-right corner of the graph, and select a download option based on the preferred format (**Download as SVG**, **Download as PNG**, or **Download as CSV**).

See image.

This widget presents data consumption by country, highlighting the top 20 countries where the SIMs have consumed the most data within the selected period. It helps in identifying regions with high network activity. You can customize the date range by selecting a default range (**Today**, **Yesterday**, **Last 7 Days**, **Last 30 Days**, **This Month**, or **Last** **Month**) or selecting start and end dates for a custom range.

To download the graph data for the specified date range, click the **Menu**icon in the top-right corner of the graph, and select a download option based on the preferred format (**Download as SVG**, **Download as PNG**, or **Download as CSV**).

See image.

[Image: Complete view of the Zscaler Cellular dashboard]

[Image: Widget showing total number of SIMs]

[Image: Widget showing total number of used SIMs]

[Image: Widget showing total number of SIMs across different statuses]

[Image: Widget showing global distribution of SIMs]

[Image: Widget showing data usage trend]

[Image: Widget showing top 10 SIMs by usage]

[Image: Widget showing top 20 countries by usage]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/viewing-and-monitoring-cellular-edge-deployments","lastmod":"2026-10-21T21:06Z","nid":"1518156"} -->
## Viewing and Monitoring Cellular Edge Deployments

- Source: https://help.zscaler.com/zscaler-cellular/viewing-and-monitoring-cellular-edge-deployments
- Product: Cellular
- Path: Cellular Help > Dashboard, Deployment, and Configuration > Viewing and Monitoring Cellular Edge Deployments
- Last modified: 2026-10-21T21:06Z
- Summary: How to view and request regional Cellular Edge deployments.

Zscaler deploys and maintains Cellular Edges that serve as secure access on-ramps to the Zscaler Zero Trust Exchange (ZTE), ensuring seamless and secure connectivity for your devices. Depending on your usage requirements, you can request additional Cellular Edges in your preferred regions. You can also monitor the deployment and service status of the Cellular Edges directly from the Zscaler Admin Console.

To view the Cellular Edge deployments:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Cellular**> **Deployment Regions**. The **Deployment Regions** page appears.
2. On the **Deployment Regions**page, you can view regions on the map where Cellular Edges are deployed. The regions are color coded to indicate the following deployment and service statuses: See image. You can view and refresh the map to update deployment and service statuses.
  - **Online**: Represented by a green color, indicating that the service is fully operational.
  - **Disruption**: Represented by a red color, signaling a complete service outage or unavailability.
  - **Degradation**: Represented by a gray color, highlighting reduced performance or partial service issues.
  - **Pending Deployment**: Represented by a yellow color, indicating that deployment of Cellular Edges is currently underway for the region but not yet active.

You can also request deployment of new Cellular Edges. To learn more, see [Deploying New Cellular Edges](https://help.zscaler.com/zscaler-cellular/deploying-new-cell-edges).

[Image: Viewing and monitoring Cellular Edge deployments]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/viewing-anomaly-dashboard","lastmod":"2026-10-27T09:16Z","nid":"1534047"} -->
## Viewing the Anomaly Dashboard

- Source: https://help.zscaler.com/zscaler-cellular/viewing-anomaly-dashboard
- Product: Cellular
- Path: Cellular Help > Anomaly Detection > Viewing the Anomaly Dashboard
- Last modified: 2026-10-27T09:16Z
- Summary: Explaining all the features and insights available on the Zscaler Cellular Anomaly Detection dashboard.

The Anomaly Dashboard provides an overview of all active anomaly detection policies and their associated violations when tracked devices move outside the specified geofence area. It provides a detailed breakdown of each policy. Additionally, you can easily manage existing policies and create new policies.

See image.

On the Anomaly Dashboard (Infrastructure > Cellular > Anomaly Dashboard), you can see the following:

- Add Policy Button
- Policy Details Table

[Image: Anomaly Dashboard]

Create a new [anomaly detection policy](https://help.zscaler.com/zscaler-cellular/configuring-geofence-anomaly-detection-policies) by specifying the policy name, type, and SIM Location Groups.

This table displays detailed information for each policy, including its name, the total number of violations, the timestamp of the last recorded activity, its current running status, and whether it is enabled. It also provides options for managing each policy.

You can manage policies using the following options in the **Action**column:

1. **Edit:**Update policy configurations, including changing the policy name and adding or removing SIM Location Groups.
2. **View:**Display detailed policy configuration information, including the policy name, type, and associated SIM Location Groups.
3. **Delete:**Delete the policy. Deleted policies remain visible in the Policy Details table.

See image.

You can edit or delete a policy only when it is disabled.

[Image: The Policy Details table with the Edit, View, and Delete icons highlighted in the Action column]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/viewing-network-event-details","lastmod":"2026-10-21T21:06Z","nid":"1518101"} -->
## Viewing Network Event Details

- Source: https://help.zscaler.com/zscaler-cellular/viewing-network-event-details
- Product: Cellular
- Path: Cellular Help > Network Events and Logins Monitoring > Viewing Network Event Details
- Last modified: 2026-10-21T21:06Z
- Summary: How to view detailed network events.

You can access in-depth information about specific network events associated with each SIM provisioned to your organization. This detailed view helps you analyze connectivity behavior, troubleshoot issues, and understand event-specific details for enhanced network management.

To view the details of a specific network event:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to**Infrastructure**> **Cellular**> **Network Events**. The **Network Events**page appears.
2. Locate the event of interest in the table and click **ICCID**. The **Event Details** drawer appears with the following details: You can view, copy, or download the JSON file containing the network event details. See image.
  - **Country**: The country where the event occurred.
  - **IMSI**: The International Mobile Subscriber Identity associated with the SIM.
  - **Operator**: The telecom operator managing the network connection.
  - **SIM Name**: The name or alias assigned to the SIM.
  - **Source System**: The system or node responsible for the event.
  - **Timestamp**: The exact date and time when the event occurred.
  - **IP Address**: The public or private IP address assigned to the SIM during the session when the event occurred.
  - **Location Details**: Including Location Area Code (LAC), Cell Identifier (CID), Mobile Country Code (MCC), and Mobile Network Code (MNC).
  - **RAT Type**: The Radio Access Technology used for the network connection (e.g., LTE, 5G).
  - **Data Cap Reached**: Indicates whether the SIM has exceeded the allocated data usage limit.
  - **Event Name**: The type of event that occurred, such as session initiated, authorized, or disconnected (e.g., DATA_SESSION_ONLINE).
  - **ICCID**: The Integrated Circuit Card Identifier assigned to the SIM.
  - **Session ID**: A unique identifier assigned to the session.
  - **SIM ID**: A unique identifier assigned to the SIM card used in the device.
  - **SIM EID**: A unique identifier for the embedded SIM (eSIM) used in the device.
  - **Connection Status Log**: Provides options to view, download, and copy network event details in JSON format.

[Image: Viewing network event details with the available actions highlighted.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/viewing-sim-details","lastmod":"2026-10-21T21:06Z","nid":"1518126"} -->
## Viewing SIM Details

- Source: https://help.zscaler.com/zscaler-cellular/viewing-sim-details
- Product: Cellular
- Path: Cellular Help > SIMs > Viewing SIM Details
- Last modified: 2026-10-21T21:06Z
- Summary: How to view details of each SIM card.

You can access in-depth information about each SIM—both physical SIMs and eSIMs—provisioned to your organization. The SIM details page provides a comprehensive overview of a selected SIM's session activity, including its current status, historical data usage, key connectivity details, and location history.

To view the details of a SIM card:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to **Infrastructure** > **Cellular** > **SIMs**. The **SIMs**page appears.
2. In the table, click the **ICCID**link for the SIM you are interested in. The **SIM details**page opens.
3. On the **SIM details**page, you can view:
  - **SIM Info**: Displays the basic details about the SIM:
    - **Connection**: Indicates whether the SIM is online or offline.
    - **APN**: The Access Point Name used for the SIM's network connectivity.
    - **ICCID**: The Integrated Circuit Card Identifier associated with the SIM card.
    - **MSISDN**: The Mobile Station International Subscriber Directory Number is the associated mobile number of the SIM, if applicable.
    - **Activation Date**: The date and time the SIM was activated.
    - **Country**: The location where the SIM card is located.
    - **Last Usage Updated**: The time when the last change was recorded.
    - **EID**: The Embedded Identity Document for eSIMs.
    - **Operator**: The telecom operator providing the network service.
    - **IP Address**: The IP address currently assigned to the SIM.
    - **IMEI**: The International Mobile Equipment Identity, the unique identifier for the device using the SIM.
    - **IMSI**: The International Mobile Subscriber Identity associated with the SIM.
    - **Tags**: The tags associated with the SIM card. You can click a specific tag to filter the SIMs page to display only the SIMs that have the tag associated with them.
  - **Device Info**: Displays the basic details about the device associated with the SIM: See image.
    - **Device Manufacturer**: The name of the company that produces the device associated with the SIM card.
    - **Device Type**: The category of the device associated with the SIM card (e.g., router, modem, and IoT gateway).
    - **Operating System**: The operating system running on the device associated with the SIM card.
    - **Device Model**: The full official identifier of the type of device associated with the SIM card.
    - **Model Name**: The specific code of the type of device associated with the SIM card.
  - **Current Data Usage**: A dynamic widget showing the cumulative data usage for the date range selected in the **Usage Chart**. See image.
  - **eSIM Info**: A widget showing to whom an eSIM must be assigned. This widget appears only for eSIMs. See image.
  - **Total Usage**: A widget that provides a detailed visual representation of data usage over time and allows you to identify usage trends, peak usage periods, and potential anomalies. See image.
  - **Date Range**: You can customize the chart by selecting a default date range (**Today**, **Yesterday**, **Last 7 Days**, **Last 30 Days**, **This Month**, or **Last Month**) or choosing **Custom Range**and selecting start and end dates to display usage details for the specific period. See image.
  - Option to view network events associated with the SIM. See image.
  - Option to update the [status](https://help.zscaler.com/zscaler-cellular/changing-status-zscaler-sims), [IMEI](https://help.zscaler.com/zscaler-cellular/changing-imei-association-zscaler-sims), and [tags](https://help.zscaler.com/zscaler-cellular/managing-tags-zscaler-sims) for the SIM card. See image.
  - **Location History**: A widget that provides a detailed visual representation of your SIM's movements across different locations and the network events that triggered transitions. It helps you identify travel patterns, frequent activity areas, and connectivity changes. It shows: See image.
    - Map Indicators: Blue pins on the map represent SIM activity and movements. Hovering over a pin shows detailed information, including the event's date and time, type of event, operator, Mobile Country Code (MCC), Mobile Network Code (MNC), and Cell ID.
    - Timeline Bar: The timeline bar displays the total number of SIM location events and allows you to move through them from the oldest to the newest. This gives you a quick, chronological view of activity over time.

A backend feature flag controls how map content is displayed:

- Enabled: Shows the SIM's location history over the selected timeframe.
- Disabled: Displays the SIM's current location only.

To update or change this feature flag, please contact [Zscaler Support](https://help.zscaler.com/contact-support).

See image.

[Image: Viewing basic information on the SIM details page with sensitive information blurred]

[Image: Widget showing current data usage]

[Image: Widget showing eSIM information]

[Image: Visual representation of data usage over time]

[Image: Option to select a date range in the Data Usage chart]

[Image: Button to view network events associated with the SIM]

[Image: Drop-down menu showing options to update SIM values]

[Image: Viewing the SIM Details page, with widgets showing basic information, current usage data, and a usage chart]

[Image: Location History]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zscaler-cellular/what-zscaler-cellular","lastmod":"2026-04-03T21:06Z","nid":"1518216"} -->
## What Is Zscaler Cellular?

- Source: https://help.zscaler.com/zscaler-cellular/what-zscaler-cellular
- Product: Cellular
- Path: Cellular Help > What Is Zscaler Cellular?
- Last modified: 2026-04-03T21:06Z
- Summary: Information on Zscaler Cellular, its features, benefits, and use cases to secure IoT and mobile devices.

Zscaler Cellular is a comprehensive solution designed to provide secure, scalable, and efficient connectivity for IoT and mobile devices on a Zero Trust architecture. It includes two key products: Zscaler SIM and Zscaler Cellular Edge. This offering enables organizations to secure cellular traffic seamlessly while leveraging Zscaler's industry-leading Zero Trust Exchange (ZTE) for policy enforcement, visibility, and control. Zscaler Cellular addresses the growing challenges of securing billions of cellular-connected IoT devices and mobile endpoints, particularly in environments where traditional security solutions fail to scale. The solution integrates into existing telecom infrastructure to deliver a secure and unified connectivity experience, ensuring:

- **Accessibility**: Secure access to devices worldwide on any protocol.
- **Security**: Network segmentation, least-privilege access, full visibility, and no attack surface.
- **Simplification**: Streamlined management of cellular estates through a Network-as-a-Service model.
- **Connectivity**: Global connectivity with regional egress and multi-operator coverage.

Zscaler Cellular ensures secure traffic steering, eliminates the risk of lateral movements, and provides centralized visibility and control over all cellular data.

## Key Features and Benefits

Zscaler Cellular combines simplified provisioning, intelligent traffic management, and robust Zero Trust policy enforcement to deliver unparalleled security and usability for cellular-connected devices. With features like IP address, IMEI, or IMSI-based policy constructs, real-time logging, and centralized dashboards, organizations gain:

- **Near-Instant Deployment**: Streamlined provisioning with minimal changes to telecom infrastructure.
- **No Client-Side Software**: Eliminates the need for software agents on endpoints.
- **Granular Control**: Enables precise policy enforcement for SIM-connected devices.
- **Full Traffic Visibility**: Offers centralized monitoring of telemetry metrics, including SIM activity and anomaly detection.
- **Eliminated Attack Surface**: Prevents lateral movement within networks by enforcing Zero Trust principles.
- **Improved Performance**: Optimizes routing for reduced latency and enhanced device connectivity.

By leveraging the ZTE, Zscaler Cellular seamlessly integrates with policies in Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA) to provide visibility and scalability for IoT devices, addressing challenges such as carrier inefficiencies and security gaps in public cellular networks.

## How Does Zscaler SIM Work?

- **Device Connection**: An IoT or mobile device equipped with Zscaler SIM connects to public 4G/5G networks.
- **Traffic Forwarding**: Zscaler SIM routes cellular traffic to the nearest Zscaler Cellular Edge, which acts as the bridge between the telecom network and Zscaler. The Cellular Edge then forwards traffic to the ZTE, which inspects and enforces security policies.
- **Policy Application**: Traffic is subjected to ZIA or ZPA policies based on predefined constructs (e.g., IP address, IMEI, and IMSI).
- **Visibility and Control**: Administrators access centralized dashboards to monitor traffic, enforce policies, and generate reports.

## Use Cases by Industry

- **Critical Infrastructure**: Secure connectivity for railway systems, power grids, and other critical operational technology systems.
- **Industrial IoT**: Secure telemetry for connected machinery and logistics equipment.
- **Retail**: Enable secure point-of-sale (POS) systems and kiosks.
- **Mobility**: Provide connectivity for connected vehicles and EV chargers.
- **Logistics/Transportation**: Secure upload of telemetry data and connected cabins.
<!-- /ZS-ARTICLE -->
