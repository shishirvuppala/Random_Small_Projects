
for ((i=100; i>0; i--))
do
	folder="uzipped_$i"
	zipfile=$(find . -name "$i.zip")
	mkdir -p "$folder"
	unzip -q "$zipfile" -d "$folder"
	echo "Unzipper to $folder"
done
