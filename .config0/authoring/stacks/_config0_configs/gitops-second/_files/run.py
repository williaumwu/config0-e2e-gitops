"""Managed private replay stack for project 'gitops-second'.

Written by Config0 with the day-one code. Do not edit: the next day-one code commit
overwrites it. Every step names a folder of REPOSITORY.
DAY_ONE_CODE_COMMIT is the day-one code commit, the commit before this one;
it is history and is never rewritten. REPLAY_COMMIT is the commit the host
steps run from; replay refresh moves it to the branch's current commit.
"""

REPOSITORY = "williaumwu/config0-e2e-gitops"
DAY_ONE_CODE_COMMIT = "3804ed2631986d8be394f007cfca197f0ae4d2af"
REPLAY_COMMIT = "3804ed2631986d8be394f007cfca197f0ae4d2af"
STEPS = [
    {
        "depends_on": [],
        "folder": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/vpc_simple/5f7525a8d8d1e5f6",
        "kind": "terraform",
        "name": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/vpc_simple/5f7525a8d8d1e5f6"
    },
    {
        "depends_on": [
            "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/vpc_simple/5f7525a8d8d1e5f6"
        ],
        "folder": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/sg_3tier/8777a29a34499472",
        "kind": "terraform",
        "name": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/sg_3tier/8777a29a34499472"
    },
    {
        "depends_on": [
            "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/vpc/sg_3tier/8777a29a34499472"
        ],
        "folder": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/bucket/buckets/c3d10aa1ba1dd8a7",
        "kind": "terraform",
        "name": "gitops-second-604227045267/604227045267/ap-northeast-1/gitops-second/bucket/buckets/c3d10aa1ba1dd8a7"
    }
]


class Main(newSchedStack):

    def __init__(self, stackargs):
        newSchedStack.__init__(self, stackargs)
        self.autonomous = stackargs.get('autonomous') is True
        self.parse.add_required(key="replay_project_id", types="str")
        self.parse.add_required(key="replay_project_name", types="str")
        self.parse.add_required(key="owner_id", types="str")
        self.parse.add_required(key="request_id", types="str")

    def run_step_1(self):
        self.stack.init_variables()
        step = STEPS[0]
        import shlex

        parts = [
            'config0', 'gitops', 'pipeline-run',
            f"project_id={self.stack.replay_project_id}",
            f"project_name={self.stack.replay_project_name}",
            f"owner_id={self.stack.owner_id}",
            'action=apply',
            f"request_id={self.stack.request_id}",
        ]
        self.stack.add_external_cmd(
            cmd=' '.join(shlex.quote(part) for part in parts),
            role='gitops/tenant/execute',
            human_description="replay terraform: 3 folders in dependency order",
            display=True)
        return True

    def run(self):
        self.add_job("step_1")
        return self.finalize_jobs()

    def schedule(self):
        sched = self.new_schedule()
        sched.job = "step_1"
        sched.archive.timeout = 4800
        sched.human_description = "replay terraform pipeline"
        self.add_schedule()

        return self.get_schedules()
