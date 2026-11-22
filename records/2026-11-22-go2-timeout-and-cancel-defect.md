# Hosted physical timeout and the first active cancellation

GPT-6 Luna used the owner's local Hub profile and the native SDK to start each
Task. The timeout used project revision
`81f3f7175e255f296de979dcb6cee58f23075bf072616b246ec147e37a8ebbd9`.
This qualification branch limits each navigation request to 200 physics steps.
The controller and runtime matched the [successful mission](2026-11-22-go2-hosted-first-mission.md).

## The physical timeout was reported and retained

Admission took 9.681 s. Task `gtr_EelZv4AUTLmehCLyYklUIJzYGZscWMhrw_h2NrOTP_c`
started at 00:25:08.788 UTC and reported failure at 00:26:29.663 UTC. The
public failure code was `mission_failed`. Its details contained the report
URI for Artifact `01a200a5-b158-7863-9f00-60f692885c1e`.

Go2 spent 200 steps on A, ended 1.6784 m from the station and accumulated
zero holding steps. Rhai never issued another leg. Native Axionomy readback
reached the recorded point after two transitions, with all three visited
balances zero and physics-steps equal to 200. The worker exited successfully.
The report had 20,607 bytes and SHA-256
`97c657ec5758ab843df0d2cf388213fb67f889112d40d6e91c69afce3e453f86`.
The 143,360-byte semantic snapshot had SHA-256
`14ae3e517ac762d1813b49d3be28417885d4c66b8fffdbfeac2544bcc0999a58`.

## The first active cancellation did not settle

A second normal-budget Task on the original pinned project was
`gtr_w_RmFAiBjUZsrN-6XHL6CzTfboWtBUpQsNvEsw1nY_c`, invocation
`01a200a9-03ca-7023-a7cf-0c1ab143aae1`. The GPU worker logged its
controller binding and CUDA graph. The native cancellation call took 1.492 s
and Hub reported `Cancelling` at 00:31:11.539 UTC. Three minutes of polling
found it still in that state. The Python worker remained alive, using 548 MiB
of GPU memory, and the owner had no final report. This attempt failed N4.

The factory process tree showed the worker as PID 10156, PPID 103, with the
Rust server as its direct parent. The server's termination code ignored the
error from signalling the process group and then waited indefinitely with
worker stdin open. OpenShell explicitly refuses process-group signals in the
workload. The scoped recovery used OpenShell's operator stop/start for the
simulation sandbox. Recovery by an operator does not qualify Task cancellation.
