"""Managed private replay stack for Run Workflow 'day2-host'.

Written by Config0 with the day-one code. Do not edit: the next day-one code commit
overwrites it. Every step names a folder of REPOSITORY.
DAY_ONE_CODE_COMMIT is the day-one code commit, the commit before this one;
it is history and is never rewritten. REPLAY_COMMIT is the commit the host
steps run from; replay refresh moves it to the branch's current commit.
"""

REPOSITORY = "williaumwu/config0-e2e-gitops"
DAY_ONE_CODE_COMMIT = "7f3cf1c88edab2c7596bc2e1e1494394a2fd2aa6"
REPLAY_COMMIT = "7f3cf1c88edab2c7596bc2e1e1494394a2fd2aa6"
STEPS = [
    {
        "depends_on": [],
        "folder": "dev101-test-570017720022/570017720022/ap-northeast-1/day2-host/mixed/day2_group/5922b152e32d9ae9",
        "kind": "terraform",
        "name": "dev101-test-570017720022/570017720022/ap-northeast-1/day2-host/mixed/day2_group/5922b152e32d9ae9"
    },
    {
        "depends_on": [
            "dev101-test-570017720022/570017720022/ap-northeast-1/day2-host/mixed/day2_group/5922b152e32d9ae9"
        ],
        "folder": "dev101-test-570017720022/570017720022/ap-northeast-1/day2-host/mixed/ansible/ssm-host-docker-01/day2_marker",
        "folder_sha256": "902234fae034986f43528411865052841614e9601dd7b6110a0b5e679cc22dfe",
        "host_groups": [
            "github::::williaumwu:::config0_yamls_repos::day2_marker:1"
        ],
        "install_name": "ap-northeast-1",
        "kind": "ssm_ec2_exec",
        "name": "mixed:williaumwu_hydk9n:2a1cb0e3",
        "operation_file": ".config0/operations/001.json",
        "operation_file_sha256": "4c4fab5993dffc5e49c334c8d1bc5bf57e7c8ad1756e4b5dc862254609e5f70f",
        "runtime_inputs": {
            "ANS_VAR_exec_ymls": "marker.yml",
            "METHOD": "create"
        },
        "target": "ssm-host-docker-01",
        "workspace_id": "rhadrnhj9a"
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
            human_description="replay terraform: 1 folders in dependency order",
            display=True)
        return True

    def run_step_2(self):
        self.stack.init_variables()
        step = STEPS[1]
        import base64
        import json
        import shlex

        env_vars = dict(step.get('runtime_inputs') or {})
        for env_name, ref in (step.get('secret_refs') or {}).items():
            env_vars[env_name] = f"secret:::{ref['name']}"
        # The host order builds its package from this folder at
        # REPLAY_COMMIT, never from the published execgroups' blobs.
        gitops_source = {
            'repository': REPOSITORY,
            'replay_commit': REPLAY_COMMIT,
            'folder': step['folder'],
            'operation_file': step['operation_file'],
            'operation_file_sha256': step['operation_file_sha256'],
            'folder_sha256': step['folder_sha256'],
        }
        intended = json.dumps({
            'command': 'orders add host',
            'hostname': step['target'],
            'groups': step['host_groups'],
            'workspace_id': step.get('workspace_id') or '',
            'install_name': step.get('install_name') or '',
            'env_vars': env_vars,
            'secret_refs': step.get('secret_refs') or {},
            'gitops_source': gitops_source,
        }, sort_keys=True, separators=(',', ':'))
        runtime_inputs = dict(step.get('runtime_inputs') or {})
        playbooks = [value.strip() for value in runtime_inputs.get('ANS_VAR_exec_ymls', '').split(',') if value.strip()]
        secret_references = {name: ref['name'] for name, ref in (step.get('secret_refs') or {}).items()}
        checkpoint = base64.urlsafe_b64encode(json.dumps({
            'folder': step['folder'],
            'day_one_code_commit': DAY_ONE_CODE_COMMIT,
            'replay_commit': REPLAY_COMMIT,
            'operation_file': step['operation_file'],
            'operation_file_sha256': step['operation_file_sha256'],
            'playbooks': playbooks,
            'runtime_inputs': runtime_inputs,
            'secret_references': secret_references,
            'target_hosts': [step['target']],
            'intended_command': intended,
        }, sort_keys=True).encode()).decode()
        parts = [
            'config0', 'gitops', 'host-approval',
            f"run_definition_id={self.stack.replay_run_definition_id}",
            f"request_id={self.stack.request_id}",
            f"step_name={step['name']}",
            f'checkpoint_b64={checkpoint}',
        ]
        self.stack.add_external_cmd(
            cmd=' '.join(shlex.quote(part) for part in parts),
            role='gitops/tenant/execute',
            human_description=f"replay host approval: {step['name']}",
            display=True)
        self.stack.add_groups_to_host(
            step['target'], step['host_groups'],
            env_vars=env_vars,
            workspace_id=step.get('workspace_id') or None,
            install_name=step.get('install_name') or None,
            secret_refs=step.get('secret_refs') or None,
            gitops_source=gitops_source,
            human_description=f"replay host order: {step['name']}")
        return True

    def run(self):
        self.add_job("step_1")
        self.add_job("step_2")
        return self.finalize_jobs()

    def schedule(self):
        sched = self.new_schedule()
        sched.job = "step_1"
        sched.archive.run_timeout = 3600
        sched.human_description = "replay terraform pipeline"
        sched.on_success = ["step_2"]
        self.add_schedule()

        sched = self.new_schedule()
        sched.job = "step_2"
        sched.archive.run_timeout = 1500
        sched.human_description = "replay ssm_ec2_exec mixed:williaumwu_hydk9n:2a1cb0e3"
        self.add_schedule()

        return self.get_schedules()
