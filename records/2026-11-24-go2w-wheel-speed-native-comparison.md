# Go2W ran two GPU updates with the proposed wheel-speed penalty

Two native learners ran on the reference GPU. Both used the same Go2W model, seed 17, 4,096 environments, two optimizer updates and a 20% standing-command fraction. The treatment activated Robot Lab’s existing wheel-speed penalty at −0.01. Every other active reward weight matched the control.

| Native learner | Updates | Learner time | Wall time | Checkpoint SHA-256 |
|---|---:|---:|---:|---|
| Explicit zero | 2 | 31.613 s | 95.933 s | `0c1f432bc07e2182c4ffbc916f447f69062eeb2ee32769f7c1923d1ad02190ce` |
| Weight −0.01 | 2 | 30.937 s | 94.660 s | `638fd8f5ea837f0e6ec7ef929e55b67eaf7bf294f1685924786a4808e73e9f03` |

GPT-6.1 Sol prepared the comparison. Its first configuration check could not compare a Python slice. The corrected comparator preserves its start, stop and step. The worker and its training settings stayed the same. GPT-6 Luna ran twelve offline fixtures, checked the pinned package, constructed the three native configurations, then ran the two GPU learners sequentially. The complete constructed configuration had the same digest with the parameter omitted and set to zero. Only explicit zero and −0.01 ran on the GPU.

The worker initialized the registered `RobotLab-Isaac-Velocity-Flat-Unitree-Go2W-v0` environment on Newton/MuJoCo Warp, with a native flat plane, 16 actions and 57 observations. The measured configuration had a 5 ms physics step, four physics steps per policy action and 24 policy actions per environment per optimizer update. Each learner initialized, trained and shut down with exit code zero. The native worker strictly reloaded each checkpoint. GPT-6 Astra independently hashed both original checkpoint files from the returned archive. Each contained 4,720,581 bytes.

| Input or output | Identity |
|---|---|
| Worker source | `acbd0514166c6570cf99b9efa38c6a71f8a0bffd` |
| Registry image manifest | `sha256:8c3c523292d12d39484431180e4a2a8d9d408cdf27d9061c53823c412c70d5fc` |
| Local image configuration | `sha256:c46008783f690aea84613ecbb219e6b64252181bf2d669f9c5f05996da1bb69c` |
| Go2W URDF | `f14b0b534ac101b30f6ea6f193bf7bff8dfd471d8ba4e112c1d6d2eb2ef07d72` |
| Installed native reward function source | `bf7c577e4d5ce40947dfc1166e9585fedf5ae19ef2ae6305a0983792403a2c37` |
| Control invocation | `4789a0a4-0854-47c7-a30e-15a591e9785a` |
| Treatment invocation | `231e6fff-2abb-4961-9d74-a397eab7da96` |
| Export of component receipts and both original checkpoints | 8,678,493 bytes, SHA-256 `2f97062fbe0c9bd120451d2b68396b41d6df9883106963685be7a62b2fb6e806` |

The reference host retains the component output under `/home/rozgo/k3s-builds/robot-wars-20261124/go2w-wheel-two-arm-acbd051-slice-proof/arm-run-20261124T204446Z`. The archive contains the worker protocol, training readiness, measured updates, configuration comparison and original checkpoints.

This check used the worker’s private protocol. Hosted Rhai source admission, full training and the independent hold evaluation each require their own run. Both comparison checkpoints are diagnostic. The current controller’s four measured hold distances still exceed the 12 cm criterion. [Earlier hold measurements](2026-11-24-go2w-commands-wheel-motion-during-the-hold.md)
