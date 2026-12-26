terraform {
  backend "s3" {
    bucket = "config0-stateful-62635338"
    key    = "targets/570017720022/ap-northeast-1/day1-ec2/long_apply/day1_long_apply/881837e39e500e5d/terraform.tfstate"
    region = "ap-northeast-1"
  }
}
