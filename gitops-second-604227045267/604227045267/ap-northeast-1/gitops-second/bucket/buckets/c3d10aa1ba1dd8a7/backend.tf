terraform {
  backend "s3" {
    bucket = "config0-stateful-62635338"
    key    = "targets/604227045267/ap-northeast-1/gitops-second/bucket/buckets/c3d10aa1ba1dd8a7/terraform.tfstate"
    region = "ap-northeast-1"
  }
}
