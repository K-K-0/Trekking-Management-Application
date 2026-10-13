<template>
  <div class="sidebar">

    <h3>☰ Menu</h3>

    <a href="#">🏠 Dashboard</a>
    <a href="#">🥾 Treks</a>
    <a href="#">👨‍💼 Trekking Staff</a>
    <a href="#">👥 Users (Trekker)</a>
    <a href="#">📅 Bookings</a>
    <a href="#">🔍 Search</a>
    <a href="#">📄 Reports</a>
    <a href="#">⚙️ Settings</a>
    <a href="#">🚪 Logout</a>

  </div>
</template>

<style>
.sidebar {
  width: 220px;
  height: 100vh;
  background: white;
  border-right: 1px solid #ccc;
}

.sidebar h3 {
  padding: 20px;
  margin: 0;
}

.sidebar a {
  display: block;
  padding: 15px 20px;
  text-decoration: none;
  color: black;
}

.sidebar a:hover {
  background: #f0f0f0;
}

.sidebar a:first-of-type {
  background: #eaf2ff;
  color: blue;
  font-weight: bold;
}
</style>