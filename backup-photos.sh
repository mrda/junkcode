#!/usr/bin/bash
#
#

SAN_URL=192.168.0.12:/volume1/photos
PHOTO_DIR=/mnt/photos
SORTED_PHOTO_DIR=/mnt/photos/sorted
S3_URL=s3://photos.the-davies.net
DUPFILE=$(mktemp /tmp/duplicates.XXXXXXXXX)

echo "Mouning master photo directory"
sudo mount -t nfs $SAN_URL $PHOTO_DIR

echo "Currently mounted filesystems:"
df -kh

echo "Checking for duplicate photos in $SORTED_PHOTO_DIR, storing the results in $DUPFILE"
~/src/junkcode/dedeups.sh $SORTED_PHOTO_DIR > $DUPFILE

if [[ $(grep 'rm' $DUPFILE | wc -l) -ne 0 ]]; then
  echo "You need to resolve duplicate photos.  See file $DUPFILE"
  exit 1
fi

echo "Syncing photos"
echo s3cmd -v sync $SORTED_PHOTO_DIR $S3_URL

echo "Unmouning master photo directory"
sudo umount $PHOTO_DIR

echo "Currently mounted filesystems:"
df

