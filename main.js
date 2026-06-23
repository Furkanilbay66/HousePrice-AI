// static/js/main.js

// ============================================
// HAMBURGER MENÜ
// ============================================
document.addEventListener("DOMContentLoaded", function () {
  const hamburger = document.querySelector(".hamburger");
  const navMenu = document.querySelector(".nav-menu");

  if (hamburger) {
    hamburger.addEventListener("click", function () {
      navMenu.classList.toggle("active");
    });
  }
});

// ============================================
// FORM VALİDASYON
// ============================================
document.addEventListener("DOMContentLoaded", function () {
  const forms = document.querySelectorAll("form");

  forms.forEach((form) => {
    form.addEventListener("submit", function (e) {
      const inputs = form.querySelectorAll("input[required]");
      let valid = true;

      inputs.forEach((input) => {
        if (!input.value || input.value.trim() === "") {
          valid = false;
          input.style.borderColor = "#e74c3c";
        } else {
          input.style.borderColor = "#27ae60";
        }
      });

      if (!valid) {
        e.preventDefault();
        alert("Lütfen tüm alanları doldurun!");
      }
    });
  });
});

// ============================================
// TAHMİN FORMU - OTOMATİK GÜNCELLEME
// ============================================
document.addEventListener("DOMContentLoaded", function () {
  const inputs = document.querySelectorAll(".predict-form input");

  inputs.forEach((input) => {
    input.addEventListener("change", function () {
      // Değişiklik olduğunda otomatik gönderme
      // Bu özellik isteğe bağlı
    });
  });
});

// ============================================
// SAYFA YÜKLENME ANİMASYONU
// ============================================
document.addEventListener("DOMContentLoaded", function () {
  const cards = document.querySelectorAll(
    ".stat-card, .feature-card, .performance-card, .analysis-card",
  );

  cards.forEach((card, index) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";

    setTimeout(
      () => {
        card.style.transition = "all 0.5s ease";
        card.style.opacity = "1";
        card.style.transform = "translateY(0)";
      },
      100 * (index + 1),
    );
  });
});

// ============================================
// API TEST
// ============================================
async function testAPI() {
  try {
    const response = await fetch("/health");
    const data = await response.json();
    console.log("✅ API Sağlık Durumu:", data);
  } catch (error) {
    console.error("❌ API Hatası:", error);
  }
}

// API testini başlat
testAPI();

console.log("🚀 HousePrice AI başarıyla yüklendi!");
