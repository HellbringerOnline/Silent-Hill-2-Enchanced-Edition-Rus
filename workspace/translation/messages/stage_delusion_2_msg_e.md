# `stage_delusion_2_msg_e.mes`

- Строк: **5**.
- Единица редактирования: один адрес MES; соседние адреса остаются в этом же файле.
- Источники внутри каждого адреса: English, 日本語, текущий Hellbringer и Metallist.
- Сюжетный контекст: [11](../context/STORY/11-lakeview-after-tape-and-endings.md).

[К индексу сообщений](../MESSAGE-INDEX.md)

## `stage_delusion_2_msg_e[0000]`

**English**

~~~text
The hole's dark and I can't see
	anything.

Will you jump down?<SELECT-YES-OR-NO>
~~~

**日本語**

~~~text
穴の中は暗く何も見えない<STRING-END><WAIT>飛び降りますか？<SELECT-YES-OR-NO-LE>
~~~

**Hellbringer**

~~~text
В дыре темно, и ничего не видно.

Спрыгнуть?<SELECT-YES-OR-NO>
~~~

**Metallist**

~~~text
В дыре темно, я не могу ничего
	разглядеть.

Прыгнуть вниз?<SELECT-YES-OR-NO>
~~~

**Перевод**

~~~text
В яме темно, ничего не видно.

Спрыгнуть?<SELECT-YES-OR-NO>
~~~

**Комментарий**

Джеймс смотрит в провал и после прыжка оказывается в колодце. «Спуститься в колодец» описывает направление и цель движения. В игровом вопросе 飛び降りますか？ прямо назван прыжок вниз, поэтому закреплено «Спрыгнуть?». Konami также описывает прыжок глаголом 飛び込む. У Арсеньева описание темноты построено сходным образом — «Вокруг нашего костра было темно — ничего не видно». [Словарное значение «спуститься»](stage_delusion_3_msg_e.md#stage_delusion_3_msg_e0004) · [Konami, с. 73](https://www.silenthillmemories.net/publications/guides/silent_hill_2_official_guide.pdf#page=75) · [BradyGames, с. 95](https://www.silenthillmemories.net/publications/guides/silent_hill_2_official_strategy_guide_brady.pdf#page=96) · [Кузнецов, «спрыгнуть»](https://gufo.me/dict/kuznetsov/спрыгнуть) · [Арсеньев, «Дерсу Узала»](https://www.100bestbooks.ru/files/Arseniev_Dersu_Uzala.pdf#page=5)

**Статус:** `контекст-проверен`

## `stage_delusion_2_msg_e[0001]`

**English**

~~~text
Some kind of document
	is lying here.

<COLOR-BLUE>September 11, 1820
	Prisoner number: C-221

I can't read the rest.
	What is this?<SEPARATORB>
~~~

**日本語**

~~~text
書類らしきものが置いてある<STRING-END><WAIT><COLOR-BLUE-LE>１８２０年９月１１日
	受刑者番号：Ｃ－２２１<STRING-END><WAIT>後はよく読めない
	これはいったい……？<SEPARATORB>
~~~

**Hellbringer**

~~~text
Какой-то документ.

<COLOR-BLUE>11 сентября 1820 г.
	Номер заключенного: C-221

Остальное не разобрать.
	Что это...?<SEPARATORB>
~~~

**Metallist**

~~~text
Здесь лежит какой-то документ.

<COLOR-BLUE>11 сентября 1820 года
	Номер заключенного: C-221

Не могу разобрать остальное.
	Что это...?<SEPARATORB>
~~~

**Перевод**

~~~text
На столе какая-то бумага.

<COLOR-BLUE>11 сентября 1820 года
	Номер заключённого: C-221

Остальное не разобрать.
	Что это за документ?..<SEPARATORB>
~~~

**Комментарий**

Руководство помещает документ на столе. В японском Джеймс сначала замечает что-то похожее на документ, а после даты и номера недоумевает, что это за запись. «Бумага» передаёт первое впечатление, «документ» уточняет предмет вопроса. У Лескова Висленев спрашивает «Что это за бумага?» о листе, который оказывается дарственной записью. [Piggyback, с. 88](https://archive.org/download/SHTheOfficialStrategyGuideGerman/page/n87.jpg) · [Лесков, «На ножах»](https://rvb.ru/leskov/01text/na_nozhah/06-15.htm)

**Статус:** `контекст-проверен`

## `stage_delusion_2_msg_e[0002]`

**English**

~~~text
A photo is hanging here.

<CENTER-PARAGRAPH><COLOR-BLUE>Toluca Prison Camp

<CENTER-PARAGRAPH><COLOR-BLUE>Built during the Civil War.
	Later became Toluca Prison.<SEPARATORB>
~~~

**日本語**

~~~text
写真が飾られている<STRING-END><WAIT><CENTER-PARAGRAPH-LE><COLOR-BLUE-LE>トルーカ捕虜収容所<STRING-END><WAIT><CENTER-PARAGRAPH-LE><COLOR-BLUE-LE>南北戦争時代に建築された収容所
	後のトルーカ刑務所である<SEPARATORB>
~~~

**Hellbringer**

~~~text
Фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Тюремный лагерь Толука

<CENTER-PARAGRAPH><COLOR-BLUE>Построен во время Гражданской войны.
	Впоследствии стал тюрьмой Толука.<SEPARATORB>
~~~

**Metallist**

~~~text
Здесь висит фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Лагерь для военнопленных Толука.

<CENTER-PARAGRAPH><COLOR-BLUE>Построен во время Гражданской Войны.
	Впоследствии стал тюрьмой Толука.<SEPARATORB>
~~~

**Перевод**

~~~text
Фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Лагерь для военнопленных Толука

<CENTER-PARAGRAPH><COLOR-BLUE>Построен во время Гражданской войны.
	Впоследствии стал тюрьмой Толука.<SEPARATORB>
~~~

**Комментарий**

[«Лагерь для военнопленных»](../context/GLOSSARY-NOTES.md#toluca-prison-camp) передаёт исходное назначение учреждения. Заголовок задаёт подлежащее для обеих фраз этикетки. «Построен во время» датирует постройку, «впоследствии стал тюрьмой» сообщает о смене назначения. Похожая последовательность есть в описании дома, позднее использованного под казённую аптеку. [Архитектурный справочник, т. 1](https://ru.djvu.online/file/44JMWpLbHNOW3).

Руководство Konami называет экспонат фотографией лагеря для военнопленных. «Фотография.» — реплика осмотра Джеймса, название и история лагеря — музейная подпись. Хронология уточняет годы постройки и преобразования в тюрьму — 1862 и 1866. [Konami, с. 67](https://www.silenthillmemories.net/publications/guides/silent_hill_2_complete_guide_world_guide.pdf#page=70) · [Lost Memories, с. 6–7](https://www.silenthillmemories.net/lost_memories/guide/006-007_en.htm)

**Статус:** `контекст-проверен`

## `stage_delusion_2_msg_e[0003]`

**English**

~~~text
A photo is hanging here.

<CENTER-PARAGRAPH><COLOR-BLUE>Death by Skewering

<CENTER-PARAGRAPH><COLOR-BLUE>An execution at the prison.
	Death by skewering or strangling.
	To choose his death is the
	prisoner's last taste of freedom.<SEPARATORB>
~~~

**日本語**

~~~text
写真が飾られている<STRING-END><WAIT><CENTER-PARAGRAPH-LE><COLOR-BLUE-LE>串刺しにされる受刑者<STRING-END><WAIT><CENTER-PARAGRAPH-LE><COLOR-BLUE-LE>刑務所で行われる処刑風景である
	刺殺か絞殺か　その選択は
	囚人たちに許される最後の自由となる<SEPARATORB>
~~~

**Hellbringer**

~~~text
Фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Смерть через посажение на кол

<CENTER-PARAGRAPH><COLOR-BLUE>Смертная казнь в тюрьме.
	Смерть через посажение на кол
	или повешение.
	Выбор (вида смертной казни) способа казни - последний
	глоток свободы для заключенного.<SEPARATORB>
~~~

**Metallist**

~~~text
Здесь висит фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Смерть через посажение на кол

<CENTER-PARAGRAPH><COLOR-BLUE>Казнь в тюрьме.
	Смерть через посажение на кол
	или повешение. Возможность
	выбора смерти есть последний
	глоток свободы заключенного.<SEPARATORB>
~~~

**Перевод**

~~~text
Фотография.

<CENTER-PARAGRAPH><COLOR-BLUE>Посажение на кол

<CENTER-PARAGRAPH><COLOR-BLUE>На снимке изображена сцена
	казни в тюрьме. Выбор между
	посажением на кол и удавлением —
	последняя свобода осуждённого.<SEPARATORB>
~~~

**Комментарий**

На снимке видны фигуры на кольях. Заголовок называет этот способ казни [историческим термином «посажение на кол»](../context/GLOSSARY-NOTES.md#death-by-skewering). Связь с тюрьмой сообщает подпись. «На снимке изображена сцена» описывает сюжет изображения. Такой оборот есть в [отчёте Эрмитажа, с. 52](https://www.hermitagemuseum.org/uploads/files/otchet_2017.pdf#page=52).

«Удавление» передаёт 絞殺 и английское strangling. У Эренбурга встречается «казнь через удавление». В японской подписи оба способа казни сразу связаны с последней свободой осуждённого. Русская фраза «Выбор между…» сохраняет эту связь. [Дайдзисэн, 絞殺](https://kotobank.jp/word/絞殺-62094) · [МАС, «удавление»](https://kartaslov.ru/значение-слова/удавление)

**Статус:** `контекст-проверен`

## `stage_delusion_2_msg_e[0004]`

**English**

~~~text
A painting is hanging here.

<CENTER-PARAGRAPH><COLOR-BLUE>Crimson and White Banquet
	for the Gods<SEPARATORB>
~~~

**日本語**

~~~text
絵が飾られている<STRING-END><WAIT><CENTER-PARAGRAPH-LE><COLOR-BLUE-LE>神に捧げる赤と白の宴<SEPARATORB>
~~~

**Hellbringer**

~~~text
Картина.

<CENTER-PARAGRAPH><COLOR-BLUE>Багрово-белый пир в честь богов<SEPARATORB>
~~~

**Metallist**

~~~text
Здесь висит картина.

<CENTER-PARAGRAPH><COLOR-BLUE>Багряно-белый Пир в честь Богов<SEPARATORB>
~~~

**Перевод**

~~~text
Картина.

<CENTER-PARAGRAPH><COLOR-BLUE>Багрово-белый пир в честь богов<SEPARATORB>
~~~

**Комментарий**

«Картина.» — реплика осмотра Джеймса. Следом идёт [название картины с обоснованием цветового образа, посвящения и написания](../context/GLOSSARY-NOTES.md#crimson-white-banquet).

**Статус:** `контекст-проверен`
