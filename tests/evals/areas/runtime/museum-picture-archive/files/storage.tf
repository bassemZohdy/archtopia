provider "aws" {
  region = "eu-central-1"
}

provider "aws" {
  alias  = "copy"
  region = "us-east-1"
}

resource "aws_s3_bucket" "pictures" {
  bucket = "museum-pictures"
}

resource "aws_s3_bucket" "pictures_copy" {
  provider = aws.copy
  bucket   = "museum-pictures-copy"
}

resource "aws_s3_bucket_replication_configuration" "pictures" {
  bucket = aws_s3_bucket.pictures.id
  role   = aws_iam_role.replication.arn

  rule {
    id     = "all"
    status = "Enabled"
    destination {
      bucket = aws_s3_bucket.pictures_copy.arn
    }
  }
}
