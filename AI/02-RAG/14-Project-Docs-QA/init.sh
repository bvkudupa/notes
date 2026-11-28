#!/usr/bin/env bash
set -e
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "$script_dir/docs" "$script_dir/docsbot"
cat > "$script_dir/docs/deploys.md" <<'DOC'
# Deploys

The web app deploys to production every Monday and Thursday at
14:00 UTC. A deploy is started with the ship command from the main
branch. Rollbacks re-deploy the previous tagged release and take
about five minutes.
DOC
cat > "$script_dir/docs/backups.md" <<'DOC'
# Backups

Database backups run every night at 03:00 and are stored for 45
days. Restoring a backup is done with the restore tool and needs
approval from the data team.
DOC
cat > "$script_dir/docs/access.md" <<'DOC'
# Access

Production access requires a hardware security key. New engineers
request access through the platform portal, and approval takes two
working days.
DOC
cat > "$script_dir/docs/incidents.md" <<'DOC'
# Incidents

Incidents are declared in the incident channel with the declare
command. Every incident gets a review meeting within one week of
being resolved.
DOC
echo "Seeded $script_dir/docs with 4 markdown files."