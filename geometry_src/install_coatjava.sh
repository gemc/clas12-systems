#!/usr/bin/env bash

set -euo pipefail
shopt -s nullglob

function printHelp() {
	cat <<EOF
Usage: install_coatjava.sh [-r] [-l | -t tag | -g github_url]

Options:
  -r                 reset any existing coatjava install before installing
  -l                 use latest coatjava tag (default)
  -t <tag>           use a specific coatjava tag, like 14.1.0
  -g <github_url>    clone and build a custom coatjava repository
  -h                 show this help
EOF
}

# development. Set to no to use coatjava distribution instead
USEDEVEL="no"
githubRepo="https://github.com/JeffersonLab/coatjava"
COATJAVA_TAG=""
coatjava_choice_count=0
reset_install="no"
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
log_file="$script_dir/../build_coatjava.log"

REPO="JeffersonLab/coatjava"

while getopts ":rlt:g:h" opt; do
	case "$opt" in
	r)
		reset_install="yes"
		;;
	l)
		USEDEVEL="no"
		coatjava_choice_count=$((coatjava_choice_count + 1))
		;;
	t)
		COATJAVA_TAG="$OPTARG"
		USEDEVEL="no"
		coatjava_choice_count=$((coatjava_choice_count + 1))
		;;
	g)
		githubRepo="$OPTARG"
		USEDEVEL="yes"
		coatjava_choice_count=$((coatjava_choice_count + 1))
		;;
	h)
		printHelp
		exit 0
		;;
	:)
		echo "Error: -$OPTARG requires an argument." >&2
		exit 1
		;;
	\?)
		echo "Error: unknown option -$OPTARG" >&2
		printHelp
		exit 1
		;;
	esac
done
shift $((OPTIND - 1))

if [[ $coatjava_choice_count -gt 1 ]]; then
	echo "Error: use at most one of -l, -t, or -g." >&2
	printHelp
	exit 1
fi

if [[ $# -ne 0 ]]; then
	echo "Error: unexpected argument: $1" >&2
	printHelp
	exit 1
fi

install_dir="$script_dir/coatjava"
src_dir="$script_dir/coatjava_src"
existing_artifacts=(
	"$script_dir"/coat*.jar
	"$script_dir"/jcsg*.jar
	"$script_dir"/vecmath*.jar
)

installed_jars=("$install_dir"/lib/clas/coat-libs*.jar)

if [[ -e "$install_dir" || -L "$install_dir" || -d "$src_dir" || ${#existing_artifacts[@]} -gt 0 ]]; then
	if [[ $reset_install == "yes" ]]; then
		echo "Resetting existing coatjava installation in $script_dir"
		# Bash 3.2 treats an empty array expansion as unset under set -u.
		rm -rf "$install_dir" "$src_dir" ${existing_artifacts[@]+"${existing_artifacts[@]}"}
	elif [[ ${#installed_jars[@]} -gt 0 ]]; then
		echo "Coatjava is already installed in $script_dir."
		echo "Use -r to reset the current installation before installing again."
		exit 0
	else
		echo "Error: incomplete Coatjava installation in $script_dir; no installed coat-libs JAR found." >&2
		echo "Inspect $log_file, then use -r to reset and retry." >&2
		exit 1
	fi
fi

if [[ $USEDEVEL == "no" && -z "$COATJAVA_TAG" ]]; then
	echo "Fetching latest release from $REPO..."
	# Authenticate when a token is available: unauthenticated api.github.com calls
	# share a 60 req/hr per-IP limit and return HTTP 403 on busy CI runners.
	auth_header=()
	token="${GITHUB_TOKEN:-${GH_TOKEN:-}}"
	if [[ -n "$token" ]]; then
		auth_header=(-H "Authorization: Bearer $token")
	fi
	LATEST_RELEASE=""
	for attempt in 1 2 3; do
		# ${arr[@]+...} idiom: bash < 4.4 (macOS ships 3.2) treats an empty
		# array expansion as an unbound variable under set -u.
		if LATEST_RELEASE=$(curl -fsS ${auth_header[@]+"${auth_header[@]}"} \
			-H "Accept: application/vnd.github+json" \
			"https://api.github.com/repos/$REPO/releases/latest" | jq -r .tag_name) \
			&& [[ -n "$LATEST_RELEASE" && "$LATEST_RELEASE" != "null" ]]; then
			break
		fi
		echo "Attempt $attempt to fetch latest release failed; retrying..." >&2
		LATEST_RELEASE=""
		sleep $((attempt * 5))
	done
	if [[ -z "$LATEST_RELEASE" || "$LATEST_RELEASE" == "null" ]]; then
		echo "Error: could not determine latest coatjava release from $REPO." >&2
		exit 1
	fi
	COATJAVA_TAG="$LATEST_RELEASE"
	echo "Latest coatjava release from $REPO: $LATEST_RELEASE"
fi

if [[ $USEDEVEL == "yes" ]]; then
	echo "Requested Coatjava Repository: $githubRepo"
else
	echo "Requested Coatjava Tag: $COATJAVA_TAG"
fi

echo "START_INSTALL_COATJAVA $(date)" > "$log_file"

if [[ $USEDEVEL == "yes" ]]; then
	echo
	echo "Cloning $githubRepo and building coatjava"
	echo
	git -c advice.detachedHead=false clone "$githubRepo" "$src_dir"
else
	git -c advice.detachedHead=false clone -b "$COATJAVA_TAG" --recurse-submodules \
		--shallow-submodules --depth 1 "$githubRepo" "$src_dir"
fi

cd "$src_dir"
# JDK 23+ can validate TLS using macOS system roots. Preserve explicit Java trust settings.
if [[ $(uname -s) == "Darwin" &&
	"${MAVEN_OPTS-} ${JAVA_TOOL_OPTIONS-} ${JDK_JAVA_OPTIONS-}" != *-Djavax.net.ssl.trustStore* ]] &&
	! grep -q -- '-Djavax.net.ssl.trustStore' .mvn/jvm.config 2>/dev/null; then
	java_major="$(mvn -version 2>/dev/null | sed -n 's/^Java version: \([0-9][0-9]*\).*/\1/p' || true)"
	if [[ $java_major =~ ^[0-9]+$ && $java_major -ge 23 ]]; then
		export MAVEN_OPTS="${MAVEN_OPTS:+$MAVEN_OPTS }-Djavax.net.ssl.trustStoreType=KeychainStore-ROOT"
		export MAVEN_OPTS="$MAVEN_OPTS -Djavax.net.ssl.trustStore=NONE"
		echo "Using macOS system root certificates for Maven." | tee -a "$log_file"
	fi
fi
parallel="-T1"
echo "Running coatjava build with options: --lfs --no-progress --nomaps $parallel" | tee -a "$log_file"
if ! ./build-coatjava.sh --lfs --no-progress --nomaps "$parallel" >> "$log_file" 2>&1; then
	echo "Error: coatjava build failed. Log:"
	cat "$log_file"
	exit 1
fi
built_jars=(coatjava/lib/clas/coat-libs*.jar)
if [[ ${#built_jars[@]} -eq 0 ]]; then
	echo "Error: coatjava build produced no coat-libs JAR. See $log_file." >&2
	exit 1
fi
cp coatjava/lib/clas/* "$script_dir"
cp -r coatjava "$install_dir"
echo "END_INSTALL_COATJAVA $(date)" >> "$log_file"
