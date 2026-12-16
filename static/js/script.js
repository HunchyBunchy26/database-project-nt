const notifications = document.querySelectorAll('.notification');

notifications.forEach(notification => {
    setTimeout(() => {
        notification.style.opacity = '0';
        notification.style.transform = 'translateY(15px)';

        setTimeout(() => {
            notification.remove();
        }, 300);

    }, 4000);
});