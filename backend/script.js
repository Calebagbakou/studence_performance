const formulaire = document.getElementById("formulaire");
const resultat = document.getElementById("resultat");

formulaire.addEventListener("submit", async (event) => {
    event.preventDefault();
    resultat.textContent = "Calcul en cours…";

    const donnees = Object.fromEntries(new FormData(formulaire).entries());
    formulaire.querySelectorAll('input[type="number"]').forEach((champ) => {
    donnees[champ.name] = Number(champ.value);
    });

    try {
    const reponse = await fetch("https://student-performance-1-6fst.onrender.com/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(donnees)
    });

    const contenu = await reponse.json();
    if (!reponse.ok) {
        throw new Error(JSON.stringify(contenu.detail ?? contenu));
    }

    resultat.textContent =
        `Note finale prédite : ${Number(contenu.note_finale_predite).toFixed(2)} / 20`;
    } catch (erreur) {
    resultat.textContent = `Erreur : ${erreur.message}`;
    }
});
