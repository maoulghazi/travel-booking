# 1. Tell Terraform which cloud plugin (provider) to download
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# 2. Configure the AWS provider to point to your local Floci emulator instead of real AWS
provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  # Redirect S3 and DynamoDB API calls to Floci on localhost:4566
  s3_use_path_style = true
  endpoints {
    s3       = "http://localhost:4566"
    dynamodb = "http://localhost:4566"
  }
}

# 3. Resource 1: Create an S3 Bucket for storing travel receipts/tickets
resource "aws_s3_bucket" "receipts_bucket" {
  bucket = "skytravel-booking-receipts"
}

# 4. Resource 2: Create a DynamoDB Table for storing customer bookings
resource "aws_dynamodb_table" "bookings_table" {
  name         = "skytravel-bookings"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "booking_id"

  attribute {
    name = "booking_id"
    type = "S" # "S" stands for String
  }
}
