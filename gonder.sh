# kaynak -> main, dist -> gh-pages
set -e
R=/home/claude/lila-depo; L=/home/claude/lila; M="${1:-Güncelleme}"
cd $R; git checkout -q main 2>/dev/null || git checkout -q -b main
mkdir -p site icerik tts resim dene kabuk
for d in site icerik kabuk; do rm -rf $R/$d; cp -r $L/$d $R/$d; rm -rf $R/$d/__pycache__; done
cp $L/tts/*.py $L/tts/*.json $R/tts/; mkdir -p $R/tts/mp3; cp -u $L/tts/mp3/* $R/tts/mp3/
cp $L/dene/*.py $L/dene/*.js $L/dene/*.html $R/dene/
cp $L/{mat2,katman,parca,dilim,birles,yan,gorsel}.py $R/resim/; cp $L/{veriyaz,yayin}.py $L/gonder.sh $L/surum.txt $L/ambar.txt $R/; cp $L/kabuk/README.md $R/README.md
git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$M" || echo "kaynakta değişiklik yok"
git -c push.negotiate=true push -q -u origin main
D=/tmp/lila-yayin; [ -d $D/.git ] || { rm -rf $D; git clone -q --no-checkout $R $D; cd $D; git remote set-url origin https://github.com/Ahmet571-es/lila; git checkout -q --orphan gh-pages; git rm -rfq --cached . 2>/dev/null || true; }
cd $D; find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +; cp -r $L/dist/. $D/; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$M" || echo "yayında değişiklik yok"
git push -q -u origin gh-pages; git log --oneline | head -2
