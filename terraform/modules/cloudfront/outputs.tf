output "frontend_distribution_id" {
  value = aws_cloudfront_distribution.frontend.id
}

output "frontend_distribution_arn" {
  value = aws_cloudfront_distribution.frontend.arn
}

output "frontend_distribution_domain" {
  value = aws_cloudfront_distribution.frontend.domain_name
}

output "frontend_oac_arn" {
  value = aws_cloudfront_origin_access_control.frontend.arn
}

output "images_distribution_id" {
  value = aws_cloudfront_distribution.images.id
}

output "images_distribution_arn" {
  value = aws_cloudfront_distribution.images.arn
}

output "images_distribution_domain" {
  value = aws_cloudfront_distribution.images.domain_name
}

output "images_oac_arn" {
  value = aws_cloudfront_origin_access_control.images.arn
}

output "security_headers_policy_id" {
  value = aws_cloudfront_response_headers_policy.security.id
}
