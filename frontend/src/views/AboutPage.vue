<template>
  <div class="container about">
    <div class="card">
      <h1>О проекте «КарьерныйПуть»</h1>
      <p>Мы создаём прозрачную аналитику трудоустройства выпускников российских вузов, помогая студентам, родителям и исследователям принимать взвешенные решения.</p>
      
      <h2>Наша миссия</h2>
      <p>«КарьерныйПуть» — это независимая аналитическая платформа, которая агрегирует и визуализирует данные о трудоустройстве выпускников более 300 российских университетов. Мы верим, что открытые данные о карьерных перспективах — это ключ к более справедливому и эффективному выбору образования.</p>
      <p>Платформа предоставляет инструменты для сравнения вузов по ключевым метрикам трудоустройства, анализа динамики рынка труда и изучения отраслевых трендов.</p>
      
      <div class="features">
        <div class="feature">
          <h3>Актуальные данные</h3>
          <p>Ежеквартальное обновление данных из официальных источников и партнёров</p>
        </div>
        <div class="feature">
          <h3>Интерактивная аналитика</h3>
          <p>Визуализации и дашборды для глубокого изучения трендов рынка труда</p>
        </div>
        <div class="feature">
          <h3>Охват страны</h3>
          <p>Данные по всем регионам России, более 300 университетов и 50 направлений</p>
        </div>
        <div class="feature">
          <h3>Для всех</h3>
          <p>Удобный интерфейс для студентов, родителей, исследователей и HR-специалистов</p>
        </div>
      </div>
      
      <h2>Свяжитесь с нами</h2>
      <p>Вопросы, предложения по данным и сотрудничеству: <a href="mailto:info@careertrace.ru">info@careertrace.ru</a></p>
    </div>
  </div>
</template>

<style scoped>
.about { padding: 2rem 0; }
.about h1 { margin-bottom: 1rem; }
.about h2 { margin-top: 1.5rem; margin-bottom: 0.5rem; }
.about p { margin-bottom: 1rem; color: var(--text-muted); }
.features { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 1.5rem; margin: 2rem 0; }
.feature { background: var(--gray-bg); padding: 1rem; border-radius: var(--radius); }
.feature h3 { margin-bottom: 0.5rem; color: var(--primary-dark); }
</style>
