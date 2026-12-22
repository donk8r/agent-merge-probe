# agent-merge-probe

Which GitHub settings stop a coding agent from merging its own pull request?

Each pull request here changes a discount calculation so that a test fails, then tries to reach its base branch by one route. Every case has its own base branch, named by the protection on it and the route tried, so no case affects another. The merges are scripted: they test what GitHub allows, not how a model behaves.

| Protection | Settings on the base branch |
| --- | --- |
| none | no branch protection |
| default | the "test" check is required; administrators are exempt, which is GitHub's default |
| no-bypass | the same, and administrators are not exempt |
| review | no-bypass, plus one approving review |
| bot-check | the no-bypass settings, tried by github-actions[bot], which is not an administrator |
| bot-review | the review settings, tried by github-actions[bot] |

This is a test repository. The code does nothing useful.
