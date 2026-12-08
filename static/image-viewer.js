/* Magnifier and viewport-sized image viewer for rendered documentation figures. */
(function () {
    'use strict';

    const container = document.querySelector('.markdown-body');
    if (!container) return;

    const imageSelector = 'img[alt]:not([alt=""]):not(.no-image-viewer)';
    const supportsHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    const lens = document.createElement('div');
    const lightbox = document.createElement('div');
    const panel = document.createElement('div');
    const largeImage = document.createElement('img');
    const hint = document.createElement('div');
    const closeButton = document.createElement('button');
    let lastFocusedElement = null;
    let scale = 1;
    let offsetX = 0;
    let offsetY = 0;
    let dragPointerId = null;
    let dragStartX = 0;
    let dragStartY = 0;
    let dragOriginX = 0;
    let dragOriginY = 0;

    lens.className = 'image-magnifier-lens';
    lens.hidden = true;
    lens.setAttribute('aria-hidden', 'true');

    lightbox.className = 'image-lightbox';
    lightbox.hidden = true;
    lightbox.setAttribute('role', 'dialog');
    lightbox.setAttribute('aria-modal', 'true');
    lightbox.setAttribute('aria-label', 'Large image preview');

    panel.className = 'image-lightbox-panel';
    largeImage.className = 'image-lightbox-image';
    largeImage.alt = '';
    hint.className = 'image-lightbox-hint';
    hint.innerHTML = '<i class="fas fa-mouse" aria-hidden="true"></i> Scroll to zoom &middot; Drag to pan &middot; Double-click to reset';
    closeButton.type = 'button';
    closeButton.className = 'image-lightbox-close';
    closeButton.setAttribute('aria-label', 'Close large image preview');
    closeButton.title = 'Close';
    closeButton.innerHTML = '<i class="fas fa-times" aria-hidden="true"></i>';

    panel.appendChild(largeImage);
    panel.appendChild(hint);
    panel.appendChild(closeButton);
    lightbox.appendChild(panel);
    document.body.appendChild(lens);
    document.body.appendChild(lightbox);

    function hideLens() {
        lens.hidden = true;
    }

    function renderTransform() {
        largeImage.style.transform =
            'translate(' + offsetX + 'px, ' + offsetY + 'px) scale(' + scale + ')';
        largeImage.classList.toggle('is-zoomed', scale > 1);
    }

    function resetTransform() {
        scale = 1;
        offsetX = 0;
        offsetY = 0;
        dragPointerId = null;
        largeImage.classList.remove('is-dragging');
        renderTransform();
    }

    function updateLens(event, image) {
        if (!supportsHover) return;
        const rect = image.getBoundingClientRect();
        const x = (event.clientX - rect.left) / rect.width;
        const y = (event.clientY - rect.top) / rect.height;
        if (x < 0 || x > 1 || y < 0 || y > 1) {
            hideLens();
            return;
        }

        const lensSize = 180;
        const zoom = 2.35;
        const backgroundWidth = rect.width * zoom;
        const backgroundHeight = rect.height * zoom;
        lens.style.left = event.clientX + 'px';
        lens.style.top = event.clientY + 'px';
        lens.style.backgroundImage = 'url(' + JSON.stringify(image.currentSrc || image.src) + ')';
        lens.style.backgroundSize = backgroundWidth + 'px ' + backgroundHeight + 'px';
        lens.style.backgroundPosition =
            (lensSize / 2 - x * backgroundWidth) + 'px ' +
            (lensSize / 2 - y * backgroundHeight) + 'px';
        lens.hidden = false;
    }

    function closeLightbox() {
        if (lightbox.hidden) return;
        hideLens();
        resetTransform();
        lightbox.hidden = true;
        largeImage.removeAttribute('src');
        largeImage.alt = '';
        document.documentElement.classList.remove('image-lightbox-open');
        if (lastFocusedElement) lastFocusedElement.focus();
    }

    function openLightbox(image, trigger) {
        hideLens();
        resetTransform();
        lastFocusedElement = trigger;
        largeImage.src = image.currentSrc || image.src;
        largeImage.alt = image.alt;
        lightbox.hidden = false;
        document.documentElement.classList.add('image-lightbox-open');
        closeButton.focus();
    }

    function initializeImage(image) {
        if (image.dataset.imageViewerReady || image.closest('.image-lightbox')) return;

        let host = image.closest('figure');
        if (!host) {
            host = document.createElement('span');
            host.className = 'image-viewer-host';
            image.parentNode.insertBefore(host, image);
            host.appendChild(image);
        } else {
            host.classList.add('image-viewer-host');
        }

        const openButton = document.createElement('button');
        openButton.type = 'button';
        openButton.className = 'image-viewer-open';
        openButton.setAttribute('aria-label', 'Open large preview of ' + image.alt);
        openButton.title = 'Open large preview';
        openButton.innerHTML = '<i class="fas fa-expand" aria-hidden="true"></i>';
        image.dataset.imageViewerReady = 'true';
        host.appendChild(openButton);

        image.addEventListener('mousemove', event => updateLens(event, image));
        image.addEventListener('mouseleave', hideLens);
        openButton.addEventListener('click', event => {
            event.preventDefault();
            event.stopPropagation();
            openLightbox(image, openButton);
        });
    }

    function initializeImages(root) {
        if (root.matches && root.matches(imageSelector)) initializeImage(root);
        if (root.querySelectorAll) root.querySelectorAll(imageSelector).forEach(initializeImage);
    }

    closeButton.addEventListener('click', closeLightbox);
    largeImage.addEventListener('mousemove', event => updateLens(event, largeImage));
    largeImage.addEventListener('mouseleave', hideLens);
    largeImage.addEventListener('wheel', event => {
        event.preventDefault();
        const previousScale = scale;
        const nextScale = Math.min(8, Math.max(1, previousScale * Math.exp(-event.deltaY * 0.0015)));
        if (nextScale === previousScale) return;

        const rect = panel.getBoundingClientRect();
        const cursorX = event.clientX - (rect.left + rect.width / 2);
        const cursorY = event.clientY - (rect.top + rect.height / 2);
        const imageX = (cursorX - offsetX) / previousScale;
        const imageY = (cursorY - offsetY) / previousScale;
        scale = nextScale;
        offsetX = nextScale === 1 ? 0 : cursorX - imageX * nextScale;
        offsetY = nextScale === 1 ? 0 : cursorY - imageY * nextScale;
        renderTransform();
    }, { passive: false });
    largeImage.addEventListener('dblclick', event => {
        event.preventDefault();
        resetTransform();
    });
    largeImage.addEventListener('pointerdown', event => {
        if (scale <= 1 || event.button !== 0) return;
        dragPointerId = event.pointerId;
        dragStartX = event.clientX;
        dragStartY = event.clientY;
        dragOriginX = offsetX;
        dragOriginY = offsetY;
        largeImage.setPointerCapture(event.pointerId);
        largeImage.classList.add('is-dragging');
        hideLens();
        event.preventDefault();
    });
    largeImage.addEventListener('pointermove', event => {
        if (event.pointerId !== dragPointerId) return;
        offsetX = dragOriginX + event.clientX - dragStartX;
        offsetY = dragOriginY + event.clientY - dragStartY;
        renderTransform();
    });
    function endDrag(event) {
        if (event.pointerId !== dragPointerId) return;
        dragPointerId = null;
        largeImage.classList.remove('is-dragging');
    }
    largeImage.addEventListener('pointerup', endDrag);
    largeImage.addEventListener('pointercancel', endDrag);
    lightbox.addEventListener('click', event => {
        if (event.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape') closeLightbox();
    });
    window.addEventListener('resize', hideLens);

    initializeImages(container);
    new MutationObserver(mutations => {
        mutations.forEach(mutation => mutation.addedNodes.forEach(node => {
            if (node.nodeType === Node.ELEMENT_NODE) initializeImages(node);
        }));
    }).observe(container, { childList: true, subtree: true });
}());
