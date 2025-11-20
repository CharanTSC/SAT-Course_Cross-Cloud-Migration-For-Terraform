"""
Focused AWS/GCP/Azure Terraform Configuration Converter


This script converts Terraform configurations between AWS, GCP, and Azure
formats for the following specific resources only:
- aws_vpc ↔ google_compute_network ↔ azurerm_virtual_network
- aws_subnet ↔ google_compute_subnetwork ↔ azurerm_subnet
- aws_security_group ↔ google_compute_firewall ↔ azurerm_network_security_group
- aws_route ↔ google_compute_route ↔ azurerm_route
- aws_instance ↔ google_compute_instance ↔ azurerm_linux_virtual_machine


It includes specific mappings for instance, volume, and region/zone types.

Input and output files should be in Terraform JSON format (.tf.json).
"""


import json
import argparse
import sys
from typing import Dict, Any, List, Optional




class FocusedTerraformConverter:
    """Focused converter class for specific AWS/GCP Terraform resources."""
   
    def __init__(self):
        """Initialize the converter with focused mappings."""
        self.aws_to_gcp_mappings = self._create_aws_to_gcp_mappings()
        self.gcp_to_aws_mappings = self._create_gcp_to_aws_mappings()
        self.aws_to_azure_mappings = self._create_aws_to_azure_mappings()
        self.azure_to_aws_mappings = self._create_azure_to_aws_mappings()
   
    def _create_aws_to_gcp_mappings(self) -> Dict[str, Any]:
        """Create focused AWS to GCP resource mappings."""
        return {
            # Provider mappings
            "provider": {
                "aws": "google"
            },
           
            # Resource type mappings - only the 5 specified resources
            "resource_types": {
                "aws_vpc": "google_compute_network",
                "aws_subnet": "google_compute_subnetwork",
                "aws_security_group": "google_compute_firewall",
                "aws_route": "google_compute_route",
                "aws_instance": "google_compute_instance"
            },
           
            # Instance type mappings as specified
            "instance_types": {
                "t3.medium": "e2-medium",
                "m5.4xlarge": "n2-standard-16",
                # Additional common mappings for completeness
                "t2.micro": "e2-micro",
                "t2.small": "e2-small",
                "t2.large": "e2-standard-2",
                "t2.xlarge": "e2-standard-4",
                "t2.2xlarge": "e2-standard-8",
                "t3.micro": "e2-micro",
                "t3.small": "e2-small",
                "t3.large": "e2-standard-2",
                "t3.xlarge": "e2-standard-4",
                "t3.2xlarge": "e2-standard-8",
                "m5.large": "n2-standard-2",
                "m5.xlarge": "n2-standard-4",
                "m5.2xlarge": "n2-standard-8",
                "c5.large": "c2-standard-4",
                "c5.xlarge": "c2-standard-8",
                "c5.2xlarge": "c2-standard-16",
                "r5.large": "n2-highmem-2",
                "r5.xlarge": "n2-highmem-4",
                "r5.2xlarge": "n2-highmem-8"
            },
           
            # Volume type mappings as specified
            "volume_types": {
                "gp2": "pd-standard",
                "gp3": "pd-balanced",
                "io1": "pd-ssd",
                "io2": "pd-ssd",
                "st1": "pd-standard",
                "sc1": "pd-standard"
            },
           
            # Region mappings (simplified for common regions)
            "regions": {
                "us-east-1": "us-east1",
                "us-east-2": "us-east4",
                "us-west-1": "us-west1",
                "us-west-2": "us-west2",
                "eu-west-1": "europe-west1",
                "eu-west-2": "europe-west2",
                "eu-west-3": "europe-west3",
                "eu-central-1": "europe-west3",
                "ap-southeast-1": "asia-southeast1",
                "ap-southeast-2": "australia-southeast1",
                "ap-northeast-1": "asia-northeast1",
                "ap-northeast-2": "asia-northeast2",
                "ap-south-1": "asia-south1"
            },
           
            # Availability zone mappings (simplified)
            "availability_zones": {
                "us-east-1a": "us-east1-b",
                "us-east-1b": "us-east1-c",
                "us-east-1c": "us-east1-d",
                "us-west-2a": "us-west2-a",
                "us-west-2b": "us-west2-b",
                "us-west-2c": "us-west2-c"
            },
           
            # Protocol mappings
            "protocols": {
                "tcp": "tcp",
                "udp": "udp",
                "icmp": "icmp",
                "all": "all",
                "-1": "all"
            }
        }
   
    def _create_gcp_to_aws_mappings(self) -> Dict[str, Any]:
        """Create GCP to AWS resource mappings (reverse of AWS to GCP)."""
        mappings = {}
       
        # Reverse provider mapping
        mappings["provider"] = {v: k for k, v in self.aws_to_gcp_mappings["provider"].items()}
       
        # Reverse resource type mappings
        mappings["resource_types"] = {v: k for k, v in self.aws_to_gcp_mappings["resource_types"].items()}
       
        # Reverse instance type mappings
        mappings["instance_types"] = {v: k for k, v in self.aws_to_gcp_mappings["instance_types"].items()}
       
        # Reverse volume type mappings
        mappings["volume_types"] = {v: k for k, v in self.aws_to_gcp_mappings["volume_types"].items()}
       
        # Reverse region mappings
        mappings["regions"] = {v: k for k, v in self.aws_to_gcp_mappings["regions"].items()}
       
        # Reverse availability zone mappings
        mappings["availability_zones"] = {v: k for k, v in self.aws_to_gcp_mappings["availability_zones"].items()}
       
        # Protocols are the same
        mappings["protocols"] = self.aws_to_gcp_mappings["protocols"]
       
        return mappings
   
    def _create_aws_to_azure_mappings(self) -> Dict[str, Any]:
        """Create focused AWS to Azure resource mappings."""
        return {
            "provider": {
                "aws": "azurerm"
            },
            "resource_types": {
                "aws_vpc": "azurerm_virtual_network",
                "aws_subnet": "azurerm_subnet",
                "aws_security_group": "azurerm_network_security_group",
                "aws_route": "azurerm_route",
                "aws_instance": "azurerm_linux_virtual_machine"
            },
            "instance_types": {
                "t3.micro": "Standard_B1ms",
                "t3.small": "Standard_B2s",
                "t3.medium": "Standard_D2s_v5",
                "t3.large": "Standard_D4s_v5",
                "t3.xlarge": "Standard_D8s_v5",
                "t3.2xlarge": "Standard_D16s_v5",
                "m5.large": "Standard_D4s_v4",
                "m5.xlarge": "Standard_D8s_v4",
                "m5.2xlarge": "Standard_D16s_v4",
                "m5.4xlarge": "Standard_D32s_v4",
                "c5.large": "Standard_F4s_v2",
                "c5.xlarge": "Standard_F8s_v2",
                "c5.2xlarge": "Standard_F16s_v2",
                "r5.large": "Standard_E4s_v4",
                "r5.xlarge": "Standard_E8s_v4",
                "r5.2xlarge": "Standard_E16s_v4"
            },
            "volume_types": {
                "gp2": "StandardSSD_LRS",
                "gp3": "Premium_LRS",
                "io1": "PremiumV2_LRS",
                "io2": "Premium_LRS",
                "st1": "Standard_LRS",
                "sc1": "StandardSSD_ZRS"
            },
            "regions": {
                "us-east-1": "eastus",
                "us-east-2": "eastus2",
                "us-west-1": "westus",
                "us-west-2": "westus2",
                "eu-west-1": "westeurope",
                "eu-west-2": "uksouth",
                "eu-west-3": "francecentral",
                "eu-central-1": "germanywestcentral",
                "ap-southeast-1": "southeastasia",
                "ap-southeast-2": "australiaeast",
                "ap-northeast-1": "japaneast",
                "ap-northeast-2": "japanwest",
                "ap-south-1": "centralindia"
            },
            "availability_zones": {
                "us-east-1a": "1",
                "us-east-1b": "2",
                "us-east-1c": "3",
                "us-west-2a": "1",
                "us-west-2b": "2",
                "us-west-2c": "3"
            },
            "protocols": {
                "tcp": "Tcp",
                "udp": "Udp",
                "icmp": "Icmp",
                "all": "*",
                "-1": "*"
            }
        }
   
    def _create_azure_to_aws_mappings(self) -> Dict[str, Any]:
        """Create Azure to AWS resource mappings (reverse of AWS to Azure)."""
        mappings = {}
        mappings["provider"] = {v: k for k, v in self.aws_to_azure_mappings["provider"].items()}
        mappings["resource_types"] = {v: k for k, v in self.aws_to_azure_mappings["resource_types"].items()}
        mappings["instance_types"] = {v: k for k, v in self.aws_to_azure_mappings["instance_types"].items()}
        mappings["volume_types"] = {v: k for k, v in self.aws_to_azure_mappings["volume_types"].items()}
        mappings["regions"] = {v: k for k, v in self.aws_to_azure_mappings["regions"].items()}
        mappings["availability_zones"] = {v: k for k, v in self.aws_to_azure_mappings["availability_zones"].items()}
        mappings["protocols"] = {v: k for k, v in self.aws_to_azure_mappings["protocols"].items()}
        return mappings
   
    def convert_config(self, config: Dict[str, Any], direction: str) -> Dict[str, Any]:
        """
        Convert Terraform configuration between supported cloud providers.
       
        Args:
            config: The Terraform configuration as a dictionary
            direction: Conversion direction (aws↔gcp, aws↔azure, gcp↔azure)
       
        Returns:
            Converted configuration dictionary
        """
        if direction == "aws-to-gcp":
            mappings = self.aws_to_gcp_mappings
        elif direction == "gcp-to-aws":
            mappings = self.gcp_to_aws_mappings
        elif direction == "aws-to-azure":
            mappings = self.aws_to_azure_mappings
        elif direction == "azure-to-aws":
            mappings = self.azure_to_aws_mappings
        elif direction == "gcp-to-azure":
            intermediate = self.convert_config(config, "gcp-to-aws")
            return self.convert_config(intermediate, "aws-to-azure")
        elif direction == "azure-to-gcp":
            intermediate = self.convert_config(config, "azure-to-aws")
            return self.convert_config(intermediate, "aws-to-gcp")
        else:
            raise ValueError(
                f"Invalid direction: {direction}. "
                "Must be one of 'aws-to-gcp', 'gcp-to-aws', 'aws-to-azure', "
                "'azure-to-aws', 'gcp-to-azure', 'azure-to-gcp'"
            )
       
        converted_config = {}
       
        for key, value in config.items():
            if key == "provider":
                converted_config[key] = self._convert_providers(value, mappings)
            elif key == "resource":
                converted_config[key] = self._convert_resources(value, mappings)
            elif key == "data":
                converted_config[key] = self._convert_data_sources(value, mappings)
            elif key == "variable":
                converted_config[key] = value  # Variables typically don't need conversion
            elif key == "output":
                converted_config[key] = value  # Outputs typically don't need conversion
            else:
                converted_config[key] = value
       
        return converted_config
   
    def _convert_providers(self, providers: Dict[str, Any], mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Convert provider configurations."""
        converted_providers = {}
       
        for provider_name, provider_config in providers.items():
            if provider_name in mappings["provider"]:
                new_provider_name = mappings["provider"][provider_name]
                converted_providers[new_provider_name] = self._convert_provider_config(
                    provider_config, mappings, new_provider_name
                )
            else:
                converted_providers[provider_name] = provider_config
       
        return converted_providers
   
    def _convert_provider_config(
        self,
        config: Dict[str, Any],
        mappings: Dict[str, Any],
        target_provider: str
    ) -> Dict[str, Any]:
        """Convert individual provider configuration."""
        converted_config = {}
       
        for key, value in config.items():
            if key in ("region", "location") and isinstance(value, str):
                mapped_value = mappings["regions"].get(value, value)
                if target_provider == "azurerm":
                    converted_config["location"] = mapped_value
                else:
                    converted_config["region"] = mapped_value
            elif key == "zone" and isinstance(value, str):
                mapped_zone = mappings["availability_zones"].get(value, value)
                if target_provider == "azurerm":
                    converted_config["availability_zone"] = mapped_zone
                else:
                    converted_config[key] = mapped_zone
            else:
                converted_config[key] = value
       
        return converted_config
   
    def _convert_resources(self, resources: Dict[str, Any], mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Convert resource configurations."""
        converted_resources = {}
       
        for resource_type, resource_instances in resources.items():
            if resource_type in mappings["resource_types"]:
                new_resource_type = mappings["resource_types"][resource_type]
                converted_resources[new_resource_type] = {}
               
                for instance_name, instance_config in resource_instances.items():
                    converted_resources[new_resource_type][instance_name] = self._convert_resource_instance(
                        instance_config, resource_type, mappings, new_resource_type
                    )
            else:
                # Keep non-mapped resources as-is
                converted_resources[resource_type] = resource_instances
       
        return converted_resources
   
    def _convert_resource_instance(
        self,
        config: Dict[str, Any],
        resource_type: str,
        mappings: Dict[str, Any],
        target_resource_type: Optional[str] = None
    ) -> Dict[str, Any]:
        """Convert individual resource instance configuration."""
        converted_config = {}
        target_resource_type = target_resource_type or ""
        is_target_gcp = isinstance(target_resource_type, str) and target_resource_type.startswith("google_")
        is_target_azure = isinstance(target_resource_type, str) and target_resource_type.startswith("azurerm")
       
        for key, value in config.items():
            # Handle specific resource type conversions
            if resource_type == "aws_vpc" and key == "enable_dns_support":
                # Convert enable_dns_support to auto_create_subnetworks
                if is_target_gcp:
                    converted_config["auto_create_subnetworks"] = not value
            elif resource_type == "aws_vpc" and key == "cidr_block" and is_target_azure:
                # Provide Azure-friendly formatting as needed
                converted_config["address_space"] = [value]
            elif resource_type == "aws_subnet" and key == "cidr_block":
                # Convert cidr_block to ip_cidr_range
                if is_target_gcp:
                    converted_config["ip_cidr_range"] = value
                if is_target_azure:
                    converted_config["address_prefixes"] = [value]
            elif resource_type == "aws_subnet" and key == "availability_zone" and is_target_gcp:
                # Convert availability_zone to region (hardcoded as us-central1 per spec)
                converted_config["region"] = "us-central1"
            elif resource_type == "aws_security_group" and key == "ingress":
                # Convert ingress rules to allow rules
                if is_target_gcp:
                    converted_config["allow"] = self._convert_security_group_rules(value, mappings)
                if is_target_azure:
                    converted_config["security_rule"] = self._convert_security_group_rules_to_azure(value, mappings)
            elif resource_type == "aws_route" and key == "gateway_id":
                # Convert gateway_id to next_hop_gateway
                if is_target_gcp:
                    converted_config["next_hop_gateway"] = value
                if is_target_azure:
                    converted_config["next_hop_type"] = value
            elif resource_type == "aws_instance" and key == "instance_type":
                # Convert instance type
                mapped_type = mappings["instance_types"].get(value, value)
                if is_target_gcp:
                    converted_config["machine_type"] = mapped_type
                if is_target_azure:
                    converted_config["size"] = mapped_type
            elif resource_type == "aws_instance" and key == "ami":
                # Convert AMI to boot_disk image
                if is_target_gcp:
                    converted_config["boot_disk"] = {
                        "initialize_params": {
                            "image": value
                        }
                    }
                if is_target_azure:
                    converted_config["source_image_reference"] = {"id": value}
            elif resource_type == "azurerm_virtual_network" and key == "address_space":
                # Use first address space entry for AWS-style cidr block
                if isinstance(value, list) and value:
                    converted_config["cidr_block"] = value[0]
                else:
                    converted_config["cidr_block"] = value
            elif resource_type == "azurerm_subnet" and key in ("address_prefixes", "address_prefix"):
                # Azure subnet ranges to AWS cidr_block
                if isinstance(value, list) and value:
                    converted_config["cidr_block"] = value[0]
                else:
                    converted_config["cidr_block"] = value
            elif resource_type == "azurerm_network_security_group" and key == "security_rule":
                # Convert Azure security rules to AWS ingress-style
                converted_config["ingress"] = self._convert_azure_security_rules_to_ingress(value, mappings)
            elif resource_type == "azurerm_route" and key == "address_prefix":
                converted_config["destination_cidr_block"] = value
            elif resource_type == "azurerm_route" and key == "next_hop_type":
                converted_config["gateway_id"] = value
            elif resource_type == "azurerm_linux_virtual_machine" and key == "size":
                converted_config["instance_type"] = mappings["instance_types"].get(value, value)
            elif resource_type == "azurerm_linux_virtual_machine" and key == "source_image_reference":
                if isinstance(value, dict):
                    image_id = value.get("id")
                    if image_id:
                        converted_config["ami"] = image_id
                    else:
                        parts = [
                            value.get("publisher", ""),
                            value.get("offer", ""),
                            value.get("sku", ""),
                            value.get("version", "")
                        ]
                        converted_config["ami"] = "-".join(filter(None, parts))
            elif key == "instance_type" and isinstance(value, str):
                converted_config[key] = mappings["instance_types"].get(value, value)
            elif key == "volume_type" and isinstance(value, str):
                converted_config[key] = mappings["volume_types"].get(value, value)
            elif key == "region" and isinstance(value, str):
                converted_config[key] = mappings["regions"].get(value, value)
            elif key == "availability_zone" and isinstance(value, str):
                converted_config[key] = mappings["availability_zones"].get(value, value)
            elif key == "protocol" and isinstance(value, str):
                converted_config[key] = mappings["protocols"].get(value, value)
            elif isinstance(value, dict):
                converted_config[key] = self._convert_resource_instance(
                    value, resource_type, mappings, target_resource_type
                )
            elif isinstance(value, list):
                converted_config[key] = [
                    self._convert_resource_instance(item, resource_type, mappings, target_resource_type)
                    if isinstance(item, dict) else item
                    for item in value
                ]
            else:
                converted_config[key] = value
       
        return converted_config
   
    def _convert_security_group_rules(self, ingress_rules: List[Dict[str, Any]], mappings: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Convert AWS security group ingress rules to GCP firewall allow rules."""
        allow_rules = []
       
        for rule in ingress_rules:
            allow_rule = {
                "protocol": mappings["protocols"].get(rule.get("protocol", "tcp"), "tcp"),
                "ports": [f"{rule.get('from_port', 0)}-{rule.get('to_port', 0)}"]
            }
           
            # Add source ranges if present
            if "cidr_blocks" in rule:
                allow_rule["source_ranges"] = rule["cidr_blocks"]
           
            allow_rules.append(allow_rule)
       
        return allow_rules
   
    def _convert_security_group_rules_to_azure(
        self,
        ingress_rules: List[Dict[str, Any]],
        mappings: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Convert AWS security group ingress rules to Azure security rules."""
        security_rules = []
        priority = 100
        for idx, rule in enumerate(ingress_rules, start=1):
            from_port = rule.get("from_port", "*")
            to_port = rule.get("to_port", from_port)
            if from_port == to_port:
                port_range = str(from_port)
            else:
                port_range = f"{from_port}-{to_port}"
            security_rule = {
                "name": rule.get("description", f"allow_{idx}"),
                "priority": priority,
                "direction": "Inbound",
                "access": "Allow",
                "protocol": mappings["protocols"].get(rule.get("protocol", "tcp"), "Tcp"),
                "source_address_prefix": ",".join(rule.get("cidr_blocks", ["*"])),
                "destination_port_range": port_range,
                "source_port_range": "*"
            }
            security_rules.append(security_rule)
            priority += 10
        return security_rules
   
    def _convert_azure_security_rules_to_ingress(
        self,
        security_rules: List[Dict[str, Any]],
        mappings: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Convert Azure NSG security rules to AWS-style ingress rules."""
        ingress_rules = []
        for rule in security_rules:
            ports = rule.get("destination_port_range") or rule.get("destination_port_ranges", "*")
            if isinstance(ports, list):
                port_range = ports[0]
            else:
                port_range = ports
            if isinstance(port_range, str) and "-" in port_range:
                from_port, to_port = port_range.split("-", 1)
            else:
                from_port = to_port = port_range
            ingress_rule = {
                "protocol": mappings["protocols"].get(rule.get("protocol", "Tcp"), "tcp"),
                "from_port": int(from_port) if str(from_port).isdigit() else 0,
                "to_port": int(to_port) if str(to_port).isdigit() else 0,
                "cidr_blocks": [rule.get("source_address_prefix", "0.0.0.0/0")]
            }
            ingress_rules.append(ingress_rule)
        return ingress_rules
   
    def _convert_data_sources(self, data_sources: Dict[str, Any], mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Convert data source configurations."""
        converted_data_sources = {}
       
        for data_type, data_instances in data_sources.items():
            if data_type in mappings["resource_types"]:
                new_data_type = mappings["resource_types"][data_type]
                converted_data_sources[new_data_type] = data_instances
            else:
                converted_data_sources[data_type] = data_instances
       
        return converted_data_sources




def main():
    """Main function to handle command line arguments and execute conversion."""
    parser = argparse.ArgumentParser(
        description="Convert Terraform configurations between AWS, GCP, and Azure formats (focused on 5 core resources). Handles .tf.json format files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Supported Resources:
  aws_vpc ↔ google_compute_network ↔ azurerm_virtual_network
  aws_subnet ↔ google_compute_subnetwork ↔ azurerm_subnet
  aws_security_group ↔ google_compute_firewall ↔ azurerm_network_security_group
  aws_route ↔ google_compute_route ↔ azurerm_route
  aws_instance ↔ google_compute_instance ↔ azurerm_linux_virtual_machine


Examples:
  python converter.py --direction aws-to-gcp --input config.tf.json --output gcp-config.tf.json
  python converter.py --direction gcp-to-aws --input gcp-config.tf.json --output aws-config.tf.json
  python converter.py --direction aws-to-azure --input config.tf.json --output azure-config.tf.json
  python converter.py --direction gcp-to-azure --input gcp-config.tf.json --output azure-config.tf.json
  python converter.py --direction azure-to-gcp --input azure-config.tf.json --output gcp-config.tf.json
        """
    )
    
    parser.add_argument(
        "--direction",
        required=True,
        choices=[
            "aws-to-gcp",
            "gcp-to-aws",
            "aws-to-azure",
            "azure-to-aws",
            "gcp-to-azure",
            "azure-to-gcp"
        ],
        help="Direction of conversion (aws↔gcp, aws↔azure, gcp↔azure)"
    )
    
    parser.add_argument(
        "--input",
        required=True,
        help="Input Terraform JSON file path (.tf.json format)"
    )
    
    parser.add_argument(
        "--output",
        required=True,
        help="Output Terraform JSON file path (.tf.json format)"
    )
   
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Format output JSON with indentation"
    )
   
    args = parser.parse_args()
    
    # Auto-append .tf.json extension if not present
    input_file = args.input
    if not input_file.endswith('.tf.json'):
        original_input = input_file
        if input_file.endswith('.json'):
            input_file = input_file.replace('.json', '.tf.json')
        else:
            input_file = input_file + '.tf.json'
        if input_file != original_input:
            print(f"Note: Input file adjusted from '{original_input}' to '{input_file}'")
    
    output_file = args.output
    if not output_file.endswith('.tf.json'):
        original_output = output_file
        if output_file.endswith('.json'):
            output_file = output_file.replace('.json', '.tf.json')
        else:
            output_file = output_file + '.tf.json'
        if output_file != original_output:
            print(f"Note: Output file adjusted from '{original_output}' to '{output_file}'")
    
    try:
        # Read input .tf.json file
        with open(input_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # Validate that it looks like a Terraform JSON configuration
        if not isinstance(config, dict):
            raise ValueError("Input file does not appear to be a valid Terraform JSON configuration (expected top-level object)")
        
        # Create converter and perform conversion
        converter = FocusedTerraformConverter()
        converted_config = converter.convert_config(config, args.direction)
        
        # Write output .tf.json file
        with open(output_file, 'w', encoding='utf-8') as f:
            if args.pretty:
                json.dump(converted_config, f, indent=2, ensure_ascii=False)
            else:
                json.dump(converted_config, f, ensure_ascii=False)
        
        print(f"Successfully converted {input_file} to {output_file}")
        print(f"Conversion direction: {args.direction}")
        print("Supported resources: VPC, Subnet, Security Group, Route, Instance")
        print(f"Output format: Terraform JSON (.tf.json)")
        
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found", file=sys.stderr)
        print("Note: Expected .tf.json format file", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in input file '{input_file}': {e}", file=sys.stderr)
        print("Note: Expected valid Terraform JSON (.tf.json) format", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)




if __name__ == "__main__":
    main()
