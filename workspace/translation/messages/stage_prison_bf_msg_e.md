# `stage_prison_bf_msg_e.mes`

- Строк: **10**.
- Единица редактирования: один адрес MES; соседние адреса остаются в этом же файле.
- Источники внутри каждого адреса: English, 日本語, текущий Hellbringer и Metallist.
- Сюжетный контекст: [07](../context/STORY/07-dark-south-vale.md), [08](../context/STORY/08-historical-society-and-prison.md).

[К индексу сообщений](../MESSAGE-INDEX.md)

## `stage_prison_bf_msg_e[0000]`

**English**

~~~text
I'd better not poke around in
	there. I don't think I wanna
	see what's inside.<SEPARATORB>
~~~

**日本語**

~~~text
ここを調べるのはやめよう
	何が入っているかわからない<SEPARATORB>
~~~

**Hellbringer**

~~~text
Лучше туда не лезть. Не хочу
	знать, что там внутри.<SEPARATORB>
~~~

**Metallist**

~~~text
Лучше мне туда не лезть.
	Не думаю, что хочу увидеть то,
	что там внутри.<SEPARATORB>
~~~

**Перевод**

~~~text
Лучше туда не лезть. Не хочу
	знать, что там внутри.<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0001]`

**English**

~~~text
There's a hole in the floor.
	I can't see the bottom.

How far does this thing go?

Will you go down?<SELECT-YES-OR-NO>
~~~

**日本語**

~~~text
床に穴が空いている
	底は見えない<STRING-END><WAIT>どこに続いているのだろうか……<STRING-END><WAIT>降りますか？<SELECT-YES-OR-NO-LE>
~~~

**Hellbringer**

~~~text
В полу дыра. Я не вижу дна.

Насколько она глубокая...?

Спрыгнуть?<SELECT-YES-OR-NO>
~~~

**Metallist**

~~~text
В полу дыра. Я не вижу дна.

Насколько глубоко там может быть...?

Спрыгнуть вниз?<SELECT-YES-OR-NO>
~~~

**Перевод**

~~~text
В полу дыра. Я не вижу дна.

Насколько она глубокая...?

Спуститься?<SELECT-YES-OR-NO>
~~~

**Комментарий**

Предварительно согласован только вопрос «Спуститься?». Японское 降りますか？ обозначает движение вниз и допускает прыжок в провал за дверями морга. Konami описывает прыжки на этом отрезке вместе. [Значение «спуститься» и основание формулы](stage_delusion_3_msg_e.md#stage_delusion_3_msg_e0004) · [Konami, с. 77](https://www.silenthillmemories.net/publications/guides/silent_hill_2_official_guide.pdf#page=79) · [Прохождение тюрьмы](https://www.silenthillmemories.net/sh2/walkthrough_09_toluca_prison_en.htm)

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0002]`

**English**

~~~text
Another hole... Do I really have to
	drop through it?

Will you go down?<SELECT-YES-OR-NO>
~~~

**日本語**

~~~text
また穴だ……
	落ちて行くしかないのか……？<STRING-END><WAIT>降りますか？<SELECT-YES-OR-NO-LE>
~~~

**Hellbringer**

~~~text
Еще одна дыра... неужели нет
	другого выхода, кроме как
	спрыгнуть...?

Спрыгнуть?<SELECT-YES-OR-NO>
~~~

**Metallist**

~~~text
Еще одна дыра... Мне обязательно
	нужно в нее прыгать...?

Спрыгнуть вниз?<SELECT-YES-OR-NO>
~~~

**Перевод**

~~~text
Еще одна дыра... неужели нет
	другого выхода, кроме как
	спрыгнуть...?

Спуститься?<SELECT-YES-OR-NO>
~~~

**Комментарий**

Предварительно согласован только вопрос «Спуститься?». Перед вторым провалом, ведущим к лифту, Джеймс говорит о падении (落ちて行く), а в самом вопросе стоит общее 降りますか？. Русское «спуститься» сохраняет эту смену формулировки и подходит для перемещения вниз через провал. [Значение «спуститься» и основание формулы](stage_delusion_3_msg_e.md#stage_delusion_3_msg_e0004) · [Konami, с. 77](https://www.silenthillmemories.net/publications/guides/silent_hill_2_official_guide.pdf#page=79) · [Прохождение тюрьмы](https://www.silenthillmemories.net/sh2/walkthrough_09_toluca_prison_en.htm)

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0003]`

**English**

~~~text
It looks like the lock is broken.
	I can't open it.

As I approach the door, I get
	a whiff of some rotten smell
	coming from inside.<SEPARATORB>
~~~

**日本語**

~~~text
鍵が壊れているようだ
	開けることはできない<STRING-END><WAIT>扉に近づくと何かが
	腐ったような臭いがする<SEPARATORB>
~~~

**Hellbringer**

~~~text
Похоже, замок сломан.
	Не получается его открыть.

Возле двери чувствуется
	гнилостный запах.<SEPARATORB>
~~~

**Metallist**

~~~text
Похоже, замок сломан.
	Я не могу его открыть.

Кода я подхожу к двери, то чувствую
	запах гнили, идущий изнутри.<SEPARATORB>
~~~

**Перевод**

~~~text
Похоже, замок сломан.
	Не получается его открыть.

Возле двери чувствуется
	гнилостный запах.<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0004]`

**English**

~~~text
The corpse smells nauseatingly
	of rotten flesh.<SEPARATORB>
~~~

**日本語**

~~~text
死体は腐臭を漂わせている<SEPARATORB>
~~~

**Hellbringer**

~~~text
Труп тошнотворно пахнет
	разложившейся плотью.<SEPARATORB>
~~~

**Metallist**

~~~text
От трупа исходит тошнотворный
	запах гниющей плоти.<SEPARATORB>
~~~

**Перевод**

~~~text
Труп тошнотворно пахнет
	разложившейся плотью.<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0005]`

**English**

~~~text
This corpse... into this hole?<SEPARATORB>
~~~

**日本語**

~~~text
この死体は……　この穴に？<SEPARATORB>
~~~

**Hellbringer**

~~~text
Это труп... в этой дыре?<SEPARATORB>
~~~

**Metallist**

~~~text
Этот труп... в эту дыру?<SEPARATORB>
~~~

**Перевод**

~~~text
Это труп... в этой дыре?<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0006]`

**English**

~~~text
Did that just move or was it 
	only my imagination?<SEPARATORB>
~~~

**日本語**

~~~text
……今　動いたような気がするのは
	気のせいだろうか<SEPARATORB>
~~~

**Hellbringer**

~~~text
...Он только что пошевелился или 
	мне показалось?<SEPARATORB>
~~~

**Metallist**

~~~text
...Он пошевелился, или мне показалось?<SEPARATORB>
~~~

**Перевод**

~~~text
...Он только что пошевелился или 
	мне показалось?<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0007]`

**English**

~~~text
My God...
	In the hole...

... I didn't see that.<SEPARATORB>
~~~

**日本語**

~~~text
……なんてひどい
	穴の奥に……<STRING-END><WAIT>……見なかったことにしよう<SEPARATORB>
~~~

**Hellbringer**

~~~text
......Боже мой.
	В дыре...

...я этого не видел.<SEPARATORB>
~~~

**Metallist**

~~~text
...Боже мой.
	В дыре...

...Лучше бы я этого не видел.<SEPARATORB>
~~~

**Перевод**

~~~text
......Боже мой.
	В дыре...

...я этого не видел.<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0008]`

**English**

~~~text
A horrible smell is coming
	from the hole.<SEPARATORB>
~~~

**日本語**

~~~text
穴の中から腐敗臭がする<SEPARATORB>
~~~

**Hellbringer**

~~~text
Из дыры ужасно пахнет.<SEPARATORB>
~~~

**Metallist**

~~~text
Из дыры исходит ужасный запах.<SEPARATORB>
~~~

**Перевод**

~~~text
Из дыры ужасно пахнет.<SEPARATORB>
~~~

**Статус:** `унаследован`

## `stage_prison_bf_msg_e[0009]`

**English**

~~~text
There's something in the hole.
	It looks like...

It's all dismembered...
	No, I can't look anymore...<SEPARATORB>
~~~

**日本語**

~~~text
穴の奥に何かある
	あれは……<STRING-END><WAIT>バラバラな……いや　やめよう
	これ以上は見るのもつらい<SEPARATORB>
~~~

**Hellbringer**

~~~text
В дыре что-то есть.
	Похоже на...

Все расчленено... нет, я не могу
	больше смотреть...<SEPARATORB>
~~~

**Metallist**

~~~text
В дыре что-то есть.
	Похоже на...

Расчлененный труп... Нет, я не могу...
	Я не могу больше на это смотреть...<SEPARATORB>
~~~

**Перевод**

~~~text
В дыре что-то есть.
	Похоже на...

Все расчленено... нет, я не могу
	больше смотреть...<SEPARATORB>
~~~

**Статус:** `унаследован`
