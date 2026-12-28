# lembar semua langkah: tiap baris 6 langkah, tiap langkah p .35 dan .7
f(){ id=$1; n=$2; V=(); for i in $(seq 0 $((n-1))); do V+=("$i.35,25,5,-.5,2.6" "$i.7,25,5,-.5,2.6"); done; node gerak/lihat.mjs $id /tmp/sm_$id.png 8 250 "${V[@]}" 2>&1 | grep -v "^$" | head -3 | cut -c1-200; }
export -f f
for a in "$@"; do echo $a; done | xargs -P 2 -I{} bash -c 'IFS=: read a b <<< "{}"; f $a $b'
