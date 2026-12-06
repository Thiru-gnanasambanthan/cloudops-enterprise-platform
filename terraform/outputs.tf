output "vpc_id" {
  value = aws_vpc.main.id
}

output "ec2_public_ip" {
  value = aws_instance.web.public_ip
}

output "s3_bucket_name" {
  value = aws_s3_bucket.archive.bucket
}

output "lambda_function_name" {
  value = aws_lambda_function.processor.function_name
}
