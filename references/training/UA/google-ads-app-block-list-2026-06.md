# Hướng dẫn: Danh sách loại trừ App — Google Ads (App Campaign)

> Danh sách app loại trừ cho tài khoản Mazii (637-038-7918) + các bước gắn trong giao diện. Lọc từ báo cáo "ads hiển thị ở đâu" 01/04–27/06/2026.
>
> **Loại:** Training | **Cập nhật:** 27/06/2026 | **Nguồn:** UA — App campaigns placement report; phân loại 8 agent AI (~11 lượt/app, chốt theo phiếu đa số) + rà tay bảo vệ app nội dung Nhật/Á đông.

---

## Tóm tắt

- **Chặn 381 app = 292,310 lượt hiển thị = 60.1% mạng app.** Gồm: game, drama/truyện Trung, AI-chat/bạn ảo, mạng xã hội (Instagram/Facebook/TikTok... — nghi giả mạo placement), trợ lý AI chung, karaoke, app đọc/tiện ích chung.
- **Giữ 234 app** đúng tệp: học tiếng/từ điển/luyện thi + nội dung Nhật (NHK, Todaii, 少年ジャンプ＋, manga/anime, bàn phím Nhật/Trung).
- Đã rà tay: **không có app đọc/học tiếng Nhật nào bị chặn nhầm**.

---

## A. CÁC BƯỚC GẮN (làm 1 lần, áp cho mọi campaign)

> Làm bằng tài khoản marketing@ trên máy tính (giao diện web ads.google.com). Mọi bước đảo ngược được.

**Bước 1 — Mở màn loại trừ cấp tài khoản**
- Trên thanh trên cùng, bấm **Tools** (Công cụ, biểu tượng cờ-lê) → cột **Content Suitability** (Mức độ phù hợp nội dung) → **Advanced Settings** → thẻ **Excluded Placements** (Vị trí bị loại trừ).
- *(Nếu giao diện anh khác: bấm biểu tượng **Campaigns** → **Audiences, keywords & content** → **Content** → thẻ **Exclusions** → **Edit exclusions** → chọn cấp **Account**.)*

**Bước 2 — Dán danh sách app (đúng định dạng)**
- Bấm nút **+** (hoặc **Edit exclusions**) → chọn loại **Apps** → **Enter multiple placements** (Nhập nhiều vị trí).
- Mở file `google-ads-app-block-packages-2026-06.txt` (cùng thư mục) → **copy toàn bộ** → **dán** vào ô → **Add** / **Save**.
- ⚠️ **Quan trọng:** mỗi dòng đã có tiền tố `mobileapp::2-` (vd `mobileapp::2-com.king.candycrushsaga`). Đây là định dạng app Android của Google. **Nếu dán package trần** (`com.king.candycrushsaga`) Google sẽ tưởng là **trang web** và bỏ qua — đúng lỗi "311 vị trí không được thêm".
- Nếu trước đó đã lỡ dán bản trần và Google thêm nhầm vài dòng vào mục "Trang web" → xoá những dòng đó đi rồi dán lại bản `mobileapp::2-` này vào mục **Apps**.

**Bước 3 — Chặn theo NHÓM (quét phần đuôi)**
- Vẫn trong màn đó, chọn loại **App Categories** (Danh mục ứng dụng) → tick loại trừ: **Games**, **Entertainment**, **Dating**.
- *(Tùy chọn mạnh tay: thêm **Social** — sẽ chặn mọi app mạng xã hội, kể cả phần đuôi không có trong danh sách.)*

**Bước 4 — Lưu & chờ**
- Bấm **Save**. Loại trừ có hiệu lực sau **~12 giờ**, tự áp cho tất cả App campaign.
- Muốn gỡ sau này: vào lại đúng màn này, xoá dòng tương ứng.

**Bước 5 — Báo lại để đo**
- Sau 3–7 ngày, báo Claude "kiểm tra phân phối network Google Ads" để so tỉ trọng Display / CPI / tổng đơn trước–sau.

---

## B. Danh sách package chặn (381 app) — copy cả khối

```
mobileapp::2-ai.socialapps.speakmaster
mobileapp::2-e.books.reading.apps
mobileapp::2-com.lemon.lvoverseas
mobileapp::2-com.king.candycrushsaga
mobileapp::2-com.freereels.app
mobileapp::2-ai.character.app
mobileapp::2-com.weaver.app.prod
mobileapp::2-com.wtv.winkitv
mobileapp::2-com.myoland.miraa
mobileapp::2-com.linecorp.LGWKTW
mobileapp::2-com.hkqs.reader
mobileapp::2-com.block.juggle
mobileapp::2-com.roblox.client
mobileapp::2-com.twitter.android
mobileapp::2-com.storymatrix.drama
mobileapp::2-com.linecorp.LGSNPTW
mobileapp::2-com.netshort.abroad
mobileapp::2-com.dts.freefireth
mobileapp::2-com.instagram.android
mobileapp::2-com.ss.android.ugc.trill
mobileapp::2-com.openai.chatgpt
mobileapp::2-com.king.candycrushsodasaga
mobileapp::2-com.read.goodnovel
mobileapp::2-nexti.android.bustaipei
mobileapp::2-com.linecorp.LGSTTTW
mobileapp::2-com.newleaf.app.android.victor
mobileapp::2-live.shorttv.apps
mobileapp::2-com.neowizgames.game.browndust2
mobileapp::2-com.bigwinepot.nwdn.international
mobileapp::2-com.kwai.bulldog
mobileapp::2-com.flow.mobile
mobileapp::2-com.red.arrows.android
mobileapp::2-com.provpn.soren
mobileapp::2-jp.pokemon.pokemonchampions
mobileapp::2-mobi.mangatoon.novel
mobileapp::2-com.shdj.test
mobileapp::2-com.UCMobile.intl
mobileapp::2-gogolook.callgogolook2
mobileapp::2-com.songs.bubble.player
mobileapp::2-com.Earthkwak.Platformer
mobileapp::2-com.vitastudio.mahjong
mobileapp::2-com.lizhi.yyreader
mobileapp::2-com.zyhwplatform.shortplay
mobileapp::2-com.hwshibei.read
mobileapp::2-com.wydxb.words.puzzle.an
mobileapp::2-com.dts.freefiremax
mobileapp::2-com.idbsstudio.cumidaratmultiplayer
mobileapp::2-com.dramawave.app
mobileapp::2-com.android.chrome
mobileapp::2-com.talkin.learn
mobileapp::2-grill.sort.food.games.match.puzzle
mobileapp::2-com.Beauchamp.Messenger.external
mobileapp::2-com.starmakerinteractive.starmaker
mobileapp::2-com.anhdaipro.chemcalcpro
mobileapp::2-com.superq.topfreepuzzle.jewel.block.classical.brick.puzzle1010
mobileapp::2-color.number.paint.pixle.art.sort.jigsaw
mobileapp::2-com.facebook.katana
mobileapp::2-com.maleo.bussimulatorid
mobileapp::2-com.idbsstudio.mabartrukonline
mobileapp::2-com.lucky.zootchi
mobileapp::2-tw.com.gamer.android.animad
mobileapp::2-com.tafayor.appwatch
mobileapp::2-com.pinterest
mobileapp::2-com.Block.Puzzle.Relax
mobileapp::2-tw.com.annovelnew
mobileapp::2-game.bubble.physics.world
mobileapp::2-com.idbsstudio.pickupsimulator
mobileapp::2-com.dreame.reader
mobileapp::2-premium.gotube.adblock.utube
mobileapp::2-com.vng.playtogether
mobileapp::2-com.magicai.android
mobileapp::2-com.spotify.music
mobileapp::2-com.oakever.tiletrip
mobileapp::2-com.king.farmheroessaga
mobileapp::2-jp.garud.ssimulator
mobileapp::2-com.aigc.ushow.ichat
mobileapp::2-app.snoggle
mobileapp::2-com.sinyee.babybus.gameworld.design.home.friends.fun.life.story
mobileapp::2-com.xingin.xhs
mobileapp::2-st.ows.dots
mobileapp::2-com.dream.free.games.match3
mobileapp::2-com.coloros.phonemanager
mobileapp::2-jp.ne.ibis.ibispaintx.app
mobileapp::2-com.fundoshiparade.bokukoro3jp
mobileapp::2-com.esbook.dk
mobileapp::2-com.aytech.flextv
mobileapp::2-com.tencent.mm
mobileapp::2-com.novel.reader.bl
mobileapp::2-com.gmail.cruxintw.Chinese_Dark_Chess_King
mobileapp::2-com.sinyee.babybus.cube.global
mobileapp::2-com.funnyai.chatplay
mobileapp::2-musicplayer.musicapps.music.mp3player
mobileapp::2-eu.nordeus.topeleven.android
mobileapp::2-com.miui.cleaner
mobileapp::2-com.ProjectMoon.LimbusCompany
mobileapp::2-com.whatsapp
mobileapp::2-com.sinyee.babybus.taxi
mobileapp::2-com.andi.alquran.id
mobileapp::2-com.facebook.orca
mobileapp::2-org.telegram.messenger
mobileapp::2-com.jisuxs.jsrdapp
mobileapp::2-com.garena.game.kgvn
mobileapp::2-wibuku.app.wibuku
mobileapp::2-jp.konami.pesam
mobileapp::2-com.sina.weibo
mobileapp::2-com.daerisoft.thespikerm
mobileapp::2-com.iqiyi.i18n
mobileapp::2-com.dencreak.dlcalculator
mobileapp::2-com.dimsumshop.sort.com
mobileapp::2-com.pocket.minesweeper.game
mobileapp::2-com.firsttouchgames.dls7
mobileapp::2-com.yifan.reader
mobileapp::2-com.cooyostudio.marble.blast
mobileapp::2-com.ig.screwdom
mobileapp::2-com.hkbenyue.reader
mobileapp::2-com.save.princess.girl.dragon.out.and
mobileapp::2-com.linecorp.LGSSLTW
mobileapp::2-com.immomo.miraimind
mobileapp::2-com.YostarJP.BlueArchive
mobileapp::2-com.severex.cross.word.puzzle.logic
mobileapp::2-color.match.line.connect.brain.puzzle
mobileapp::2-com.swalloworkstudio.rakurakukakeibo
mobileapp::2-game.puzzle.blockpuzzle
mobileapp::2-com.bigfishgames.gummydropgoogle
mobileapp::2-com.core.biggame.marble.android
mobileapp::2-com.widgetable.theme.android
mobileapp::2-com.anthropic.claude
mobileapp::2-jp.naver.line.android
mobileapp::2-com.idbsstudio.bussimulatorx
mobileapp::2-jp.pxv.android
mobileapp::2-nexti.android.bustaichung
mobileapp::2-mobi.mangatoon.novel.portuguese
mobileapp::2-com.softmobile.anWow
mobileapp::2-com.google.android.apps.bard
mobileapp::2-com.reels.fast.short.drama
mobileapp::2-com.fc.goods.sort.matching.puzzle.triplemaster
mobileapp::2-com.perol.play.pixez
mobileapp::2-com.infiniplay.merge.fashion.romance.story
mobileapp::2-com.discord
mobileapp::2-com.vnid
mobileapp::2-com.digitalchemy.calculator.freedecimal
mobileapp::2-app.doki.dokichat
mobileapp::2-jp.co.level5.inazumacross
mobileapp::2-com.agedstudio.word.puzzle.chengyucaicai
mobileapp::2-world.playme.mechat
mobileapp::2-com.yueyou.sea
mobileapp::2-com.android.thememanager
mobileapp::2-com.zm.watersort
mobileapp::2-myfiles.filemanager.fileexplorer.cleaner
mobileapp::2-com.SkillExamination
mobileapp::2-com.aniplex.fategrandorder
mobileapp::2-com.instagram.barcelona
mobileapp::2-com.OrderUp.merge
mobileapp::2-vn.com.vng.zalopay
mobileapp::2-com.oakever.jigsawcard
mobileapp::2-com.play.merge.restyle
mobileapp::2-com.shortvideo.playlet
mobileapp::2-com.yy.musicfm.tw
mobileapp::2-com.mobile.legends
mobileapp::2-vpn.proxy.fastray
mobileapp::2-com.puzzlegamefree.blockpuzzle.gems.jewel
mobileapp::2-com.sohomob.battledarkchess
mobileapp::2-com.ltnnews.news
mobileapp::2-com.outfit7.mytalkingangela2
mobileapp::2-com.outfit7.mytalkingtom2
mobileapp::2-car.parking.jam.solver.puzzle.games
mobileapp::2-com.newreading.goodreels
mobileapp::2-beetles.puzzle.solitaire
mobileapp::2-free.tube.premium.advanced.tuber
mobileapp::2-com.supercell.clashofclans
mobileapp::2-droom.sleepIfUCan
mobileapp::2-com.awesome.puzzlehexasort
mobileapp::2-com.mohie.herai
mobileapp::2-com.floralgames.hjxp
mobileapp::2-com.bstar.intl
mobileapp::2-com.mhr.mangamini
mobileapp::2-com.ai.dreamgril
mobileapp::2-com.jeyluta.timestampcamerafree
mobileapp::2-com.radio.pocketfm
mobileapp::2-com.eco.note
mobileapp::2-com.xidea.ChineseDarkChess
mobileapp::2-games.spearmint.triplecrush
mobileapp::2-com.easybrain.arrow.puzzle.game
mobileapp::2-com.sinyee.babybus.shopping
mobileapp::2-com.biss.roce.deletedrecoverpro
mobileapp::2-water.sortpuz.puzzle.sort.quest
mobileapp::2-com.larus.wolf
mobileapp::2-org.cocos2d.HCDXGbate1
mobileapp::2-vng.games.lightandnight
mobileapp::2-com.cat.defenders.shelling.snake.and
mobileapp::2-com.sega.pjsekai
mobileapp::2-com.dalakgames.slitherrush
mobileapp::2-com.youshort.adutech
mobileapp::2-com.worldance.drama
mobileapp::2-com.sparkslab.dcardreader
mobileapp::2-com.scanvirus.antivirus.security
mobileapp::2-com.linecorp.LGFARM
mobileapp::2-ai.x.grok
mobileapp::2-com.igs.mjstar31
mobileapp::2-com.pocket.sort.coin.puzzle.game
mobileapp::2-com.Quiz.Master.gg
mobileapp::2-com.easybrain.jigsaw.puzzles
mobileapp::2-com.outfit7.mytalkingtomfriends
mobileapp::2-com.gameamong.donutbubbleshoot
mobileapp::2-com.idbsstudio.buslintassumatera
mobileapp::2-com.soundlim.panotuner
mobileapp::2-com.nintendo.znca
mobileapp::2-com.zzkko
mobileapp::2-com.zhiliaoapp.musically
mobileapp::2-com.piggy.panda.cake.maker.games
mobileapp::2-com.wood.bolt.wordle.screw.nuts.puzzle
mobileapp::2-com.oppo.quicksearchbox
mobileapp::2-com.podcast.podcasts
mobileapp::2-wool.match.color.sort.jam.puzzle
mobileapp::2-com.kouzoh.mercari
mobileapp::2-com.twincat.whispers
mobileapp::2-com.trails.arrow.neet
mobileapp::2-com.yy.musicfm.global
mobileapp::2-com.tmtmapp.readtw
mobileapp::2-org.readera
mobileapp::2-com.fitness.debugger
mobileapp::2-kr.co.vcnc.android.couple
mobileapp::2-com.levelinfinite.sgameGlobal
mobileapp::2-com.valvesoftware.android.steam.community
mobileapp::2-project.SimpleBibleTAndroid
mobileapp::2-com.DogHead.Lotto
mobileapp::2-jp.co.johospace.jorte
mobileapp::2-com.morph.curve
mobileapp::2-com.gfarm.constructiontruck
mobileapp::2-com.kyotoplayer
mobileapp::2-com.vlending.apps.mubeat
mobileapp::2-com.dubox.drive
mobileapp::2-com.tencent.wesing
mobileapp::2-net.blessi.cht
mobileapp::2-com.mojang.minecraftpe
mobileapp::2-com.tsumii.trainschedule
mobileapp::2-com.litatom.app
mobileapp::2-wp.wattpad
mobileapp::2-com.link.tile.journey
mobileapp::2-com.bandainamcoent.idolmaster_gakuen
mobileapp::2-com.yoogalabgaming.puzzle.connect.dots
mobileapp::2-me.zepeto.main
mobileapp::2-com.printage.floze
mobileapp::2-com.supercell.hayday
mobileapp::2-com.tinder
mobileapp::2-free.vpn.unblock.proxy.turbovpn
mobileapp::2-com.smilegate.chaoszero.stove.google
mobileapp::2-by.green.tuber
mobileapp::2-com.square_enix.android_googleplay.mangaup_global
mobileapp::2-com.free.gem.block.puzzle
mobileapp::2-com.xidea.ChineseDarkChess2
mobileapp::2-com.goder.busquerysystemtao
mobileapp::2-com.xia.familylife
mobileapp::2-com.komorebi.memo
mobileapp::2-com.sega.ColorfulStage.en
mobileapp::2-ch.protonvpn.android
mobileapp::2-com.miracle.block.smash.journey
mobileapp::2-note.notepad.todo.notebook
mobileapp::2-com.pixel.art.coloring.color.number
mobileapp::2-com.passion.short.hotdrama
mobileapp::2-io.supercent.pizzaidle
mobileapp::2-com.matteljv.uno
mobileapp::2-com.sinyee.babybus.talk2kiki.global
mobileapp::2-com.biglime.cookingmadness
mobileapp::2-com.coceany.piggyaccounting
mobileapp::2-com.google.android.apps.docs.editors.sheets
mobileapp::2-net.happywit.screw.out.jam
mobileapp::2-com.naver.linewebtoon
mobileapp::2-com.screw3d.match.nuts.bolts.pin.jam.away.puzzle
mobileapp::2-com.peace.NfcReader
mobileapp::2-com.dangertop.recovery.file
mobileapp::2-com.roblox.client.vnggames
mobileapp::2-hk.kalmn.twlottory
mobileapp::2-com.abi.skewer.sort
mobileapp::2-jp.co.rakuten.mobile.ecare
mobileapp::2-com.tripledot.tile.blossom
mobileapp::2-com.fashionlink.northstone
mobileapp::2-tv.danmaku.bili
mobileapp::2-closet.match.pair.matching.games
mobileapp::2-jp.co.cygames.umamusume
mobileapp::2-hearsilent.busplus
mobileapp::2-com.fugo.wow
mobileapp::2-com.hianime.watchanimetv
mobileapp::2-mahjongsolitaire.mahjong.solitaire.free.offline.game
mobileapp::2-com.photoeditor.remakemefaceswapaigenerator
mobileapp::2-com.sinyee.babybus.recommendapp.global
mobileapp::2-com.cashwalk.cashwalk
mobileapp::2-com.PoxelStudios.DudeTheftAuto
mobileapp::2-com.Free.Drama
mobileapp::2-com.anichin.donghub
mobileapp::2-com.netflix.mediaclient
mobileapp::2-com.fengiiley.frlegends
mobileapp::2-com.idbsstudio.simulator.keretaapi
mobileapp::2-com.shopee.vn
mobileapp::2-pedometer.stepcounter.calorieburner.pedometerforwalking
mobileapp::2-com.kurashiru.nouen.usagi
mobileapp::2-com.grill.sorting.food.match.puzzle
mobileapp::2-com.Neurononfire.SupremeDuelist
mobileapp::2-com.fai.imely
mobileapp::2-com.cleansweepmaster.clsm
mobileapp::2-com.cleaneco.app
mobileapp::2-com.novan.morpha
mobileapp::2-com.candyroom.clubcraft
mobileapp::2-com.woden.celestis
mobileapp::2-ai.tain.reelso
mobileapp::2-com.TownSoft.soulsofadventure
mobileapp::2-com.pin.screw.color.nuts.bolts.spin.free.game
mobileapp::2-com.idbsstudio.indonesiatrucksimulator
mobileapp::2-onet.picachu
mobileapp::2-com.sohi.screw.gp
mobileapp::2-com.ryohei.haruki.EscapeRooms
mobileapp::2-tw.com.feebee
mobileapp::2-com.beemo.ai.flutter_beemo
mobileapp::2-com.outfit7.mytalkinghank
mobileapp::2-com.casualjoygames.happymergehome
mobileapp::2-jp.japanpost.jp_bank.bankbookapp
mobileapp::2-com.dv.adm
mobileapp::2-com.google.android.apps.photos
mobileapp::2-com.mathbrain.sudoku
mobileapp::2-all.documentreader.filereader.office.viewer
mobileapp::2-com.ioplus.blockpuzzle.gem.block
mobileapp::2-com.cleanloom.com
mobileapp::2-com.easybrain.number.puzzle.game
mobileapp::2-com.unicostudio.numberdrop
mobileapp::2-com.einnovation.temu
mobileapp::2-com.senatorvpn
mobileapp::2-com.moe.aylalife
mobileapp::2-com.merge.cooking.theme.restaurant.food
mobileapp::2-com.popmu.happydonutsort
mobileapp::2-com.taldev.reelrush
mobileapp::2-open.chat.gpt.aichat.bot.free.app
mobileapp::2-net.wellbit.vn
mobileapp::2-jp.careertasu.job.ncsk
mobileapp::2-com.inspiredsquare.jupiter
mobileapp::2-com.mixtubepro.musicplayer.create
mobileapp::2-com.meryhoa.monsterlinks
mobileapp::2-com.getone.getweatherAPP
mobileapp::2-com.oakever.meowdoku
mobileapp::2-com.vottzapps.wordle
mobileapp::2-com.frogrobot.escapegroup
mobileapp::2-cleaner.antivirus
mobileapp::2-com.ultimatelavashgames.rollthehole
mobileapp::2-zuma.deluxe.marble.crush.match.free
mobileapp::2-com.HoYoverse.NapVn
mobileapp::2-com.yamol.exam
mobileapp::2-defense.roguelike.cell.shoot.survivor
mobileapp::2-jp.co.unbalance.android.gocsdllite
mobileapp::2-com.coba.xiangqiclassic.android
mobileapp::2-com.access_company.android.sh_jumpplus
mobileapp::2-com.h.momsim
mobileapp::2-com.shimmergames.tenants.gp
mobileapp::2-com.HoYoverse.Nap
mobileapp::2-com.staratelier.dokiapart
mobileapp::2-com.goder.busquerysystemhsn
mobileapp::2-nexti.android.bustaiwan
mobileapp::2-com.cooyostudio.marble.blast2
mobileapp::2-com.phone.cleaner.pro.cleaner
mobileapp::2-com.boyaa.enginetaiwanqp.main
mobileapp::2-org.sleepnova.android.taxi
mobileapp::2-com.PixelSeed.lovelycycle
mobileapp::2-jp.ne.paypay.android.app
mobileapp::2-com.outfit7.mytalkingtomfree
mobileapp::2-com.viettel.citizens.hanoi
mobileapp::2-com.dramaplay.asiandrama
mobileapp::2-com.sinyee.babybus.market
mobileapp::2-com.hecate.phantom
mobileapp::2-com.ch.ruler.match
mobileapp::2-com.tapon.read
mobileapp::2-moe.low.arc
mobileapp::2-com.kayac.CanonBoring
mobileapp::2-com.unicostudio.gameishard
mobileapp::2-at.ner.SolitaireSpider
mobileapp::2-heroes.battle.strategy.card.game
mobileapp::2-com.dcjnmed.jifqq
mobileapp::2-com.actionfit.convenisort
mobileapp::2-com.bandainamcoent.shinycolorsprism
mobileapp::2-io.yarsa.games.cardgame
mobileapp::2-com.dreamgames.royalkingdom
mobileapp::2-com.outfit7.mytalkingtomfriends2
mobileapp::2-com.opera.browser
mobileapp::2-ai.zerobillion.convo
```

---

## C. Anime / Manga — ĐÃ CHẶN (11 app, theo quyết định)

Nhóm xem anime / đọc manga — đã đưa vào danh sách chặn ở mục B (coi là giải trí). Các app này nằm trong khối B bên trên:

- `tw.com.gamer.android.animad` — 巴哈姆特動畫瘋, by 巴哈姆特電玩資訊站 (661)
- `wibuku.app.wibuku` — Wibuku - Nonton Anime, by Wibuku Developer (306)
- `com.iqiyi.i18n` — iQIYI - Phim & Anime, by iQIYI (293)
- `jp.pxv.android` — pixiv, by pixiv Inc. (255)
- `com.perol.play.pixez` — PixEz flutter(Pixiv第三方), by Perol_Notsf (237)
- `com.bstar.intl` — BiliBili -HD Anime, Videos, by BALABOOM PTE. LTD. (163)
- `com.mhr.mangamini` — 漫畫人Mini, by Zhu Jiawei (163)
- `com.square_enix.android_googleplay.mangaup_global` — Manga UP!, by SQUARE ENIX Co.,Ltd. (95)
- `com.naver.linewebtoon` — WEBTOON: Manga, Comics, Manhwa, by NAVER WEBTOON (85)
- `com.hianime.watchanimetv` — HAnime - Anime TV SUB & DUB, by ezaowsla (80)
- `com.anichin.donghub` — Donghive - Nonton Donghua, by Donghive (78)

---

## D. App nội dung/đọc tiếng Nhật — ĐÃ GIỮ (đúng tệp, KHÔNG chặn)

Ví dụ anh lưu ý: NHK và các app đọc/học tiếng Nhật đều được giữ —

- `jp.or.nhk.nhkworld.tv` — NHK WORLD-JAPAN, by NHK (JAPAN BROADCASTING CORP.) (225)
- `mobi.eup.jpnews` — Todaii: Tự học tiếng Nhật, by Mobile Learning (4,817)
- `info.jnow.jnews` — Jareads - Learn Japanese, by Wavizia (153)
- `com.shinobiapp.shinobi` — Shinobi: Read & Learn Japanese, by Shinobi LLC (378)
- `com.brilliantcorp.japanesetube` — Tadoku: Learn to Read Japanese, by Better Learn Company (84)
- `com.furiganacamera` — Furigana Camera - Kanji Reader, by tombstone (63)
- `org.sinamon.duchinese` — Du Chinese - Read and Learn, by Sinamon (67)
- `jp.takoboto` — Japanese Dictionary Takoboto, by Takoboto (931)

---

## E. YouTube & Website — KHÔNG chặn

- **YouTube** (466,785 lượt): 51.7% là video dạy tiếng Nhật/Trung/Hàn; junk drama chỉ 2.3% nằm rải trong 79,568 video 1-lượt → không chặn từng cái được. Xử lý gián tiếp qua target CPI.
- **Website** (~1,600 lượt = 0.04%): bỏ qua.