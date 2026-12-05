*/ 1. Universal Selector and Fundamentals */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: #f0f7f8;
    color: #243b53;
    line-height: 1.6;
}

/* 2. Header and Navigation - Flexbox */

header {
    background: #12344d;
    color: white;
    padding: 20px 6%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    position: sticky;
    top: 0;
    z-index: 10;
}

header h1 span {
    color: #54d6b0;
}

nav {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
}

nav a {
    color: white;
    text-decoration: none;
    transition: 0.3s;
}

nav a:hover {
    color: #54d6b0;
}

/* 3. Home Section - Flexbox */

.home {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 35px;
    padding: 65px 7%;
    background: linear-gradient(120deg, #dceff2, #e5f6ed);
}

.home-text {
    flex: 1;
}

.home h2 {
    color: #12344d;
    font-size: 38px;
    margin: 12px 0;
}

.home .tag {
    color: #159b83;
    font-weight: bold;
    letter-spacing: 2px;
}

.home img {
    width: 45%;
    height: 280px;
    object-fit: cover;
    border-radius: 15px;
    box-shadow: 0 5px 15px #12344d30;
}

/* 4. Button and Hover Effects */

.button {
    display: inline-block;
    background: #159b83;
    color: white;
    padding: 12px 25px;
    margin-top: 20px;
    text-decoration: none;
    border-radius: 25px;
    transition: 0.3s;
}

.button:hover {
    background: #12344d;
    transform: translateY(-4px);
}

/* 5. Common Section Styling */

section:not(.home):not(.contact):not(.statistics) {
    padding: 50px 7%;
    text-align: center;
}

section h2 {
    color: #12344d;
    font-size: 28px;
    margin-bottom: 15px;
}

.subtitle {
    color: #647b80;
    margin-bottom: 25px;
}

/* 6. Grid - Service, Project, Feature and Team Cards */

.container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
    margin-top: 25px;
}

.card {
    background: white;
    padding: 28px 20px;
    border-radius: 14px;
    border-bottom: 4px solid #42b99b;
    box-shadow: 0 4px 12px #12344d18;
    transition: 0.3s;
    position: relative;
}

.card:hover {
    background: #e4f5ef;
    transform: translateY(-7px);
    box-shadow: 0 8px 18px #12344d30;
}

.card h3 {
    color: #159b83;
    margin: 10px 0;
}

.card p {
    color: #647b80;
}

.symbol {
    font-size: 35px;
}

/* 7. CSS Combinators */

.container > .card {
    text-align: center;
}

.card h3 + p {
    color: #647b80;
}

/* 8. Pseudo Element */

.card::after {
    content: "";
    position: absolute;
    bottom: 0;
    left: 50%;
    width: 0;
    height: 3px;
    background: #54d6b0;
    transition: 0.3s;
}

.card:hover::after {
    width: 100%;
    left: 0;
}

/* 9. Statistics Section */

.statistics {
    display: flex;
    justify-content: space-around;
    align-items: center;
    text-align: center;
    background: #12344d;
    color: white;
    padding: 35px 7%;
}

.statistics h2 {
    color: #54d6b0;
    font-size: 32px;
}

/* 10. Mission Section */

.mission {
    background: #e0f2ed;
}

.mission p {
    max-width: 750px;
    margin: auto;
}

/* 11. Process Section */

.process-card {
    background: #dceff2;
    padding: 25px 15px;
    border-radius: 12px;
    border-left: 4px solid #159b83;
    transition: 0.3s;
}

.process-card:hover {
    background: #c8e9df;
    transform: scale(1.04);
}

.process-card h3 {
    color: #12344d;
    margin-bottom: 10px;
}

/* 12. Technology Section */

.technology-list {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 15px;
}

.technology-list span {
    background: #12344d;
    color: white;
    padding: 12px 22px;
    border-radius: 25px;
    transition: 0.3s;
}

.technology-list span:hover {
    background: #159b83;
    transform: translateY(-4px);
}

/* 13. Testimonial Section */

.testimonial {
    background: #e0f2ed;
}

.review {
    max-width: 600px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 4px 15px #12344d20;
}

.review h3 {
    color: #159b83;
    margin-bottom: 10px;
}

.review strong {
    display: block;
    color: #e6ad36;
    margin-top: 15px;
    letter-spacing: 4px;
}

/* 14. Newsletter Section */

.newsletter {
    background: #dceff2;
}

.newsletter form {
    margin-top: 20px;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}

.newsletter label {
    font-weight: bold;
}

.newsletter input {
    padding: 12px;
    border: 2px solid #159b83;
    border-radius: 8px;
    outline: none;
}

.newsletter input:focus {
    border-color: #12344d;
}

.newsletter button {
    background: #159b83;
    color: white;
    padding: 12px 22px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    transition: 0.3s;
}

.newsletter button:hover {
    background: #12344d;
}

/* 15. Contact Section */

.contact {
    background: linear-gradient(120deg, #12344d, #167b72);
    color: white;
    padding: 50px 7%;
    text-align: center;
}

.contact h2 {
    color: white;
}

/* 16. Footer */

footer {
    background: #0d293a;
    color: white;
    text-align: center;
    padding: 22px;
}

footer small {
    color: #54d6b0;
}

/* 17. Tablet Responsive Design */

@media (max-width: 900px) {

    header {
        justify-content: center;
        gap: 15px;
    }

    nav {
        justify-content: center;
    }

    .home {
        padding: 45px 5%;
    }

    .home h2 {
        font-size: 30px;
    }

    .container {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* 18. Mobile Responsive Design */

@media (max-width: 600px) {

    header {
        flex-direction: column;
        gap: 15px;
    }

    nav {
        justify-content: center;
        gap: 12px;
    }

    .home {
        flex-direction: column;
        text-align: center;
    }

    .home img {
        width: 100%;
        height: 220px;
    }

    .home h2 {
        font-size: 28px;
    }

    .container {
        grid-template-columns: 1fr;
    }

    .statistics {
        flex-direction: column;
        gap: 20px;
    }

    .newsletter form {
        flex-direction: column;
    }

    .newsletter input {
        width: 100%;
    }

    section:not(.home):not(.contact):not(.statistics) {
        padding: 35px 5%;
    }
}

.contact-form {
    background: white;
    padding: 50px 20px;
    text-align: center;
}

.contact-form form {
    max-width: 550px;
    margin: 25px auto;
    padding: 25px;
    background: #f0f8ff;
    border-radius: 12px;
    box-shadow: 0 4px 12px #0002;
    display: flex;
    flex-direction: column;
    gap: 12px;
    text-align: left;
}

.contact-form label {
    font-weight: bold;
    color: #123b5d;
}

.contact-form input,
.contact-form select,
.contact-form textarea {
    width: 100%;
    padding: 12px;
    border: 1px solid #b5cbd8;
    border-radius: 6px;
    font-size: 15px;
}

.contact-form input:focus,
.contact-form select:focus,
.contact-form textarea:focus {
    outline: 2px solid #45c4b0;
}

.contact-form button {
    background: #123b5d;
    color: white;
    padding: 13px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 16px;
}

.contact-form button:hover {
    background: #45c4b0;
    transform: translateY(-2px);
}
