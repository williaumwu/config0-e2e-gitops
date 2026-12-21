terraform {
  backend "s3" {
    bucket = "config0-stateful-62635338"
    key    = "targets/604227045267/ap-northeast-1/gitops-second/vpc/sg_3tier/8777a29a34499472/terraform.tfstate"
    region = "ap-northeast-1"
  }
}
