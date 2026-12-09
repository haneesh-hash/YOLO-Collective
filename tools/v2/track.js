/* GA4 conversion tracking for the new design. Same event names and parameters as the old script.js:
   booking_click, whatsapp_click, phone_click, social_click, plus form events through window.yoloTrack.
   Booking and WhatsApp clicks from a date bar also carry stay, checkin, checkout, nights and lead_days.
   Engagement events: menu_open, stay_picker_open, filter_use, faq_open, map_click (Google Maps / reviews links), reels_view (Instagram rail scrolled into view) (blog_story_open and dates_unavailable come from v2.js). */
(function () {
    const PAGE_PROPERTY = {
        'outdoors': 'Outdoors Jispa', 'jispamenu': 'Outdoors Jispa', 'social': 'Social Manali', 'homes': 'Homes Kasol',
        'homes-manali': 'Homes Manali', 'homes-hub': 'Homes', 'jispa': 'Jispa', 'kasol': 'Kasol', 'manali': 'Manali'
    };
    const STAY_NAME = { '28012': 'Outdoors Jispa', '28180': 'Social Manali', 'homes': 'Homes' };
    function pageProperty() {
        const slug = window.location.pathname.split('/').pop().replace('.html', '') || 'index';
        if (PAGE_PROPERTY[slug]) return PAGE_PROPERTY[slug];
        if (slug.startsWith('experience-')) return 'Experience: ' + slug.slice(11);
        return 'General';
    }
    function ctaLocation(el) {
        if (el.closest('.mbar,.tabbar')) return 'mobile_bottom_nav';
        if (el.closest('.ssheet')) return 'stay_picker';
        if (el.closest('.sheet')) return 'mobile_menu';
        if (el.closest('.top')) return 'header';
        if (el.closest('footer')) return 'footer';
        if (el.closest('.bk')) return 'booking_bar';
        if (el.closest('.ph,.hero')) return 'hero';
        return 'page';
    }
    function track(eventName, params) {
        if (typeof window.gtag !== 'function') return;
        window.gtag('event', eventName, Object.assign({ property: pageProperty(), page_path: window.location.pathname, transport_type: 'beacon' }, params));
    }
    window.yoloTrack = track;

    // Dates chosen in a booking bar: from the Stayflexi link itself, or from the form around the button
    const day = (s) => new Date(s + 'T00:00:00');
    function stayParams(el, href) {
        let stay = '', ci = '', co = '';
        if (href.includes('stayflexi.com')) {
            const q = new URL(href, location.href).searchParams;
            stay = q.get('hotel_id') || ''; ci = q.get('checkin') || ''; co = q.get('checkout') || '';
        }
        const form = el.closest('form');
        if (form) {
            const w = form.querySelector('select'), fi = form.querySelector('[name=ci],#ci'), fo = form.querySelector('[name=co],#co');
            stay = stay || (w ? w.value : form.dataset.hotel || '');
            ci = ci || (fi ? fi.value : ''); co = co || (fo ? fo.value : '');
        }
        if (!stay && !ci) return {};
        const p = { stay: STAY_NAME[stay] || stay };
        if (/^\d{4}-\d\d-\d\d$/.test(ci) && /^\d{4}-\d\d-\d\d$/.test(co)) {
            const today = new Date(); today.setHours(0, 0, 0, 0);
            Object.assign(p, { checkin: ci, checkout: co, nights: Math.round((day(co) - day(ci)) / 864e5), lead_days: Math.round((day(ci) - today) / 864e5) });
        }
        return p;
    }

    document.addEventListener('click', function (e) {
        if (!e.target.closest) return;

        // Engagement: menus, stay picker, list filters
        const ctl = e.target.closest('#menuBtn, #staysBtn, [data-filter] button');
        if (ctl) {
            if (ctl.id === 'menuBtn') track('menu_open', {});
            else if (ctl.id === 'staysBtn') track('stay_picker_open', {});
            else track('filter_use', { filter_type: 'category', filter_value: ctl.dataset.c || '', list: ctl.closest('[data-filter]').dataset.filter });
            return;
        }

        const el = e.target.closest('a[href]');
        if (!el) return;
        // A disabled booking button (closed or invalid dates) is not a booking intent
        if (el.getAttribute('aria-disabled') === 'true') return;
        // The share-to-a-friend link is not a lead: leave it out of whatsapp_click
        if (el.hasAttribute('data-notrack')) return;
        const href = el.getAttribute('href') || '';
        let eventName = null; let extra = {};
        if (href.includes('stayflexi.com')) eventName = 'booking_click';
        else if (href.includes('wa.me') || href.includes('api.whatsapp.com')) eventName = 'whatsapp_click';
        else if (href.startsWith('tel:')) eventName = 'phone_click';
        else if (/maps\.google\.|google\.[a-z.]+\/maps/.test(href)) eventName = 'map_click';
        else { const s = href.match(/(instagram|youtube|facebook)\.com/); if (s) { eventName = 'social_click'; extra.network = s[1]; } }
        if (!eventName) return;
        if (eventName === 'booking_click' || (eventName === 'whatsapp_click' && el.closest('form'))) extra = stayParams(el, href);
        const text = (el.textContent || '').trim().replace(/\s+/g, ' ') || el.getAttribute('aria-label') || '';
        track(eventName, Object.assign({ link_url: eventName === 'map_click' ? href : href.split('?')[0], link_text: text.slice(0, 60), cta_location: ctaLocation(el) }, extra));
    }, true);

    // FAQ answers opened: shows whether the questions written for search actually get read (link_text = the question)
    // (a click on a closed <summary>, not the toggle event, which also fires for items that start open)
    document.addEventListener('click', function (e) {
        const q = e.target.closest && e.target.closest('.faq summary');
        if (!q || !q.parentElement || q.parentElement.open) return;
        track('faq_open', { link_text: Array.from(q.childNodes, (n) => n.textContent).join(' ').trim().replace(/\s+/g, ' ').slice(0, 100) });
    }, true);

    document.addEventListener('change', function (e) {
        const sel = e.target.closest && e.target.closest('[data-filter] select');
        if (sel) track('filter_use', { filter_type: 'month', filter_value: sel.options[sel.selectedIndex].text, list: sel.closest('[data-filter]').dataset.filter });
    }, true);
})();
