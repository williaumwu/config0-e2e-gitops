"""Managed private replay stack for Run Workflow 'day1-ec2'.

Written by Config0 with the day-one code. Do not edit: the next day-one code commit
overwrites it. Every step names a folder of REPOSITORY.
DAY_ONE_CODE_COMMIT is the day-one code commit, the commit before this one;
it is history and is never rewritten. REPLAY_COMMIT is the commit the host
steps run from; replay refresh moves it to the branch's current commit.
"""

REPOSITORY = "williaumwu/config0-e2e-gitops"
DAY_ONE_CODE_COMMIT = "bbf8adee4d2671534aa2b28f73d93091162142de"
REPLAY_COMMIT = "bbf8adee4d2671534aa2b28f73d93091162142de"
STEPS = [
    {
        "depends_on": [],
        "folder": "dev101-test-570017720022/570017720022/ap-northeast-1/day1-ec2/long_apply/day1_long_apply/881837e39e500e5d",
        "kind": "terraform",
        "name": "dev101-test-570017720022/570017720022/ap-northeast-1/day1-ec2/long_apply/day1_long_apply/881837e39e500e5d"
    },
    {
        "depends_on": [],
        "folder": "dev101-test-570017720022/570017720022/ap-northeast-1/day1-ec2/server/day1_server/d4930a394c1ad61a",
        "kind": "terraform",
        "name": "dev101-test-570017720022/570017720022/ap-northeast-1/day1-ec2/server/day1_server/d4930a394c1ad61a"
    }
]


class Main(newSchedStack):

    def __init__(self, stackargs):
        newSchedStack.__init__(self, stackargs)
        self.autonomous = stackargs.get('autonomous') is True
        self.parse.add_required(key="replay_run_definition_id", types="str")
        self.parse.add_required(key="replay_run_definition_name", types="str")
        self.parse.add_required(key="owner_id", types="str")
        self.parse.add_required(key="request_id", types="str")

    def run_step_1(self):
        self.stack.init_variables()
        step = STEPS[0]
        import shlex

        parts = [
            'config0', 'gitops', 'pipeline-run',
            f"run_definition_id={self.stack.replay_run_definition_id}",
            f"run_definition_name={self.stack.replay_run_definition_name}",
            f"owner_id={self.stack.owner_id}",
            'action=apply',
            f"request_id={self.stack.request_id}",
        ]
        self.stack.add_external_cmd(
            cmd=' '.join(shlex.quote(part) for part in parts),
            role='gitops/tenant/execute',
            human_description="replay terraform: 2 folders in dependency order",
            display=True)
        return True

    def run(self):
        self.add_job("step_1")
        return self.finalize_jobs()

    def schedule(self):
        sched = self.new_schedule()
        sched.job = "step_1"
        sched.archive.run_timeout = 3600
        sched.human_description = "replay terraform pipeline"
        self.add_schedule()

        return self.get_schedules()
