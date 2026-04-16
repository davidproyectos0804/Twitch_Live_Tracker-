let prev = {};

function notify(name) {
  if (Notification.permission === "granted") {
    new Notification("🔴 En directo", {
      body: `${name} ha empezado a streamear`
    });
  }
}

function render(data) {
  const lista = document.getElementById("lista");
  lista.innerHTML = "";

  data.forEach(s => {

    if (s.live && !prev[s.name]) notify(s.name);
    prev[s.name] = s.live;

    const card = document.createElement("div");

    const glow = s.live
      ? "shadow-green-500/20 border-green-500/30"
      : "shadow-zinc-800/20 border-zinc-800";

    card.className = `
      group relative overflow-hidden
      flex items-center justify-between
      p-5 rounded-2xl border
      bg-gradient-to-br from-zinc-900 to-zinc-950
      hover:scale-[1.02] transition
      ${glow}
    `;

    card.innerHTML = `
      <a href="${s.url}" target="_blank"
         class="flex items-center gap-4">

        <div class="relative">
          <img src="${s.avatar}"
               class="w-12 h-12 rounded-full ring-2 ring-zinc-700 group-hover:ring-white transition"/>

          ${s.live ? `
            <span class="absolute -bottom-1 -right-1 w-3 h-3 bg-red-500 rounded-full animate-pulse"></span>
          ` : ""}
        </div>

        <div>
          <p class="text-lg font-semibold group-hover:text-white">
            ${s.name}
          </p>

          <p class="text-sm text-zinc-400">
            ${s.game ? `🎮 ${s.game}` : "Offline"}
          </p>
        </div>
      </a>

      <div class="text-sm font-bold">
        ${s.live
          ? `<span class="text-red-400">LIVE</span>`
          : `<span class="text-zinc-500">OFF</span>`
        }
      </div>
    `;

    lista.appendChild(card);
  });
}

async function load() {
  const res = await fetch("/api/streamers");
  const data = await res.json();
  render(data);
}

Notification.requestPermission();

load();
setInterval(load, 20000);