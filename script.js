// ELEMENTIDE ILMUMINE KERIMISEL

const revealElements = document.querySelectorAll(
    ".about-section, .skills-section, .project-row, .projects-ending, .interest-card, .interest-item, .skill-card, .about-card, .contact-card"
);

if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
        (entries, observer) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("revealed");
                    observer.unobserve(entry.target);
                }
            });
        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach((element) => {
        element.classList.add("reveal");
        revealObserver.observe(element);
    });
}
