#!/bin/bash
#

[[ -z "$DEBUG" ]] && DEBUG=0


check_dups()
{
    F1="$1"
    F2="$2"
    diff "$F1" "$F2" >& /dev/null
    if [[ $? -eq 0 ]]; then
        printf "rm \"$F1\" # File to keep: \"$F2\"\n"
    else
        printf "# *** These files aren't duplicates as expected \"$F1\" \"$F2\"\n"
    fi
}



HASHFILE=$(mktemp /tmp/find-dups-hashes.XXXXXXXXX)
for ARG in "$@"; do
    [[ $DEBUG -eq 1 ]] && printf "Processing argument: $ARG\n"

    COUNT=0
    while IFS= read -d $'\0' -r ELEM ; do
        if [[ -f "$ELEM" ]]; then
            #COUNT=${COUNT}+1
            #echo -n '.'
            [[ $DEBUG -eq 1 ]] && printf "Processing file $ELEM\n"
            md5sum "$ELEM" >> $HASHFILE
        elif [[ -d $ELEM ]]; then
            [[ $DEBUG -eq 0 ]] && printf "# Looking in directory $ELEM for duplicates\n"
        fi
    done < <(find $ARG -print0)

    #[[ $DEBUG -eq 0 ]] && printf "\nProcessed $COUNT files\n"

    sort $HASHFILE | uniq -Dw32 | while read HASH FILE; do
        if [[ "${PREV_HASH}" == "${HASH}" ]]; then
            check_dups "$PREV_FILE" "$FILE"
        fi
        PREV_HASH="${HASH}"
        PREV_FILE="${FILE}"
    done

done

