output "arn" {
  description = "ARN of the S3 bucket"
  value       = aws_s3_bucket.default.arn
}
