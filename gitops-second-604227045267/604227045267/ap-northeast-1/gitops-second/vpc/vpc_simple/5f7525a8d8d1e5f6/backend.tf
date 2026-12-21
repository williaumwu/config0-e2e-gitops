terraform {
  backend "s3" {
    bucket = "config0-stateful-62635338"
    key    = "targets/604227045267/ap-northeast-1/gitops-second/vpc/vpc_simple/5f7525a8d8d1e5f6/terraform.tfstate"
    region = "ap-northeast-1"
  }
}
