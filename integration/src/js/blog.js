document.addEventListener('DOMContentLoaded', () => {
    const buttons = document.querySelectorAll('.category-buttons button');
    const select = document.getElementById('categoryDropdown');
    const articles = document.querySelectorAll('.list-container li');
    const emptyMessage = document.getElementById('empty-message');

    function filterArticles(category) {
        let anyVisible = false;

        articles.forEach(article => {
            const articleCategory = article.dataset.category;
            const shouldShow = category === 'all' || articleCategory === category;
            article.style.display = shouldShow ? '' : 'none';
            if (shouldShow) anyVisible = true;
        });

        if (emptyMessage) {
            emptyMessage.style.display = anyVisible ? 'none' : 'block';
        }

        const newUrl = category === 'all'
            ? window.location.pathname
            : `${window.location.pathname}?category=${category}`;
        history.pushState(null, '', newUrl);
    }

    buttons.forEach(button => {
        button.addEventListener('click', () => {
            const selected = button.dataset.category;
            filterArticles(selected);

            buttons.forEach(btn => btn.classList.remove('active'));
            button.classList.add('active');

            if (select) select.value = selected;
        });
    });

    if (select) {
        select.addEventListener('change', () => {
            const selected = select.value;
            filterArticles(selected);

            buttons.forEach(btn => {
                btn.classList.toggle('active', btn.dataset.category === selected);
            });
        });
    }

    const params = new URLSearchParams(window.location.search);
    const currentCategory = params.get('category') || 'all';
    filterArticles(currentCategory);
    buttons.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.category === currentCategory);
    });
    if (select) select.value = currentCategory;
});
