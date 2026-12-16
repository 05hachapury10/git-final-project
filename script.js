const choice = (arr) => arr[Math.floor(Math.random() * arr.length)];

function generateName() {
    return choice(["Арагорн", "Леголас", "Гэндальф", "Торин", "Эовин", "Лилит", "Рейстлин"]);
}

function rollDice(sides = 6) {
    return Math.floor(Math.random() * sides) + 1;
}

function assignStats() {
    const statNames = ["Сила", "Ловкость", "Телосложение", "Интеллект", "Мудрость", "Харизма"];
    const stats = {};
    statNames.forEach(stat => {
        stats[stat] = rollDice(6) + rollDice(6) + rollDice(6);
    });
    return stats;
}

function generateRace() {
    return choice(["Человек", "Эльф", "Дварф", "Полурослик", "Тифлинг", "Орк"]);
}

function generateClass() {
    return choice(["Воин", "Маг", "Плут", "Жрец", "Следопыт", "Бард"]);
}

function calculateModifier(statValue) {
    return Math.floor((statValue - 10) / 2);
}

function generateBackstory() {
    const beginnings = [
        "Вырос в трущобах большого города и",
        "Был изгнан из родного клана, поэтому",
        "С детства изучал древние свитки и"
    ];
    const endings = [
        "теперь ищет способ вернуть утраченную честь.",
        "путешествует по миру в поисках редких артефактов.",
        "никому не доверяет, кроме своего верного оружия."
    ];
    return `${choice(beginnings)} ${choice(endings)}`;
}

function formatCharacterCard(name, race, charClass, stats, backstory) {
    let card = `=== КАРТОЧКА ПЕРСОНАЖА ===\n`;
    card += `Имя: ${name} | Раса: ${race} | Класс: ${charClass}\n`;
    card += `--- Характеристики ---\n`;
    for (const [stat, val] of Object.entries(stats)) {
        const mod = calculateModifier(val);
        const sign = mod >= 0 ? "+" : "";
        card += `${stat}: ${val} (${sign}${mod})\n`;
    }
    card += `--- История ---\n${backstory}`;
    return card;
}

document.getElementById("generate-btn").addEventListener("click", () => {
    const card = formatCharacterCard(
        generateName(),
        generateRace(),
        generateClass(),
        assignStats(),
        generateBackstory()
    );
    document.getElementById("result-area").textContent = card;
});
