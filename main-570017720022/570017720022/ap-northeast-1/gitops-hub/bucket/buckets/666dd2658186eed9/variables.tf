variable "bucket" {
  description = "Name of the S3 bucket to create"
  type        = string
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "enable_lifecycle" {
  description = "Enable the lifecycle rule. Set at least one expiration period when enabled."
  type        = bool
  default     = false
}

variable "expire_days" {
  description = "Days before current objects expire, or null to omit this action"
  type        = number
  default     = null
}

variable "noncurrent_version_expiration" {
  description = "Days to retain noncurrent object versions, or null to omit this action"
  type        = number
  default     = null
}

variable "acl" {
  description = "ACL for the S3 bucket"
  type        = string
  default     = "private"
}

variable "versioning" {
  description = "Whether to enable versioning for the S3 bucket"
  type        = bool
  default     = false
}

variable "force_destroy" {
  description = "Allow Terraform to delete a nonempty bucket and its contents on destroy"
  type        = bool
  default     = false
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
