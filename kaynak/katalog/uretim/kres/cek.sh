cd ~/yeni/kres; P=~/bpy-ortam/bin/python; mkdir -p k/genis k/dik k/durak-genis-t k/durak-dik-t
DU=$(python3 -c "print(' '.join(f'{8+i/6:.3f}' for i in (2,7,14,22,28,36,45,55)))")
KA=$(python3 -c "print(' '.join(f'{8+i/6:.3f}' for i in range(61)))")
r(){ b=$1; d=$2; px=$3; n=$4; kac=$5; shift 5; L=(); for t in $@; do f=$(printf %.3f $t); [ -f $d/$f.png ] || L+=($t); done; while [ ${#L[@]} -gt 0 ]; do X=$(IFS=,; echo "${L[*]:0:$kac}"); L=("${L[@]:$kac}"); $P film.py $b $d $px $n $X 2>&1 | grep --line-buffered -E "@@|rror:"; done; }
r genis k/durak-genis-t 1920 13 4 $DU; r dik k/durak-dik-t 1080 13 4 $DU; r genis k/genis 1200 9 16 $KA; r dik k/dik 640 9 16 $KA; echo BITTI
