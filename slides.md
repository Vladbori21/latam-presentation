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
Латинская Америка: от колониальной экстракции к борьбе за литий, медь и воду.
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
Конец XV века: Испания и Португалия делят континент. Не колонии, а экстрактивная экономика — выкачать ресурсы и отправить за океан.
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
От Мексики до Чили: жёсткая вертикаль власти, добыча серебра и золота (Потоси — Серро-Рико), латифундии, где на крошечную элиту работало местное население.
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
Ставка на экспортные плантации и массовый ввоз рабов из Африки. Поздняя отмена рабства (1888) закрепила власть аграрной олигархии на столетия.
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
Нет плавного перехода: бизнес-центры и частные вертолёты элиты граничат с трущобами, где живут десятки миллионов людей.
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
Регион распадается на четыре экономических полюса.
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
Торговые войны США и Китая: корпорации переносят заводы поближе к дому. Мексика — главный «сборочный цех» с десятками миллиардов инвестиций.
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
Бедность и слабые институты гонят миллионы на заработки в США. Картели генерируют огромную долю теневого ВВП и во многих регионах заменяют государство.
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
Неэффективное госуправление и блокада США отрезали нефтяной сектор от рынков и технологий. Сейчас страна пытается перезапустить добычу и реструктурировать долг.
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
Экономика зависит от экспорта сырья; любая попытка реформ заканчивается массовыми протестами, сменой президентов и параличом бизнеса.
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
Главный идеологический спор: жёсткий капитализм или щедрое социальное государство? Чили — успех, но общество требует справедливости. Аргентина — субсидии за счёт печатного станка, дефолты, теперь болезненные реформы: бедность выросла, инфляция снижается.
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
Главный экспортёр сои, говядины, кофе и сахара. Сильная промышленность в прошлом уступает место сырью; бюрократия и налоги тормозят внутренний бизнес.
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
Литиевый треугольник: Чили, Аргентина, Боливия. Без лития и меди невозможны электромобили и современная энергетика.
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
За 15 лет Китай стал главным торговым партнёром Южной Америки. Вашингтон жёстко выдавливает китайский бизнес из стратегических объектов.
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
Люди не доверяют государству, а бизнес не хочет платить высокие налоги при плохом качестве услуг.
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
В XVI веке регион кормил Европу серебром и сахаром, в XX — поставлял нефть, медь и бананы, в XXI становится кладовой лития, сои и пресной воды.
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
Колониальная модель породила институциональную слабость. Избиратели мечутся между левыми популистами (делят доходы, убивают экономику инфляцией) и правыми рыночниками (рост без соцзащиты → бунты). Ни одна стратегия не живёт дольше одного-двух сроков.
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
Шанс — спрос на металлы для новой энергетики и конкуренция сверхдержав. Станет ли регион центром силы, зависит от сильных, прозрачных институтов и преодоления раскола в обществе.
-->

---

<div class="kicker">Фото</div>

# Источники

<div class="credits-grid credit">
<div><i>rio</i> · Arne Müseler · CC BY-SA 3.0 de · Wikimedia Commons</div>
<div><i>potosi</i> · Jbmurray · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>cusco</i> · Diego Delso · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>salvador</i> · Paul R. Burley · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>favela</i> · Alex Vieira from SP, BR · CC BY 2.0 · Wikimedia Commons</div>
<div><i>monterrey</i> · Daniel Escobedo · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>maquila</i> · Isaacvp · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>border</i> · Tomascastelazo · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>caravan</i> · Wotancito · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>maracaibo</i> · Wilfredo Rodríguez (Wilfredor) · CC0 · Wikimedia Commons</div>
<div><i>caracas</i> · Wilfredo Rodríguez (Wilfredor) · CC0 · Wikimedia Commons</div>
<div><i>lapaz</i> · Wawitasny7 · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>santiago</i> · 3BRBS · CC BY-SA 3.0 · Wikimedia Commons</div>
<div><i>baires</i> · Dpalma01 · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>soy</i> · Coordenação-Geral de Observação da Terra/INPE · CC BY-SA 2.0 · Wikimedia Commons</div>
<div><i>santos</i> · Photograph by Mike Peel (www.mikepeel.net). · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>uyuni</i> · Diego Delso · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>atacama</i> · Coordenação-Geral de Observação da Terra/INPE · CC BY-SA 2.0 · Wikimedia Commons</div>
<div><i>chuqui</i> · Diego Delso · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>panama</i> · GameOfLight · CC BY-SA 3.0 · Wikimedia Commons</div>
<div><i>machu</i> · Diego Delso · CC BY-SA 4.0 · Wikimedia Commons</div>
<div><i>amazon</i> · lubasi · CC BY-SA 2.0 · Wikimedia Commons</div>
</div>
