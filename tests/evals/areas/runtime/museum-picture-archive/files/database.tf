resource "aws_db_instance" "archive" {
  identifier                  = "archive"
  engine                      = "postgres"
  instance_class              = "db.m7g.large"
  allocated_storage           = 400
  availability_zone           = "eu-central-1a"
  multi_az                    = false
  backup_retention_period     = 7
  manage_master_user_password = true
  username                    = "archive"
}
