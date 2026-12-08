import { Link } from "react-router-dom";
import Seo from "../shared/Seo";

export default function Home() {
  return (
    <section>
      <Seo
        title="Whisper Mood — дневник настроения и поддержка"
        description="Whisper Mood — веб-приложение для ведения дневника настроения, хранения личных записей, участия в комнатах поддержки и планирования встреч."
        canonical="/"
        ogTitle="Whisper Mood — дневник настроения"
        ogDescription="Личный дневник настроения, записи, поддержка и встречи в одном приложении."
      />

      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify({
            "@context": "https://schema.org",
            "@type": "WebApplication",
            name: "Whisper Mood",
            applicationCategory: "HealthApplication",
            operatingSystem: "Web",
            description:
              "Whisper Mood — приложение для личных записей, тегирования, комнат поддержки и встреч.",
            url: "http://localhost:5173/",
          }),
        }}
      />

      <header>
        <h1>Дневник настроения 🕊</h1>
        <p>
          Whisper Mood — приложение для личных записей, тегирования,
          комнат поддержки и встреч.
        </p>
      </header>



      <section>
        <h2>Основные возможности</h2>
        <ul className="cards">
          <li>
            <Link to="/entries/new">Создать запись</Link>
          </li>
          <li>
            <Link to="/entries">Мои записи</Link>
          </li>
          <li>
            <Link to="/rooms">Комнаты поддержки</Link>
          </li>
          <li>
            <Link to="/meetings">Встречи</Link>
          </li>
        </ul>
      </section>

      <section>
        <h2>Для чего подходит приложение</h2>
        <p>
          Сервис помогает фиксировать эмоции, сохранять личные заметки,
          структурировать мысли по тегам и использовать дополнительные
          инструменты поддержки.
        </p>
      </section>
    </section>
  );
}