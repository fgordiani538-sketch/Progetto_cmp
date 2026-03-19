ricarica_btn = document.getElementById("ricarica_btn");
tabella = document.getElementById("out");
search = document.getElementById("search");
search_btn = document.getElementById("search_btn")
async function apiGet(url) {
    const res = await fetch(url)
    const json = await res.json();

    if (!res.ok || !json.ok) throw new Error(json.error || "Errore API");

    return json.data;
}

async function load(url) {
    const rows = await apiGet(url);
    tabella.innerHTML = renderTable(rows);
}

function renderTable(rows) {
    if (rows.lenght <= 0) return "<p>Nessun record</p>";

    return `
            <table>
                ${rows.map(r => `
                    <tr>
                        <td class="id_prodotto">${r.id}</td>
                        <td>${r.nome}</td>
                        <td>${r.prezzo}</td>
                    </tr>
                `).join('')}
            </table>`;
    
}

ricarica_btn.addEventListener("click", () => {
    load("/api/prodotti");
})

search_btn.addEventListener("click", () => {
    const q = search.value.trim();
    const url = q 
                ? '/api/prodotti?q=${encodeURIComponent(q)}'
                 : "/api/prodotti";
    load(url);
});