<template>
  <header class="header">
    <div class="container header__inner">
      <div class="logo">
        <img src="/logo.svg" alt="CareerTrace" class="logo__img" />
        <span class="logo__text">КарьерныйПуть</span>
      </div>
      <nav class="nav">
        <router-link to="/" class="nav__link">Главная</router-link>
        <router-link to="/dashboard" class="nav__link">Дашборд</router-link>
        <router-link to="/universities" class="nav__link">Вузы</router-link>
        <router-link to="/articles" class="nav__link">Статьи</router-link>
        <router-link to="/about" class="nav__link">О проекте</router-link>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.header {
  background: white;
  border-bottom: 1px solid var(--gray-border);
  position: sticky;
  top: 0;
  z-index: 10;
}
.header__inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 70px;
}
.logo {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.logo__img {
  height: 32px;
}
.logo__text {
  font-weight: 700;
  font-size: 1.25rem;
  color: var(--primary);
}
.nav {
  display: flex;
  gap: 2rem;
}
.nav__link {
  text-decoration: none;
  color: var(--text-dark);
  font-weight: 500;
  transition: color 0.2s;
}
.nav__link:hover, .router-link-active {
  color: var(--primary);
}
</style>