terraform {
  backend "s3" {
    bucket = "config0-stateful-62635338"
    key    = "targets/570017720022/ap-northeast-1/day1-ec2/server/day1_server/d4930a394c1ad61a/terraform.tfstate"
    region = "ap-northeast-1"
  }
}
