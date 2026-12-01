# derry-lab-l3-reference

Reference solution for Derry Training Lab L3 (CI/CD). Every push to `main` runs the unit tests; only if they pass
does the pipeline build the container, deploy it to a throwaway Kubernetes (kind) cluster on the runner, and check
that the live app reports the exact commit that was pushed. A failing test stops the deploy.
