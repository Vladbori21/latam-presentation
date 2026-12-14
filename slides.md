---
theme: default
title: Политэкономия Латинской Америки
transition: view-transition
layout: default
mdc: true
routerMode: hash
aspectRatio: 16/9
fonts:
  sans: Montserrat
  weights: '500,700,800,900'
---

<Bg src="/img/rio.jpg" :dim="0.55" />

<div class="left">
<Reveal from="down" :delay="500"><div class="kicker">Политэкономия</div></Reveal>
<Reveal from="blur" :delay="1000"><div class="hero vt-title">Латинская <span class="u">Америка</span></div></Reveal>
<Reveal from="up" :delay="1700"><div class="sub" style="margin-top:1rem">От колониального наследия к ресурсам будущего</div></Reveal>
</div>

<!--
Добрый день! Тема доклада — политическая экономия Латинской Америки. Мы пройдём путь от колониального наследия до борьбы за ресурсы будущего: литий, медь, соя, пресная вода. Главный вопрос, который я предлагаю держать в голове: почему регион с такими богатствами до сих пор не стал одним из центров силы в мировой экономике?
-->

---

<div class="kicker">Корни</div>

# Две модели — <span class="u">один результат</span>

<div class="row" style="margin-top:1rem;height:21rem">
<Photo src="/img/cusco.jpg" from="left" :delay="300" morph="mA" style="flex:1" caption="Куско — испанская вертикаль власти" />
<Photo src="/img/salvador.jpg" from="right" :delay="700" morph="mB" style="flex:1" caption="Сальвадор — португальский сахарный Северо-Восток" />
</div>

<div class="row" style="margin-top:.8rem">
<Reveal from="left" :delay="1300" style="flex:1"><div class="card us" style="view-transition-name:vc1"><b>Испания</b></div></Reveal>
<Reveal from="right" :delay="1500" style="flex:1"><div class="card cn" style="view-transition-name:vc2"><b>Португалия</b></div></Reveal>
</div>

<!--
Чтобы понять, почему Латинская Америка сегодня такая, нужно вернуться в конец XV века. Испания и Португалия буквально поделили континент по линейке. Они создали здесь не просто колонии, а экстрактивную экономику — систему, заточенную на одно: выкачать ресурсы и отправить за океан. Моделей было две, а результат — один.
-->

---

<Bg src="/img/potosi.jpg" :dim="0.5" />

<div class="left">
<Reveal from="down" :delay="300"><div class="kicker">Испанская модель</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Серебро и <span class="u">латифундии</span></h1></Reveal>
<Reveal from="left" :delay="1200"><span class="chip">⛏ Серебро</span></Reveal>
<Reveal from="left" :delay="1500"><span class="chip">🪙 Золото</span></Reveal>
<Reveal from="left" :delay="1800"><span class="chip">🏛 Жёсткая вертикаль</span></Reveal>
<Reveal from="left" :delay="2100"><span class="chip">🌾 Гигантские поместья</span></Reveal>
</div>

<!--
Испанская модель — от Мексики до Чили. Жёсткая вертикаль власти, добыча серебра и золота — достаточно вспомнить гору Серро-Рико в Потоси, откуда серебро шло в Европу. И латифундии — гигантские поместья, где на крошечную элиту работало местное население. Так закладывалась структура, в которой богатство и власть сосредоточены у очень узкой группы.
-->

---

<Bg src="/img/salvador.jpg" :dim="0.5" />

<div class="left">
<Reveal from="down" :delay="300"><div class="kicker">Португальская модель</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Плантации и <span class="u">рабство</span></h1></Reveal>
<Reveal from="zoom" :delay="1200"><div class="huge gold"><Count :from="1500" :to="1888" :dur="2600" :delay="1300" /></div></Reveal>
<Reveal from="up" :delay="1800"><div class="sub">Бразилия отменила рабство последней в Западном полушарии</div></Reveal>
<div style="margin-top:.8rem">
<Reveal from="left" :delay="2300"><span class="chip">🍬 Сахар</span></Reveal>
<Reveal from="left" :delay="2600"><span class="chip">☕ Кофе</span></Reveal>
</div>
</div>

<!--
Португальская модель — Бразилия. Ставка была сделана на экспортные плантации — сахар, кофе — и на массовый ввоз рабов из Африки. Рабство здесь отменили в 1888 году, позже всех в Западном полушарии. Это закрепило власть аграрной олигархии на столетия вперёд и объясняет многое в современной бразильской политике и экономике.
-->

---

<Bg src="/img/favela.jpg" :dim="0.45" tint="#05080c" />

<div class="left">
<Reveal from="down" :delay="300"><div class="kicker">Наследие</div></Reveal>
<Reveal from="flip" :delay="700"><h1>Самое резкое <span class="u">неравенство</span> в мире</h1></Reveal>
<div class="row" style="margin-top:1.2rem;gap:1.4rem;align-items:center">
<Reveal from="up" :delay="1300"><div class="card us" style="view-transition-name:vc1"><b>Небоскрёбы</b></div></Reveal>
<Reveal from="zoom" :delay="1700"><span class="vs">≠</span></Reveal>
<Reveal from="up" :delay="2000"><div class="card cn" style="view-transition-name:vc2"><b>Фавелы</b></div></Reveal>
</div>
</div>

<!--
Главный итог для современности: Латинская Америка — регион с самым резким социальным расслоением в мире. Здесь нет плавного перехода между богатыми и бедными. Ультрасовременные бизнес-центры и частные вертолёты элиты буквально граничат с фавелами, где живут десятки миллионов людей. Это прямое наследие колониальной модели.
-->

---

<div class="kicker">Карта экономики</div>

# Четыре <span class="u">полюса</span>

<div class="grid2" style="margin-top:1rem;gap:1.2rem">
<Reveal from="left" :delay="300"><div class="card us" style="display:flex;gap:1.2rem;align-items:center"><span class="big-n" style="font-size:2.6rem">🇲🇽</span><b style="margin:0">Север и Центральная Америка</b></div></Reveal>
<Reveal from="right" :delay="700"><div class="card cn" style="display:flex;gap:1.2rem;align-items:center"><span class="big-n" style="font-size:2.6rem">🇻🇪</span><b style="margin:0">Анды и Карибы</b></div></Reveal>
<Reveal from="left" :delay="1100"><div class="card gd" style="display:flex;gap:1.2rem;align-items:center"><span class="big-n" style="font-size:2.6rem">🇦🇷</span><b style="margin:0">Южный конус</b></div></Reveal>
<Reveal from="right" :delay="1500"><div class="card us" style="display:flex;gap:1.2rem;align-items:center"><span class="big-n" style="font-size:2.6rem">🇧🇷</span><b style="margin:0">Бразилия</b></div></Reveal>
</div>

<!--
Теперь посмотрим, как регион устроен сегодня. Для удобства выделим четыре экономических полюса: Мексика и Центральная Америка, Андский пояс и Карибы, Южный конус — Аргентина, Чили, Уругвай — и отдельно Бразилия, которая сама по себе целый экономический континент. Пройдём по каждому.
-->

---

<Bg src="/img/maquila.jpg" :dim="0.5" />

<div class="left narrow">
<Reveal from="down" :delay="300"><div class="kicker">Север · Мексика</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Сборочный цех <span class="u">Северной Америки</span></h1></Reveal>
<Reveal from="left" :delay="1200"><span class="chip">🚗 Автопром</span></Reveal>
<Reveal from="left" :delay="1500"><span class="chip">💻 Электроника</span></Reveal>
<Reveal from="left" :delay="1800"><span class="chip">🏭 Ниаршоринг</span></Reveal>
</div>
<Photo src="/img/monterrey.jpg" from="right" :delay="1400" style="position:absolute;right:3rem;bottom:2.2rem;width:18rem;height:11rem" caption="Монтеррей" />

<!--
Север — это экономика в тени США. Из-за торговых войн Вашингтона и Пекина американские корпорации массово переносят заводы поближе к дому — этот процесс называется ниаршоринг. Мексика стала главным «сборочным цехом» Северной Америки: автопром, электроника, десятки миллиардов долларов инвестиций, промышленные центры вроде Монтеррея.
-->

---

<Bg src="/img/caravan.jpg" :dim="0.55" />

<div class="left">
<Reveal from="down" :delay="300"><div class="kicker">Центральная Америка</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Экономика <span class="u">мигрантов</span></h1></Reveal>
<Reveal from="zoom" :delay="1200"><div class="huge gold"><Count :from="0" :to="25" prefix="15–" suffix="%" :dur="2200" :delay="1300" /></div></Reveal>
<Reveal from="up" :delay="1800"><div class="sub">бюджетов — денежные переводы мигрантов</div></Reveal>
<Reveal from="left" :delay="2300"><span class="chip">💸 Ремиттансы</span></Reveal>
<Reveal from="left" :delay="2600"><span class="chip">☠ Наркокартели</span></Reveal>
</div>

<!--
В Центральной Америке ситуация жёстче. Бедность и слабые институты вынуждают миллионы людей уезжать на заработки в США. В итоге бюджеты целых государств на 15–25% держатся на ремиттансах — денежных переводах мигрантов домой. Параллельно огромную долю теневого ВВП генерируют транснациональные наркокартели, которые во многих регионах заменяют собой государство.
-->

---

<Bg src="/img/maracaibo.jpg" :dim="0.6" />

<div>
<Reveal from="down" :delay="300"><div class="kicker">Анды и Карибы · кейс</div></Reveal>
<Reveal from="blur" :delay="600"><h1>Венесуэла: <span class="u">ресурсное проклятие</span></h1></Reveal>
</div>
<div class="grid3" style="margin-top:1rem">
<Reveal from="up" :delay="1100"><div class="card gd stat" style="view-transition-name:vc1"><div class="big-n gold">№1</div><div class="big-l">запасы нефти в мире</div></div></Reveal>
<Reveal from="up" :delay="1500"><div class="card cn stat" style="view-transition-name:vc2"><div class="big-n" style="color:var(--cn)"><Count :to="8" suffix=" млн" :delay="1600" /></div><div class="big-l">покинули страну</div></div></Reveal>
<Reveal from="up" :delay="1900"><div class="card us stat" style="view-transition-name:vc3"><div class="big-n" style="color:var(--us)"><Count :to="240" prefix=">" suffix="%" :delay="2000" /></div><div class="big-l">госдолг к ВВП</div></div></Reveal>
</div>
<Reveal from="up" :delay="2600"><div class="sub" style="margin-top:1rem">2026: смена власти, смягчение санкций — восстановление займёт десятилетия</div></Reveal>

<!--
Венесуэла — главный политэкономический кейс «ресурсного проклятия». Страна обладает крупнейшими запасами нефти в мире, но прошла через жесточайший кризис: неэффективное госуправление плюс жёсткая экономическая блокада США. Нефтяной сектор годами был отрезан от рынков и технологий, экономика сжалась в разы, страну покинули около 8 миллионов человек. После смены власти в начале 2026 года и частичного смягчения санкций страна пытается перезапустить добычу и реструктурировать долг свыше 240% ВВП, но восстановление займёт десятилетия.
-->

---

<Bg src="/img/lapaz.jpg" :dim="0.6" />

<div class="left">
<Reveal from="down" :delay="300"><div class="kicker">Перу · Боливия · Эквадор</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Замкнутый <span class="u">круг</span></h1></Reveal>
<div class="row" style="flex-wrap:wrap;margin-top:1rem;align-items:center;gap:.2rem .6rem;max-width:44rem">
<Reveal from="left" :delay="1200"><span class="chip">⛏ Экспорт сырья</span></Reveal>
<Reveal from="zoom" :delay="1500"><span class="arrow">→</span></Reveal>
<Reveal from="left" :delay="1800"><span class="chip">📜 Реформы</span></Reveal>
<Reveal from="zoom" :delay="2100"><span class="arrow">→</span></Reveal>
<Reveal from="left" :delay="2400"><span class="chip">✊ Протесты</span></Reveal>
<Reveal from="zoom" :delay="2700"><span class="arrow">→</span></Reveal>
<Reveal from="left" :delay="3000"><span class="chip">🔄 Новый президент</span></Reveal>
</div>
</div>

<!--
В Перу, Боливии и Эквадоре картина похожая. Экономика полностью зависит от экспорта сырья, а любая попытка властей провести реформы заканчивается массовыми протестами, сменой президентов и параличом бизнеса. Получается замкнутый круг: сырьё — реформы — протесты — новый президент — и всё сначала.
-->

---

<Split left="/img/santiago.jpg" right="/img/baires.jpg" />

<div class="center" style="display:flex;flex-direction:column;align-items:center">
<Reveal from="down" :delay="600"><div class="kicker">Южный конус</div></Reveal>
<Reveal from="blur" :delay="1100"><div class="hero"><span class="blue">Рынок</span> <span class="vs">×</span> <span class="red">Популизм</span></div></Reveal>
<div class="row" style="margin-top:1.6rem;gap:3rem">
<Reveal from="left" :delay="1900"><div class="card us" style="view-transition-name:vc1"><b>Чили</b>низкие налоги, платные медицина и учёба</div></Reveal>
<Reveal from="right" :delay="2300"><div class="card cn" style="view-transition-name:vc2"><b>Аргентина</b>гиперинфляция → шоковая терапия</div></Reveal>
</div>
</div>

<!--
Южный конус — самая европеизированная часть континента, и здесь идёт главный идеологический спор: что лучше — жёсткий капитализм или щедрое социальное государство? Чили долгое время была самой успешной экономикой региона — низкие налоги, высокая инвестиционная привлекательность, но цена — платные образование и медицина, из-за чего общество требует больше справедливости. Аргентина — пример противоположного подхода: десятилетия субсидий за счёт печатного станка привели к гиперинфляции и дефолтам. Сейчас страна проходит болезненную «шоковую терапию»: бедность выросла, но инфляцию удалось затормозить, а инвесторы снова поверили в рынок.
-->

---

<Bg src="/img/soy.jpg" :dim="0.5" />

<div class="left narrow">
<Reveal from="down" :delay="300"><div class="kicker">Бразилия</div></Reveal>
<Reveal from="blur" :delay="700"><h1>Аграрная <span class="u">сверхдержава</span></h1></Reveal>
<Reveal from="left" :delay="1200"><span class="chip">🌱 Соя</span></Reveal>
<Reveal from="left" :delay="1450"><span class="chip">🥩 Говядина</span></Reveal>
<Reveal from="left" :delay="1700"><span class="chip">☕ Кофе</span></Reveal>
<Reveal from="left" :delay="1950"><span class="chip">🍬 Сахар</span></Reveal>
<Reveal from="up" :delay="2500"><div class="sub" style="margin-top:.8rem">Деиндустриализация: «ферма и рудник» мира</div></Reveal>
</div>
<Photo src="/img/santos.jpg" from="down" :delay="2000" style="position:absolute;right:3rem;bottom:2.2rem;width:19rem;height:11.5rem" caption="Порт Сантус" />

<!--
Бразилия — аграрная сверхдержава. Она кормит полмира: главный экспортёр сои, говядины, кофе и сахара. Но есть и обратная сторона — деиндустриализация. Страна, у которой в прошлом была сильная промышленность, всё больше превращается в гигантскую ферму и рудник для мировых рынков, а огромная бюрократия и налоги тормозят внутренний бизнес.
-->

---

<Bg src="/img/uyuni.jpg" :dim="0.55" />

<div class="left narrow">
<div>
<Reveal from="down" :delay="300"><div class="kicker">Тренд 1</div></Reveal>
<Reveal from="blur" :delay="600"><h1>Литиевая <span class="u">лихорадка</span></h1></Reveal>
</div>
<div class="row" style="gap:1.2rem;margin-top:.6rem">
<Reveal from="up" :delay="1100"><div class="card us stat" style="width:15rem"><div class="big-n" style="color:var(--us)"><Count :to="50" prefix="≈" suffix="%" :delay="1200" /></div><div class="big-l">мировых запасов лития</div></div></Reveal>
<Reveal from="up" :delay="1500"><div class="card cn stat" style="width:15rem"><div class="big-n" style="color:var(--cn)"><Count :to="33" prefix=">" suffix="%" :delay="1600" /></div><div class="big-l">запасов меди</div></div></Reveal>
</div>
<Reveal from="up" :delay="2200"><div class="sub" style="margin-top:1rem">Вызов: перерабатывать у себя, а не вывозить руду</div></Reveal>
</div>

<Photo src="/img/atacama.jpg" from="left" :delay="1800" style="position:absolute;right:3rem;bottom:2.2rem;width:18rem;height:11rem" caption="Салар-де-Атакама" />

<!--
Перейдём к трём главным трендам. Первый — литиевая лихорадка и зелёный переход. В регионе почти половина мировых запасов лития — знаменитый литиевый треугольник на стыке Чили, Аргентины и Боливии — и более трети запасов меди. Без этих металлов невозможны электромобили и современная энергетика. Главный вызов — не просто вывозить руду за копейки, а заставить иностранные корпорации строить заводы по переработке внутри стран.
-->

---

<Bg src="/img/panama.jpg" :dim="0.6" />

<div class="center" style="display:flex;flex-direction:column;align-items:center">
<Reveal from="down" :delay="300"><div class="kicker">Тренд 2 · «задний двор»</div></Reveal>
<Reveal from="blur" :delay="700"><div class="hero"><span class="red">Китай</span> <span class="vs">×</span> <span class="blue">США</span></div></Reveal>
<div class="row" style="margin-top:1.6rem;gap:1.4rem">
<Reveal from="left" :delay="1400"><div class="card cn" style="view-transition-name:vc1"><b>Китай</b>главный торговый партнёр, мегапорты</div></Reveal>
<Reveal from="right" :delay="1800"><div class="card us" style="view-transition-name:vc2"><b>США</b>вытесняют Китай из портов Панамского канала</div></Reveal>
</div>
<Reveal from="up" :delay="2400"><div class="sub" style="margin-top:1rem">Регион лавирует и собирает инвестиции с обеих сторон</div></Reveal>
</div>

<!--
Второй тренд — битва Китая и США за «задний двор». За последние 15 лет Китай стал главным торговым партнёром почти всей Южной Америки: он скупает сырьё и строит мегапорты. Вашингтон пытается жёстко вытеснять китайский бизнес из стратегических объектов, например из портов вокруг Панамского канала. Страны региона лавируют между двумя сверхдержавами и собирают инвестиции с обеих сторон.
-->

---

<div class="kicker">Тренд 3</div>

# Серая <span class="u">экономика</span>

<div class="row" style="align-items:center;gap:3rem;margin-top:.5rem">
<svg class="ring" width="320" height="320" viewBox="0 0 200 200" style="flex:none">
<defs><linearGradient id="g"><stop offset="0" stop-color="#1fc98a"/><stop offset="1" stop-color="#ff7a2f"/></linearGradient></defs>
<circle class="bg" cx="100" cy="100" r="90"/><circle class="fg" cx="100" cy="100" r="90"/>
</svg>
<div>
<Reveal from="zoom" :delay="600"><div class="huge"><Count :to="50" prefix="≈" suffix="%" :dur="2400" :delay="700" /></div></Reveal>
<Reveal from="up" :delay="1400"><div class="sub">работающих — без контрактов и пенсий</div></Reveal>
<Reveal from="left" :delay="2000"><span class="chip">🤝 Недоверие к государству</span></Reveal>
<Reveal from="left" :delay="2300"><span class="chip">💰 Высокие налоги</span></Reveal>
<Reveal from="left" :delay="2600"><span class="chip">🏥 Плохие госуслуги</span></Reveal>
</div>
</div>

<!--
Третий тренд — хроническая неформальная экономика. Около половины всего работающего населения Латинской Америки трудится «в серую»: без контрактов, пенсий и социальных гарантий. Это замкнутый круг недоверия: люди не доверяют государству, а бизнес не хочет платить высокие налоги при плохом качестве госуслуг.
-->

---

<div class="kicker">Эволюция сырьевой модели</div>

# Пять веков — <span class="u">одна суть</span>

<div class="grid3" style="margin-top:1rem">
<Reveal from="up" :delay="400"><div style="view-transition-name:vc1"><Photo src="/img/potosi.jpg" from="up" :delay="400" style="height:11rem" /><div class="card us" style="margin-top:.6rem"><b>XVI век</b>серебро · сахар</div></div></Reveal>
<Reveal from="up" :delay="1000"><div style="view-transition-name:vc2"><Photo src="/img/chuqui.jpg" from="up" :delay="1000" style="height:11rem" /><div class="card gd" style="margin-top:.6rem"><b>XX век</b>нефть · медь · бананы</div></div></Reveal>
<Reveal from="up" :delay="1600"><div style="view-transition-name:vc3"><Photo src="/img/uyuni.jpg" from="up" :delay="1600" style="height:11rem" /><div class="card cn" style="margin-top:.6rem"><b>XXI век</b>литий · соя · вода</div></div></Reveal>
</div>

<!--
За пять столетий форма сменилась, но суть осталась прежней. В XVI веке регион кормил Европу серебром и сахаром. В XX веке поставлял миру нефть, медь и бананы. В XXI веке он становится главной кладовой лития, сои и пресной воды для «зелёной» экономики будущего. Меняется товар — модель остаётся сырьевой.
-->

---

<Bg src="/img/machu.jpg" :dim="0.6" />

<div class="center" style="display:flex;flex-direction:column;align-items:center">
<Reveal from="down" :delay="300"><div class="kicker">Главный парадокс</div></Reveal>
<Reveal from="left" :delay="800"><div class="hero" style="font-size:3.6rem">Богата <span class="u">ресурсами</span></div></Reveal>
<Reveal from="right" :delay="1600"><div class="hero" style="font-size:3.6rem">Бедна <span class="red">институтами</span></div></Reveal>
<div class="row" style="margin-top:1.6rem;gap:1rem">
<Reveal from="up" :delay="2400"><span class="chip">⚖ Неравенство</span></Reveal>
<Reveal from="up" :delay="2700"><span class="chip">🫥 Недоверие</span></Reveal>
<Reveal from="up" :delay="3000"><span class="chip">🎢 Политические качели</span></Reveal>
</div>
</div>

<!--
Отсюда главный парадокс: Латинская Америка невероятно богата ресурсами, но хронически бедна институтами. Колониальная модель породила институциональную слабость: колоссальное неравенство, недоверие граждан к государству и политические качели. Избиратели постоянно мечутся между левыми популистами — они обещают быстро поделить сырьевые доходы, но убивают экономику инфляцией — и правыми рыночниками, которые запускают рост, но забывают про соцзащиту и получают бунты. В итоге ни одна стратегия не работает дольше одного-двух президентских сроков.
-->

---

<Bg src="/img/amazon.jpg" :dim="0.55" />

<div class="left">
<Reveal from="down" :delay="400"><div class="kicker">Исторический шанс</div></Reveal>
<Reveal from="blur" :delay="900"><h1 class="vt-title" style="font-size:3.6rem !important">Придаток или <span class="u">центр силы?</span></h1></Reveal>
<Reveal from="left" :delay="1700"><span class="chip">🔋 Спрос на металлы</span></Reveal>
<Reveal from="left" :delay="2000"><span class="chip">🌐 Конкуренция США и Китая</span></Reveal>
<Reveal from="up" :delay="2800"><div class="sub shine" style="margin-top:1rem">Решат институты, а не запасы</div></Reveal>
</div>

<!--
Что в итоге? У региона сегодня исторический шанс: спрос на металлы для новой энергетики и конкуренция США и Китая. Но превратится ли Латинская Америка из «сырьевого придатка» в реальный центр силы, зависит не от запасов лития или нефти, а от того, смогут ли эти страны построить сильные, прозрачные институты и преодолеть раскол внутри общества. Спасибо за внимание, буду рад вопросам!
-->

---

<div class="kicker" style="margin-top:0">Фото · Wikimedia Commons</div>

<h1 style="font-size:2.2rem !important;margin-bottom:.5rem !important">Источники</h1>

<div class="credits3">
<div><i>Christ the Redeemer - Cristo Redentor </i><br>Arne Müseler · CC BY-SA 3.0 de</div>
<div><i>Cerro Rico over Potosí, Bolivia.jpg</i><br>Jbmurray · CC BY-SA 4.0</div>
<div><i>Catedral, Plaza de Armas, Cusco, Perú,</i><br>Diego Delso · CC BY-SA 4.0</div>
<div><i>Largo do Pelourinho Salvador 2019-9754</i><br>Paul R. Burley · CC BY-SA 4.0</div>
<div><i>Comunidade da Favela Paraisópolis (325</i><br>Alex Vieira from SP, BR · CC BY 2.0</div>
<div><i>Skyline de Monterrey.jpg</i><br>Daniel Escobedo · CC BY-SA 4.0</div>
<div><i>Industria maquiladora en Tlaxcala 01.j</i><br>Isaacvp · CC BY-SA 4.0</div>
<div><i>Mexico-US border at Tijuana.jpg</i><br>Tomascastelazo · CC BY-SA 4.0</div>
<div><i>Caravana migrante 13.jpg</i><br>Wotancito · CC BY-SA 4.0</div>
<div><i>Oil tanker crossing the bridge over La</i><br>Wilfredo Rodríguez (Wilfredor) · CC0</div>
<div><i>Panoramic view of Caracas 3.jpg</i><br>Wilfredo Rodríguez (Wilfredor) · CC0</div>
<div><i>Conflictos sociales de mayo, La Paz 07</i><br>Wawitasny7 · CC BY-SA 4.0</div>
<div><i>Gran Santiago Tower, Views from San Cr</i><br>3BRBS · CC BY-SA 3.0</div>
<div><i>Obelisco de Buenos Aires at sunset.jpg</i><br>Dpalma01 · CC BY-SA 4.0</div>
<div><i>Alto Taquari.jpg</i><br>Coordenação-Geral de Observação da · CC BY-SA 2.0</div>
<div><i>At Santos, Brazil 2017 020.jpg</i><br>Photograph by Mike Peel (www.mikep · CC BY-SA 4.0</div>
<div><i>Salar de Uyuni, Bolivia, 2016-02-04, D</i><br>Diego Delso · CC BY-SA 4.0</div>
<div><i>Salar de Atacama, Chile.jpg</i><br>Coordenação-Geral de Observação da · CC BY-SA 2.0</div>
<div><i>Mina de Chuquicamata, Calama, Chile, 2</i><br>Diego Delso · CC BY-SA 4.0</div>
<div><i>Miraflores Locks Panama canal.jpg</i><br>GameOfLight · CC BY-SA 3.0</div>
<div><i>Machu Picchu, Perú, 2015-07-30, DD 47.</i><br>Diego Delso · CC BY-SA 4.0</div>
<div><i>Aerial view of the Amazon Rainforest.j</i><br>lubasi · CC BY-SA 2.0</div>
</div>
