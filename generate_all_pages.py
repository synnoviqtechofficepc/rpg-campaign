#!/usr/bin/env python3
import os

base_dir = "/home/claude/dnd-campaign-manager"

# Simplified page generation - all pages follow same structure
def create_page(filepath, title, header, subtitle, sections):
    depth = "../" if ("resources/" in filepath or "company/" in filepath) else ""
    
    content_html = ""
    for section in sections:
        content_html += f'''
    <section class="section{' section-dark' if section.get('dark') else ''}">
        <div class="container">
            <h2 class="section-title">{section['title']}</h2>
            {f'<p class="section-subtitle">{section.get("subtitle", "")}</p>' if section.get('subtitle') else ''}
            {section['content']}
        </div>
    </section>'''
    
    full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Campaign Manager</title>
    <link rel="stylesheet" href="{depth}../styles.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="nav-brand"><i class="fas fa-dragon"></i><span>Campaign Manager</span></div>
            <div class="nav-menu">
                <div class="dropdown">
                    <button class="nav-link dropdown-toggle">Home <i class="fas fa-chevron-down"></i></button>
                    <div class="dropdown-menu">
                        <a href="{depth}../index.html" class="dropdown-item">Home Page 1</a>
                        <a href="{depth}../home-2.html" class="dropdown-item">Home Page 2</a>
                    </div>
                </div>
                <a href="{depth}../features.html" class="nav-link">Features</a>
                <a href="{depth}../pricing.html" class="nav-link">Pricing</a>
                <a href="{depth}../integrations.html" class="nav-link">Integrations</a>
                <a href="{depth}../documentation.html" class="nav-link">Documentation</a>
                <a href="{depth}../changelog.html" class="nav-link">Changelog</a>
                <a href="{depth}../status.html" class="nav-link">Status</a>
                <div class="nav-controls">
                    <button id="themeToggle" class="icon-btn"><i class="fas fa-moon"></i></button>
                    <button id="rtlToggle" class="icon-btn"><i class="fas fa-align-right"></i></button>
                    <button id="loginBtn" class="btn-primary">Login</button>
                    <button id="logoutBtn" class="btn-secondary" style="display: none;">Logout</button>
                </div>
            </div>
            <button class="mobile-menu-toggle"><i class="fas fa-bars"></i></button>
        </div>
    </nav>
    <section class="page-header">
        <div class="container"><h1>{header}</h1><p>{subtitle}</p></div>
    </section>
    {content_html}
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-col">
                    <h4>About Campaign Manager</h4>
                    <p>The most comprehensive D&D campaign management tool designed to help Game Masters organize their worlds and run unforgettable sessions.</p>
                    <div class="social-links">
                        <a href="#"><i class="fab fa-facebook"></i></a>
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-discord"></i></a>
                        <a href="#"><i class="fab fa-reddit"></i></a>
                        <a href="#"><i class="fab fa-youtube"></i></a>
                    </div>
                </div>
                <div class="footer-col">
                    <h4>Quick Links</h4>
                    <ul>
                        <li><a href="{depth}../index.html">Home</a></li>
                        <li><a href="{depth}../features.html">Features Overview</a></li>
                        <li><a href="{depth}../pricing.html">Pricing Plans</a></li>
                        <li><a href="{depth}../integrations.html">Integrations & API</a></li>
                        <li><a href="{depth}../documentation.html">Documentation</a></li>
                        <li><a href="{depth}../changelog.html">Changelog & Updates</a></li>
                        <li><a href="{depth}../status.html">System Status</a></li>
                        <li><a href="{depth}../404.html">404 Page</a></li>
                    </ul>
                </div>
                <div class="footer-col">
                    <h4>Resources</h4>
                    <ul>
                        <li><a href="{depth}resources/getting-started.html">Getting Started Guide</a></li>
                        <li><a href="{depth}resources/video-tutorials.html">Video Tutorials</a></li>
                        <li><a href="{depth}resources/campaign-templates.html">Campaign Templates</a></li>
                        <li><a href="{depth}resources/character-templates.html">Character Sheet Templates</a></li>
                        <li><a href="{depth}resources/community-forums.html">Community Forums</a></li>
                        <li><a href="{depth}resources/support-center.html">Support Center</a></li>
                        <li><a href="{depth}resources/api-docs.html">API Documentation</a></li>
                        <li><a href="{depth}resources/developer-resources.html">Developer Resources</a></li>
                    </ul>
                </div>
                <div class="footer-col">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="{depth}company/about.html">About Us</a></li>
                        <li><a href="{depth}company/story.html">Our Story</a></li>
                        <li><a href="{depth}company/team.html">Team</a></li>
                        <li><a href="{depth}company/careers.html">Careers</a></li>
                        <li><a href="{depth}company/press.html">Press Kit</a></li>
                        <li><a href="{depth}company/contact.html">Contact Us</a></li>
                        <li><a href="{depth}company/privacy.html">Privacy Policy</a></li>
                        <li><a href="{depth}company/terms.html">Terms of Service</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2026 Campaign Manager. All rights reserved. Made with <i class="fas fa-heart"></i> for the D&D community.</p>
            </div>
        </div>
    </footer>
    <script src="{depth}../script.js"></script>
</body>
</html>'''
    
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(full_html)
    print(f"Created: {filepath}")

# Define all pages with comprehensive content
pages_to_create = {
    "resources/community-forums.html": ("Community Forums", "Community Forums", "Connect with fellow Game Masters and players", [
        {"title": "Join the Conversation", "content": '''
<div class="grid-3">
    <div class="feature-card">
        <h3><i class="fas fa-comments"></i> General Discussion</h3>
        <p>Share stories, ask questions, and discuss everything tabletop RPG related. Our general discussion forum is the heart of the Campaign Manager community with thousands of active members sharing their experiences, tips, and campaign tales daily.</p>
        <span class="badge" style="background: var(--primary-color); color: white; margin-top: 1rem;">45.2K Posts</span>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-question-circle"></i> Technical Support</h3>
        <p>Get help with platform features, troubleshoot issues, and learn from other users. Our support community includes Campaign Manager staff who regularly answer questions and provide assistance with technical problems or feature usage.</p>
        <span class="badge" style="background: var(--primary-color); color: white; margin-top: 1rem;">12.8K Posts</span>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-lightbulb"></i> Feature Requests</h3>
        <p>Suggest new features, vote on proposed improvements, and see what's coming next. This is where our community helps shape the future of Campaign Manager. Top-voted features are prioritized in our development roadmap.</p>
        <span class="badge" style="background: var(--primary-color); color: white; margin-top: 1rem;">3.1K Posts</span>
    </div>
</div>'''},
        {"title": "Specialized Forums", "dark": True, "content": '''
<div class="grid-2">
    <div class="feature-card">
        <h3>World Building Workshop</h3>
        <p>Discuss world-building techniques, share your creations, get feedback on maps and lore. This creative space is perfect for GMs who love building detailed, immersive settings. Regular challenges and collaborative world-building projects help inspire creativity and provide constructive feedback from experienced world-builders.</p>
    </div>
    <div class="feature-card">
        <h3>Campaign Showcases</h3>
        <p>Share your campaigns with the community and get inspired by others. Post session recaps, campaign summaries, and epic moments. Many GMs find inspiration here for their own games, and you might even recruit players for your next adventure through campaign showcase threads.</p>
    </div>
    <div class="feature-card">
        <h3>Homebrew Content</h3>
        <p>Share custom races, classes, items, and rules. Get playtesting feedback and balance suggestions. The homebrew forum is where creativity flourishes, with thousands of custom creations available for use in your campaigns. Content is rated and reviewed by the community for quality and balance.</p>
    </div>
    <div class="feature-card">
        <h3>Looking for Group</h3>
        <p>Find players for your campaign or join others' games. Post your availability, play style preferences, and what you're looking for in a group. Many successful long-term campaigns have started through connections made in this forum, with groups forming around shared interests and compatible schedules.</p>
    </div>
</div>'''}
    ]),
    
    "resources/support-center.html": ("Support Center", "Support Center", "We're here to help you succeed", [
        {"title": "Get Help Fast", "content": '''
<div class="grid-3">
    <div class="feature-card">
        <h3><i class="fas fa-book"></i> Knowledge Base</h3>
        <p>Search hundreds of articles covering common questions, feature guides, troubleshooting steps, and best practices. Our knowledge base is continuously updated with new content based on user questions and feedback. Most issues can be resolved quickly by searching our comprehensive documentation.</p>
        <a href="../documentation.html" class="btn-outline" style="margin-top: 1rem;">Browse Articles</a>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-envelope"></i> Email Support</h3>
        <p>Send detailed questions to our support team. Free users receive responses within 48 hours, Pro users within 24 hours, and Enterprise users get priority support with same-day responses. Include screenshots and describe your issue clearly for faster resolution.</p>
        <button class="btn-outline" style="margin-top: 1rem;">Contact Support</button>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-comments"></i> Live Chat</h3>
        <p>Get instant help during business hours (9 AM - 6 PM EST, Monday-Friday). Live chat is available for Pro and Enterprise subscribers. Our support specialists can screen-share, provide real-time guidance, and resolve most issues during the chat session.</p>
        <span class="badge" style="background: var(--primary-color); color: white; margin-top: 1rem;">Pro & Enterprise Only</span>
    </div>
</div>'''},
        {"title": "Common Topics", "dark": True, "subtitle": "Quick answers to frequently asked questions", "content": '''
<div class="faq-grid">
    <div class="faq-item">
        <h3>How do I import character data?</h3>
        <p>Campaign Manager supports importing characters from JSON, CSV, and other campaign management tools. Navigate to your campaign's character section, click "Import Character," and select your file. The system will guide you through mapping fields and validating data before finalizing the import.</p>
    </div>
    <div class="faq-item">
        <h3>Can I use Campaign Manager offline?</h3>
        <p>The mobile apps support offline mode for viewing and editing content. Changes sync automatically when you reconnect to the internet. However, real-time collaboration features require an active internet connection. We recommend downloading campaign data before sessions in areas with poor connectivity.</p>
    </div>
    <div class="faq-item">
        <h3>How do I backup my campaign?</h3>
        <p>All campaigns are automatically backed up daily. You can also manually export campaigns anytime from the campaign settings. Exports include all campaign data in multiple formats (JSON, PDF, Markdown). Enterprise users get extended backup retention and can restore from any point in the last 90 days.</p>
    </div>
    <div class="faq-item">
        <h3>What if I need to cancel my subscription?</h3>
        <p>You can cancel anytime from your account settings. Your subscription remains active until the end of your billing period, and you keep access to all paid features until then. After cancellation, your campaigns remain accessible but some features become limited to free tier capabilities.</p>
    </div>
</div>'''}
    ]),
}

# Generate all pages
for filepath, (title, header, subtitle, sections) in pages_to_create.items():
    create_page(filepath, title, header, subtitle, sections)

print("\nAll resource pages created successfully!")
