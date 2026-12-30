// Bestätigung per E-Mail an die Person, die ein Formular abgeschickt hat.
//
// Netlify ruft `formSubmitted` nach jedem geprüften Eintrag auf (Spam ist
// da schon aussortiert). Der Versand läuft über Brevo. Solange im
// Netlify-Konto kein BREVO_API_KEY steht, passiert hier nichts.
//
// Umgebungsvariablen in Netlify:
//   BREVO_API_KEY    Schlüssel aus dem Brevo-Konto (nie in den Code)
//   BREVO_ABSENDER   Absenderadresse @schoepferwerke.com, in Brevo angelegt

const POSTFACH = "schoepferwerke@gmail.com";
const SEITE = "https://schoepferwerke.com";
const FUSS =
  "Agnes Aichholzer\nSchöpferwerke\n" + SEITE + "\n\n" +
  "Freiberufliche Tätigkeit gemäß Gesetz Nr. 4 vom 14. Januar 2013 " +
  "(nicht in Kammern organisierte Berufe). Partita IVA: IT03354160214\n" +
  "Datenschutz: " + SEITE + "/datenschutz";

const kurz = (wert, laenge) => String(wert ?? "").trim().slice(0, laenge);

// Der Name kommt von außen und steht in einer Mail von Agnes' Domain.
// Alles, was nach Adresse oder Werbung aussieht, wird deshalb nicht
// übernommen, sonst ließe sich das Formular zum Versenden missbrauchen.
function anrede(name) {
  const vorname = kurz(name, 60).split(/\s+/)[0];
  return /^[\p{L}][\p{L}'’-]{0,29}$/u.test(vorname) ? `Hallo ${vorname},` : "Hallo,";
}

export function nachricht(daten, jetzt = new Date()) {
  if ("Vertrag" in daten) {
    const zeit = jetzt.toLocaleString("de-DE", {
      dateStyle: "long", timeStyle: "short", timeZone: "Europe/Rome",
    });
    return {
      betreff: "Eingangsbestätigung deines Widerrufs",
      text:
        `${anrede(daten.Name)}\n\n` +
        `dein Widerruf ist am ${zeit} Uhr bei mir eingegangen.\n\n` +
        "Inhalt deiner Erklärung:\n" +
        `Name: ${kurz(daten.Name, 200)}\n` +
        `E-Mail: ${kurz(daten.Email, 254)}\n` +
        `Vertrag: ${kurz(daten.Vertrag, 3000)}\n\n` +
        "Bitte bewahre diese E-Mail auf.\n\n" + FUSS,
    };
  }
  if ("Name" in daten) {
    const impulse = daten.Newsletter === "ja"
      ? "Du hast dich auch für die Impulse per E-Mail angemeldet. Abmelden " +
        "kannst du dich jederzeit mit einer kurzen Antwort auf diese E-Mail.\n\n"
      : "";
    return {
      betreff: "Deine Anfrage ist angekommen",
      text:
        `${anrede(daten.Name)}\n\n` +
        "danke für deine Anfrage. Sie ist bei mir angekommen, und ich melde " +
        "mich persönlich bei dir.\n\n" +
        "Deine Anfrage ist unverbindlich und noch keine Buchung. Möchtest du " +
        "etwas ergänzen, antworte einfach auf diese E-Mail.\n\n" +
        impulse + "Herzlich\n" + FUSS,
    };
  }
  return {
    betreff: "Du bist für die Impulse eingetragen",
    text:
      "Hallo,\n\n" +
      "danke für deine Anmeldung. Du bist jetzt für die Impulse der " +
      "Schöpferwerke eingetragen.\n\n" +
      "Abmelden kannst du dich jederzeit mit einer kurzen Antwort auf diese " +
      "E-Mail. Hast du dich nicht selbst angemeldet, antworte bitte ebenfalls " +
      "kurz, dann lösche ich deine Adresse.\n\n" +
      "Herzlich\n" + FUSS,
  };
}

const alsHtml = (text) =>
  '<div style="font:16px/1.6 Helvetica,Arial,sans-serif;color:#2e3231;max-width:560px">' +
  text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/\n/g, "<br>") + "</div>";

export default {
  async formSubmitted(event) {
    const schluessel = process.env.BREVO_API_KEY;
    const absender = process.env.BREVO_ABSENDER;
    if (!schluessel || !absender) {
      console.log("Bestätigung nicht versendet: Brevo ist noch nicht eingerichtet.");
      return;
    }
    const daten = event.data ?? {};
    const an = kurz(daten.Email, 254);
    if (!/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(an)) {
      console.log("Bestätigung nicht versendet: keine gültige Adresse.");
      return;
    }
    const { betreff, text } = nachricht(daten);
    const antwort = await fetch("https://api.brevo.com/v3/smtp/email", {
      method: "POST",
      headers: { "api-key": schluessel, "Content-Type": "application/json" },
      body: JSON.stringify({
        sender: { name: "Agnes Aichholzer", email: absender },
        to: [{ email: an }],
        replyTo: { name: "Agnes Aichholzer", email: POSTFACH },
        subject: betreff,
        textContent: text,
        htmlContent: alsHtml(text),
      }),
    });
    // Keine Namen oder Adressen ins Protokoll, nur den Stand.
    if (!antwort.ok) {
      const grund = await antwort.json().catch(() => ({}));
      throw new Error(`Brevo hat abgelehnt: ${antwort.status} ${grund.code ?? ""}`);
    }
    console.log("Bestätigung versendet.");
  },
};
