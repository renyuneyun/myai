#!/usr/bin/env sh
# myai deploy: link first-party skills into the skill dirs of installed agents,
# and apply the portable tool config fragments.
#
# Design rules:
#   * Only directories under skills/ are deployed. Third-party skills stay
#     wherever their own installer put them and are never touched.
#   * Global instruction files (AGENTS.md, CLAUDE.md, ...) are never written:
#     they belong to the agent's owner, not to this repository.
#   * Config fragments are merged by config/apply.py, which preserves unrelated
#     keys and backs the real config up before writing.
#   * A tool is skipped unless its config directory already exists.
#   * Existing real files, real directories, and foreign symlinks are never
#     overwritten unless --force is given; then they are backed up first.
#   * Safe to re-run: links that already point here are left alone.
#   * Stale symlinks into this repo's skills/ (renamed or removed skills) are pruned.

set -eu

app=myai

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
skills_dir="$repo_dir/skills"

dry_run=0
force=0
create=0
want_tools=""

usage() {
	cat <<EOF
Usage: $(basename -- "$0") [options]

Link each skill under skills/ into the skill directory of every installed
agent, and merge config/opencode/worktree.jsonc into the global OpenCode
config. Tools whose config directory is missing are skipped by default.
Global instruction files are never modified.

Options:
  -n, --dry-run      Show what would change; change nothing.
  -f, --force        Back up a conflicting entry to <name>.bak.<timestamp>,
                     then create the link. For Codex and dsh the backup goes
                     to <skill root>/backups/skills/, outside the scanned
                     root. Also allows replacing OpenCode values or rewriting
                     JSONC.
  -c, --create       Deploy even when a tool's config directory is missing.
  -t, --tool NAME    Deploy only to this tool (opencode, claude, codex, dsh).
                     Repeatable, or comma-separated. dsh is also accepted as
                     deepseek-harness.
  -h, --help         Show this help.

Exit status: 0 on success; 1 if a conflict was left unresolved; 2 on bad usage.
EOF
}

die() {
	printf '%s: %s\n' "$app" "$1" >&2
	exit 2
}

tool_root() {
	case "$1" in
		opencode) printf '%s\n' "${XDG_CONFIG_HOME:-$HOME/.config}/opencode" ;;
		claude)   printf '%s\n' "$HOME/.claude" ;;
		codex)    printf '%s\n' "${CODEX_HOME:-$HOME/.codex}" ;;
		dsh)      printf '%s\n' "${DSH_HOME:-$HOME/.dsh}" ;;
		*)        return 1 ;;
	esac
}

tool_selected() {
	[ -z "$want_tools" ] && return 0
	case ",$want_tools," in
		*",$1,"*) return 0 ;;
	esac
	return 1
}

add_tool() {
	# Split comma-separated lists so --tool dsh,codex matches repeated
	# --tool options. Globbing is off while the value is split.
	old_ifs=$IFS
	set -f
	IFS=,
	set -- $1
	set +f
	IFS=$old_ifs
	[ $# -gt 0 ] || die "--tool needs a name"

	for name do
		case "$name" in
			'') die "--tool needs a name" ;;
			opencode|claude|codex) ;;
			dsh|deepseek-harness) name=dsh ;;
			*) die "unknown tool '$name' (expected opencode, claude, codex, or dsh)" ;;
		esac
		want_tools="${want_tools:+$want_tools,}$name"
	done
}

while [ $# -gt 0 ]; do
	case "$1" in
		-n|--dry-run) dry_run=1 ;;
		-f|--force)   force=1 ;;
		-c|--create)  create=1 ;;
		-t|--tool)
			[ $# -ge 2 ] || die "--tool needs a value"
			add_tool "$2"
			shift
			;;
		--tool=*)
			add_tool "${1#--tool=}"
			;;
		-h|--help)
			usage
			exit 0
			;;
		*)
			usage >&2
			die "unknown option '$1'"
			;;
	esac
	shift
done

[ -d "$skills_dir" ] || die "no skills directory at $skills_dir"

conflicts=0
linked=0
pruned=0
skipped=0

handle_conflict() {
	dest=$1
	src=$2
	printf 'conflict: %s exists and does not point at %s\n' "$dest" "$src" >&2

	if [ "$force" -eq 0 ]; then
		conflicts=$((conflicts + 1))
		return 0
	fi

	stamp=$(date +%Y%m%d-%H%M%S)
	backup="$dest.bak.$stamp"
	if [ "$tool" = codex ] || [ "$tool" = dsh ]; then
		# DSH names skills from frontmatter and scans every entry in a root
		# except .system, so a backup inside the root becomes a second skill.
		backup_dir="$skill_root/backups/skills"
		[ "$dry_run" -eq 1 ] || mkdir -p -- "$backup_dir"
		backup="$backup_dir/${dest##*/}.bak.$stamp"
	fi

	if [ "$dry_run" -eq 1 ]; then
		printf '  would move %s -> %s and link to %s\n' "$dest" "$backup" "$src"
	else
		mv -- "$dest" "$backup"
		ln -s -- "$src" "$dest"
		printf '  backed up to %s and linked\n' "$backup"
	fi
	linked=$((linked + 1))
}

link_entry() {
	src=$1
	dest=$2
	label=$3

	if [ -L "$dest" ]; then
		target=$(readlink -- "$dest" || true)
		if [ "$target" = "$src" ]; then
			printf 'ok   %s (already linked)\n' "$label"
			skipped=$((skipped + 1))
			return 0
		fi
		case "$target" in
			"$repo_dir"/*)
				# A link into this repo that has gone stale (renamed or
				# removed entry). Ours to repair.
				if [ "$dry_run" -eq 1 ]; then
					printf '  would relink %s -> %s\n' "$dest" "$src"
				else
					ln -sfn -- "$src" "$dest"
					printf 'link %s (relinked)\n' "$label"
				fi
				linked=$((linked + 1))
				return 0
				;;
		esac
		handle_conflict "$dest" "$src"
		return 0
	fi

	if [ -e "$dest" ]; then
		handle_conflict "$dest" "$src"
		return 0
	fi

	if [ "$dry_run" -eq 1 ]; then
		printf '  would link %s -> %s\n' "$dest" "$src"
	else
		ln -s -- "$src" "$dest"
		printf 'link %s\n' "$label"
	fi
	linked=$((linked + 1))
}

prune_stale_links() {
	dest_dir=$1

	for entry in "$dest_dir"/*; do
		[ -L "$entry" ] || continue
		target=$(readlink -- "$entry" || true)
		case "$target" in
			"$skills_dir"/*) ;;
			*) continue ;;
		esac
		# Only remove links whose target is gone: those were created by
		# this script and became stale after a skill was renamed or removed.
		if [ -e "$entry" ]; then
			continue
		fi

		name=${entry##*/}
		if [ "$dry_run" -eq 1 ]; then
			printf '  would prune %s (stale link -> %s)\n' "$dest_dir/$name" "$target"
		else
			rm -- "$entry"
			printf 'prune %s (stale link -> %s)\n' "$name" "$target"
		fi
		pruned=$((pruned + 1))
	done
}

deploy_tool() {
	tool=$1
	root=$(tool_root "$tool") || return 0
	if [ ! -d "$root" ] && [ "$create" -eq 0 ]; then
		printf 'skip %s: %s not found\n' "$tool" "$root"
		return 0
	fi

	skill_root="$root"
	if [ "$tool" = codex ]; then
		skill_root="$HOME/.agents"
	fi
	dest_dir="$skill_root/skills"
	if [ ! -d "$skill_root" ]; then
		printf 'create %s\n' "$skill_root"
	fi
	if [ ! -d "$dest_dir" ]; then
		[ "$dry_run" -eq 1 ] || mkdir -p -- "$dest_dir"
	fi

	printf '== %s -> %s\n' "$tool" "$dest_dir"

	for src in "$skills_dir"/*; do
		[ -d "$src" ] || continue

		name=$(basename -- "$src")

		if [ ! -f "$src/SKILL.md" ]; then
			printf 'skip %s: no SKILL.md\n' "$name"
			skipped=$((skipped + 1))
			continue
		fi

		link_entry "$src" "$dest_dir/$name" "$name"
	done

	prune_stale_links "$dest_dir"
}

deploy_config() {
	apply="$repo_dir/config/apply.py"
	[ -f "$apply" ] || return 0

	if ! command -v python3 >/dev/null 2>&1; then
		printf 'skip opencode config: python3 not found\n'
		skipped=$((skipped + 1))
		return 0
	fi

	printf '== opencode config -> %s\n' \
		"${XDG_CONFIG_HOME:-$HOME/.config}/opencode"

	if [ "$dry_run" -eq 1 ]; then set -- --dry-run; else set --; fi
	if [ "$force" -eq 1 ]; then set -- "$@" --force; fi
	if [ "$create" -eq 1 ]; then set -- "$@" --create; fi

	status=0
	python3 "$apply" "$@" || status=$?
	case "$status" in
		0) ;;
		1) conflicts=$((conflicts + 1)) ;;
		*) die "config/apply.py failed (exit $status)" ;;
	esac
}

for tool in opencode claude codex dsh; do
	if tool_selected "$tool"; then
		deploy_tool "$tool"
		if [ "$tool" = opencode ]; then
			deploy_config
		fi
	fi
done

if [ "$dry_run" -eq 1 ]; then
	printf '\n%s: dry run — %s link action(s) planned, %s stale link(s) to prune, %s already ok/skipped' "$app" "$linked" "$pruned" "$skipped"
else
	printf '\n%s: %s linked, %s pruned, %s already ok/skipped' "$app" "$linked" "$pruned" "$skipped"
fi
if [ "$conflicts" -gt 0 ]; then
	printf '\n%s: %s unresolved conflict(s)\n' "$app" "$conflicts" >&2
	printf 'Handle the conflicts manually, or re-run with --force to back them up.\n' >&2
	exit 1
fi
printf '\n'
