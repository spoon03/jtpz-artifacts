# JTPZ-40: Посетитель оставляет заявку на обратный звонок

| Field | Value |
|-------|-------|
| **Status** | Сделать |
| **Type** | История |
| **Priority** | Medium |
| **Assignee** | Unassigned |
| **Reporter** | Федоров Михаил Сергеевич |
| **Created** | 2026-05-03 |
| **Updated** | 2026-05-10 |
| **Labels** | None |
| **Components** | None |

## Description

<p>Посетитель сайта заполняет форму (имя, телефон, удобное время), нажимает «Заказать звонок», видит подтверждение.</p>

<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>Acceptance Criteria</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>Форма содержит поля: *<b>Имя</b>* (обязательное, 2–50 символов), *<b>Телефон</b>* (обязательное, формат `<ins>7XXXXXXXXXX` — только РФ, ровно 11 цифр после `</ins>`), *<b>Удобное время</b>* (выпадающий список: «В течение часа» / «Сегодня до 18:00» / «Завтра» / «Без разницы»), *<b>Комментарий</b>* (опционально, до 500 символов).</li>
	<li>Кнопка «Заказать звонок» по умолчанию *<b>disabled</b>*, активируется только когда все обязательные поля валидны.</li>
	<li>После нажатия идёт POST-запрос на `/api/requests`, при успехе — редирект на `/success` с текстом «Спасибо, мы позвоним вам в выбранное время».</li>
	<li>При ошибке сети или валидации — inline-ошибка у соответствующего поля (красная подпись под полем).</li>
	<li>Повторная отправка одной и той же формы с одинаковыми данными в течение 60 секунд должна быть отклонена (защита от двойного клика).</li>
	<li>Страница /success должна содержать кнопку «Заказать ещё», возвращающую на форму.</li>
</ul>


<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>API-контракт (для US-1)</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>`POST /api/requests`</li>
	<li>*<b>Request:</b>* `Content-Type: application/json`<br/>
    ```json
    {
      "name": "string (2-50)",
      "phone": "string (+7XXXXXXXXXX)",
      "preferred_time": "within_hour | today_until_18 | tomorrow | any",
      "comment": "string (optional, max 500)"
    }
<p>    ```</p></li>
	<li>*<b>Success response: `201 Created`</b>*<br/>
    ```json
    {"id": 123, "status": "accepted", "created_at": "2026-04-23T10:15:00Z"}
<p>    ```</p></li>
	<li>*<b>Validation error: `400 Bad Request`</b>*<br/>
    ```json<br/>
    {"error": "validation_failed", "fields": {"phone": "invalid format"}}<br/>
    ```</li>
	<li>*<b>Rate limit: `429 Too Many Requests`</b>* — при попытке повторной отправки с теми же данными в течение 60 сек.</li>
	<li>Ответ всегда JSON, `Content-Type: application/json; charset=utf-8`.</li>
</ul>


<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>UI mockup (текстом) для US-1</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>Страница центрирована, максимальная ширина контента 480px.</li>
	<li>Сверху — заголовок h1 «Закажите обратный звонок» (шрифт жирный, ~28px).</li>
	<li>Подзаголовок — «Перезвоним в удобное вам время» (цвет #666, ~16px).</li>
	<li>Форма в карточке с белым фоном и тенью, padding 24px.</li>
	<li>Поля формы расположены вертикально, каждое поле = label сверху + input снизу, gap между полями 16px.</li>
	<li>Placeholder'ы: Имя — «Иван Иванов», Телефон — «+7 900 123 45 67», Комментарий — «Например: удобно звонить после обеда».</li>
	<li>Выпадающий список «Удобное время» — первый элемент отображается как «Выберите время», при выборе становится выбранное значение.</li>
	<li>Кнопка «Заказать звонок» — 100% ширины формы, высота 48px, синий фон (#2563eb), белый текст, скругление 8px. В disabled-состоянии — прозрачность 50%, cursor: not-allowed.</li>
	<li>Под кнопкой мелким шрифтом (#888, 12px): «Нажимая кнопку, вы соглашаетесь с обработкой персональных данных».</li>
	<li>На мобильных (&lt;600px) — форма занимает всю ширину с padding 16px.</li>
</ul>


<p>&#8212;</p>

<ol>
	<li>
	<ol>
		<li>Non-Functional Requirements (US-1)</li>
	</ol>
	</li>
</ol>


<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>Безопасность</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>SQL-запросы — только через параметризацию (никакой конкатенации строк).</li>
	<li>`POST /api/requests` — публичный эндпоинт (без Basic Auth).</li>
	<li>`POST /api/requests` имеет rate-limit: не более одной одинаковой заявки с одного IP в 60 секунд.</li>
	<li>Cookies не используются (нет сессий).</li>
</ul>


<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>Данные</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>Телефон, принятый формой и сохранённый в БД, должен храниться в нормализованном виде `+7XXXXXXXXXX` (только цифры с плюсом, без пробелов и дефисов), независимо от того, как был введён в форму.</li>
	<li>`created_at` в ответе API — формат `YYYY-MM-DDTHH:MM:SS+03:00` (часовой пояс Europe/Moscow).</li>
</ul>


<ol>
	<li>
	<ol>
		<li>
		<ol>
			<li>Доступность (a11y)</li>
		</ol>
		</li>
	</ol>
	</li>
</ol>


<ul class="alternate" type="square">
	<li>Все input'ы имеют связанный `&lt;label for="..."&gt;`.</li>
	<li>Кнопка submit доступна по Enter из любого поля формы.</li>
	<li>Видимый focus-outline на всех интерактивных элементах.</li>
</ul>



