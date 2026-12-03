const { Client } = require('@notionhq/client');

const notion = new Client({ auth: process.env.NOTION_API_KEY });
const DATABASE_ID = process.env.NOTION_DATABASE_ID;

// Browsers may only post from our own sites (bots can still call directly, hence the checks below)
const ALLOWED_ORIGINS = [
    'https://theyolocollective.com',
    'https://www.theyolocollective.com',
    'https://yolobackpackers.com',
    'https://www.yolobackpackers.com'
];
const LOCAL_ORIGIN = /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;

// Notion rejects rich text over 2000 characters
const LIMITS = { name: 100, phone: 30, message: 2000 };

const clean = (v) => (typeof v === 'string' ? v.trim() : '');

module.exports = async (req, res) => {
    const origin = req.headers.origin || '';
    if (ALLOWED_ORIGINS.includes(origin) || LOCAL_ORIGIN.test(origin)) {
        res.setHeader('Access-Control-Allow-Origin', origin);
        res.setHeader('Vary', 'Origin');
    }
    res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') return res.status(200).end();
    if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

    if (!process.env.NOTION_API_KEY || !DATABASE_ID) {
        console.error('Server config missing: NOTION_API_KEY or NOTION_DATABASE_ID');
        return res.status(500).json({ error: 'Server config missing' });
    }

    const body = req.body && typeof req.body === 'object' ? req.body : {};

    // Honeypot: a hidden field real visitors never fill. Pretend success so bots don't adapt.
    if (clean(body.website)) return res.status(200).json({ success: true });

    const name = clean(body.name);
    const phone = clean(body.phone);
    const message = clean(body.message);

    if (!name || !phone || !message) {
        return res.status(400).json({ error: 'Missing required fields' });
    }
    if (name.length > LIMITS.name || phone.length > LIMITS.phone || message.length > LIMITS.message) {
        return res.status(400).json({ error: 'Field too long' });
    }
    if ((phone.match(/\d/g) || []).length < 6) {
        return res.status(400).json({ error: 'Invalid phone number' });
    }

    try {
        await notion.pages.create({
            parent: { database_id: DATABASE_ID },
            properties: {
                Name: {
                    title: [{ text: { content: name } }]
                },
                Phone: {
                    phone_number: phone
                },
                Message: {
                    rich_text: [{ text: { content: message } }]
                },
                Date: {
                    date: { start: new Date().toISOString() }
                }
            }
        });

        return res.status(200).json({ success: true });
    } catch (err) {
        console.error('Notion API error:', err);
        return res.status(500).json({ error: 'Failed to save message' });
    }
};
