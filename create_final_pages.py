#!/usr/bin/env python3
import os

base_dir = "/home/claude/dnd-campaign-manager"

def create_page(filepath, title, header, subtitle, content):
    depth = "../" 
    
    html = f'''<!DOCTYPE html>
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
    <section class="section">
        <div class="container">{content}</div>
    </section>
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
                        <li><a href="about.html">About Us</a></li>
                        <li><a href="story.html">Our Story</a></li>
                        <li><a href="team.html">Team</a></li>
                        <li><a href="careers.html">Careers</a></li>
                        <li><a href="press.html">Press Kit</a></li>
                        <li><a href="contact.html">Contact Us</a></li>
                        <li><a href="privacy.html">Privacy Policy</a></li>
                        <li><a href="terms.html">Terms of Service</a></li>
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
        f.write(html)
    print(f"Created: {filepath}")

# All final company pages
pages = {
    "company/team.html": ("Our Team", "Meet Our Team", "The people behind Campaign Manager", '''
<p style="font-size: 1.125rem; text-align: center; max-width: 700px; margin: 0 auto 3rem; color: var(--text-secondary);">We're a diverse team of game enthusiasts, developers, designers, and support specialists united by our love of tabletop RPGs and commitment to building the best campaign management platform possible.</p>

<h2>Leadership</h2>
<div class="grid-3" style="margin-top: 2rem;">
    <div class="feature-card" style="text-align: center;">
        <div style="width: 120px; height: 120px; background: var(--primary-color); border-radius: 50%; margin: 0 auto 1rem; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: white;">JC</div>
        <h3>James Chen</h3>
        <p style="color: var(--primary-color); margin-bottom: 1rem;">Co-Founder & CEO</p>
        <p>Game Master for 15 years, software engineer, and tabletop enthusiast. James founded Campaign Manager to solve his own campaign organization challenges and loves seeing how the community uses the platform.</p>
    </div>
    <div class="feature-card" style="text-align: center;">
        <div style="width: 120px; height: 120px; background: var(--primary-color); border-radius: 50%; margin: 0 auto 1rem; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: white;">SM</div>
        <h3>Sarah Martinez</h3>
        <p style="color: var(--primary-color); margin-bottom: 1rem;">Co-Founder & CTO</p>
        <p>Former game designer and full-stack engineer. Sarah brings expertise in both game design and technical architecture, ensuring Campaign Manager works beautifully for real gaming sessions.</p>
    </div>
    <div class="feature-card" style="text-align: center;">
        <div style="width: 120px; height: 120px; background: var(--primary-color); border-radius: 50%; margin: 0 auto 1rem; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: white;">DK</div>
        <h3>David Kim</h3>
        <p style="color: var(--primary-color); margin-bottom: 1rem;">Head of Product</p>
        <p>Veteran Game Master who has run campaigns for over 20 years. David leads product strategy and ensures every feature solves real problems for GMs and players.</p>
    </div>
</div>

<h2 style="margin-top: 3rem;">Engineering Team</h2>
<div class="grid-2" style="margin-top: 2rem;">
    <div class="feature-card">
        <h3><i class="fas fa-code"></i> Development</h3>
        <p>Our engineering team includes specialists in frontend development, backend architecture, database optimization, mobile development, and DevOps. Many are active tabletop gamers who bring firsthand experience to technical decisions.</p>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-paint-brush"></i> Design</h3>
        <p>Our design team focuses on creating intuitive, beautiful interfaces that work seamlessly across devices. They conduct regular user testing sessions to ensure Campaign Manager remains accessible to both new and experienced users.</p>
    </div>
</div>

<h2 style="margin-top: 3rem;">Support & Community</h2>
<div class="grid-2" style="margin-top: 2rem;">
    <div class="feature-card">
        <h3><i class="fas fa-headset"></i> Customer Success</h3>
        <p>Our support team consists of experienced Game Masters who understand your challenges firsthand. They don't just solve technical issues – they help you get the most out of Campaign Manager for your specific campaign style.</p>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-users"></i> Community Team</h3>
        <p>Our community managers foster connections between GMs, moderate forums, organize online events, and ensure everyone feels welcome. They're the bridge between our users and development team.</p>
    </div>
</div>

<div class="feature-card" style="margin-top: 3rem; padding: 2rem; text-align: center;">
    <h2>Join Our Team</h2>
    <p style="max-width: 600px; margin: 0 auto 1.5rem;">We're always looking for talented people who share our passion for tabletop gaming and building great products. Check out our open positions and become part of the Campaign Manager family.</p>
    <a href="careers.html" class="btn-large btn-primary">View Open Positions</a>
</div>
'''),

    "company/careers.html": ("Careers", "Join Our Team", "Help us build the future of tabletop gaming", '''
<p style="font-size: 1.125rem; text-align: center; max-width: 700px; margin: 0 auto 3rem; color: var(--text-secondary);">Campaign Manager is growing, and we're looking for talented, passionate people to join our mission of empowering Game Masters and players worldwide.</p>

<h2>Why Work at Campaign Manager?</h2>
<div class="grid-3" style="margin-top: 2rem;">
    <div class="feature-card">
        <h3><i class="fas fa-heart"></i> Passion-Driven</h3>
        <p>We're building something we personally use and love. Most team members run or play in tabletop campaigns, giving us unique insight into what makes a great tool for Game Masters.</p>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-home"></i> Remote-First</h3>
        <p>Work from anywhere with flexible hours. We have team members across multiple time zones and countries, united by shared goals and great communication practices.</p>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-chart-line"></i> Growth & Learning</h3>
        <p>Continuous professional development with conference budgets, learning stipends, and mentorship opportunities. We invest in our team's growth.</p>
    </div>
</div>

<h2 style="margin-top: 3rem;">Open Positions</h2>
<div class="grid-2" style="margin-top: 2rem;">
    <div class="feature-card">
        <h3>Senior Full-Stack Engineer</h3>
        <p><strong>Location:</strong> Remote | <strong>Type:</strong> Full-time</p>
        <p style="margin-top: 1rem;">Build new features and improve existing functionality across our web and mobile platforms. Work with React, Node.js, PostgreSQL, and AWS. 5+ years experience required.</p>
        <button class="btn-primary" style="margin-top: 1rem;">Apply Now</button>
    </div>
    <div class="feature-card">
        <h3>Product Designer</h3>
        <p><strong>Location:</strong> Remote | <strong>Type:</strong> Full-time</p>
        <p style="margin-top: 1rem;">Design beautiful, intuitive interfaces for new features. Conduct user research, create prototypes, and work closely with engineering to bring designs to life. 3+ years experience in product design.</p>
        <button class="btn-primary" style="margin-top: 1rem;">Apply Now</button>
    </div>
    <div class="feature-card">
        <h3>Customer Success Manager</h3>
        <p><strong>Location:</strong> Remote | <strong>Type:</strong> Full-time</p>
        <p style="margin-top: 1rem;">Help users get the most out of Campaign Manager. Provide technical support, create educational content, and gather product feedback. Tabletop RPG experience strongly preferred.</p>
        <button class="btn-primary" style="margin-top: 1rem;">Apply Now</button>
    </div>
    <div class="feature-card">
        <h3>DevOps Engineer</h3>
        <p><strong>Location:</strong> Remote | <strong>Type:</strong> Full-time</p>
        <p style="margin-top: 1rem;">Maintain and improve our infrastructure, deployment pipelines, and monitoring systems. Experience with AWS, Docker, Kubernetes, and CI/CD required.</p>
        <button class="btn-primary" style="margin-top: 1rem;">Apply Now</button>
    </div>
</div>

<h2 style="margin-top: 3rem;">Benefits & Perks</h2>
<div class="grid-2" style="margin-top: 2rem;">
    <div class="feature-card">
        <ul style="margin-left: 1.5rem; color: var(--text-secondary);">
            <li>Competitive salary with equity options</li>
            <li>Comprehensive health, dental, and vision insurance</li>
            <li>Unlimited PTO policy</li>
            <li>Home office stipend</li>
            <li>Annual conference and learning budget</li>
        </ul>
    </div>
    <div class="feature-card">
        <ul style="margin-left: 1.5rem; color: var(--text-secondary);">
            <li>Company-sponsored gaming sessions</li>
            <li>Free Campaign Manager Pro subscription</li>
            <li>Quarterly team retreats</li>
            <li>Parental leave</li>
            <li>401(k) matching</li>
        </ul>
    </div>
</div>

<div class="feature-card" style="margin-top: 3rem; padding: 2rem; text-align: center;">
    <h2>Don't See the Right Role?</h2>
    <p style="max-width: 600px; margin: 0 auto 1.5rem;">We're always interested in hearing from talented people. Send us your resume and a note about what you'd bring to Campaign Manager.</p>
    <button class="btn-large btn-primary">Send General Application</button>
</div>
'''),

    "company/press.html": ("Press Kit", "Press Kit", "Resources for media and journalists", '''
<p style="font-size: 1.125rem; text-align: center; max-width: 700px; margin: 0 auto 3rem; color: var(--text-secondary);">Need information about Campaign Manager for your story, article, or publication? Find everything you need here.</p>

<h2>Company Overview</h2>
<div class="feature-card" style="padding: 2rem;">
    <p style="font-size: 1.125rem; line-height: 1.8;"><strong>Campaign Manager</strong> is the leading campaign management platform for tabletop RPG Game Masters, serving over 50,000 active users running more than 200,000 campaigns worldwide. Founded in 2019 by Game Masters who wanted better organizational tools, Campaign Manager has grown into a comprehensive platform featuring real-time collaboration, character management, world-building tools, and integrations with popular gaming platforms.</p>
    
    <p style="font-size: 1.125rem; line-height: 1.8; margin-top: 1.5rem;">The platform is designed to reduce administrative overhead for Game Masters, allowing them to focus on storytelling and player engagement rather than juggling notebooks, spreadsheets, and scattered documents.</p>
</div>

<h2 style="margin-top: 3rem;">Quick Facts</h2>
<div class="grid-2" style="margin-top: 2rem;">
    <div class="feature-card">
        <ul style="margin-left: 1.5rem; color: var(--text-secondary);">
            <li><strong>Founded:</strong> 2019</li>
            <li><strong>Founders:</strong> James Chen, Sarah Martinez</li>
            <li><strong>Headquarters:</strong> San Francisco, CA</li>
            <li><strong>Team Size:</strong> 45 employees</li>
        </ul>
    </div>
    <div class="feature-card">
        <ul style="margin-left: 1.5rem; color: var(--text-secondary);">
            <li><strong>Users:</strong> 50,000+ active GMs</li>
            <li><strong>Campaigns:</strong> 200,000+</li>
            <li><strong>Platforms:</strong> Web, iOS, Android</li>
            <li><strong>Funding:</strong> Bootstrapped</li>
        </ul>
    </div>
</div>

<h2 style="margin-top: 3rem;">Brand Assets</h2>
<div class="grid-3" style="margin-top: 2rem;">
    <div class="feature-card">
        <h3><i class="fas fa-image"></i> Logos</h3>
        <p>High-resolution logos in various formats including PNG, SVG, and EPS. Available in color, black, and white versions for different background uses.</p>
        <button class="btn-outline" style="margin-top: 1rem;">Download Logos</button>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-palette"></i> Brand Guidelines</h3>
        <p>Complete brand guidelines including color codes, typography specifications, logo usage rules, and visual identity standards.</p>
        <button class="btn-outline" style="margin-top: 1rem;">Download Guidelines</button>
    </div>
    <div class="feature-card">
        <h3><i class="fas fa-images"></i> Screenshots</h3>
        <p>High-quality screenshots showcasing key features, interface elements, and user workflows. Updated regularly with new releases.</p>
        <button class="btn-outline" style="margin-top: 1rem;">Download Screenshots</button>
    </div>
</div>

<h2 style="margin-top: 3rem;">Executive Bios</h2>
<div class="feature-card" style="padding: 2rem;">
    <h3>James Chen - Co-Founder & CEO</h3>
    <p>James Chen is a lifelong Game Master and software engineer who founded Campaign Manager to solve his own campaign organization challenges. With 15 years of experience running tabletop campaigns and a background in building consumer software products, James leads Campaign Manager's vision of empowering GMs with better tools. He regularly speaks at gaming conventions about the intersection of technology and tabletop gaming.</p>
    
    <h3 style="margin-top: 2rem;">Sarah Martinez - Co-Founder & CTO</h3>
    <p>Sarah Martinez brings expertise in both game design and software architecture to Campaign Manager. Before co-founding the company, she worked as a game designer at a major RPG publisher and led engineering teams at technology startups. Sarah oversees Campaign Manager's technical infrastructure and product development, ensuring the platform scales reliably while maintaining an excellent user experience.</p>
</div>

<h2 style="margin-top: 3rem;">Media Contact</h2>
<div class="feature-card" style="padding: 2rem; text-align: center;">
    <h3>For Press Inquiries:</h3>
    <p style="margin-top: 1rem;"><strong>Email:</strong> press@campaignmanager.com</p>
    <p><strong>Phone:</strong> +1 (555) 123-4567</p>
    <p style="margin-top: 1.5rem; color: var(--text-secondary);">We typically respond to media inquiries within 24 hours. For urgent requests, please indicate this in your email subject line.</p>
</div>
'''),

    "company/contact.html": ("Contact Us", "Get in Touch", "We'd love to hear from you", '''
<p style="font-size: 1.125rem; text-align: center; max-width: 700px; margin: 0 auto 3rem; color: var(--text-secondary);">Have questions, feedback, or just want to say hello? Reach out through any of the channels below.</p>

<div class="grid-3" style="margin-top: 2rem;">
    <div class="feature-card" style="text-align: center;">
        <div style="font-size: 3rem; color: var(--primary-color); margin-bottom: 1rem;"><i class="fas fa-envelope"></i></div>
        <h3>Email Support</h3>
        <p>General inquiries and support</p>
        <p style="margin-top: 1rem;"><strong>support@campaignmanager.com</strong></p>
        <p style="color: var(--text-secondary); font-size: 0.875rem; margin-top: 0.5rem;">Response time: 24-48 hours</p>
    </div>
    <div class="feature-card" style="text-align: center;">
        <div style="font-size: 3rem; color: var(--primary-color); margin-bottom: 1rem;"><i class="fab fa-discord"></i></div>
        <h3>Discord Community</h3>
        <p>Chat with team and community</p>
        <button class="btn-primary" style="margin-top: 1rem;">Join Discord</button>
    </div>
    <div class="feature-card" style="text-align: center;">
        <div style="font-size: 3rem; color: var(--primary-color); margin-bottom: 1rem;"><i class="fab fa-twitter"></i></div>
        <h3>Social Media</h3>
        <p>Follow us for updates</p>
        <div style="margin-top: 1rem;">
            <a href="#" style="margin: 0 0.5rem;"><i class="fab fa-twitter fa-lg"></i></a>
            <a href="#" style="margin: 0 0.5rem;"><i class="fab fa-facebook fa-lg"></i></a>
            <a href="#" style="margin: 0 0.5rem;"><i class="fab fa-reddit fa-lg"></i></a>
        </div>
    </div>
</div>

<h2 style="margin-top: 3rem;">Send Us a Message</h2>
<div class="feature-card" style="padding: 2rem; max-width: 600px; margin: 2rem auto 0;">
    <form>
        <div style="margin-bottom: 1.5rem;">
            <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Name</label>
            <input type="text" class="form-input" style="width: 100%; padding: 0.75rem; border: 1px solid var(--border-color); border-radius: 0.25rem; background: var(--bg-primary); color: var(--text-primary);">
        </div>
        <div style="margin-bottom: 1.5rem;">
            <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Email</label>
            <input type="email" class="form-input" style="width: 100%; padding: 0.75rem; border: 1px solid var(--border-color); border-radius: 0.25rem; background: var(--bg-primary); color: var(--text-primary);">
        </div>
        <div style="margin-bottom: 1.5rem;">
            <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Subject</label>
            <input type="text" class="form-input" style="width: 100%; padding: 0.75rem; border: 1px solid var(--border-color); border-radius: 0.25rem; background: var(--bg-primary); color: var(--text-primary);">
        </div>
        <div style="margin-bottom: 1.5rem;">
            <label style="display: block; margin-bottom: 0.5rem; font-weight: 600;">Message</label>
            <textarea class="form-input" rows="6" style="width: 100%; padding: 0.75rem; border: 1px solid var(--border-color); border-radius: 0.25rem; background: var(--bg-primary); color: var(--text-primary);"></textarea>
        </div>
        <button type="submit" class="btn-primary btn-block">Send Message</button>
    </form>
</div>

<h2 style="margin-top: 3rem;">Office Location</h2>
<div class="feature-card" style="padding: 2rem; text-align: center;">
    <p><strong>Campaign Manager HQ</strong></p>
    <p style="margin-top: 0.5rem;">123 RPG Street, Suite 456<br>San Francisco, CA 94102<br>United States</p>
    <p style="margin-top: 1rem; color: var(--text-secondary); font-size: 0.875rem;">Note: We're a remote-first company. This address is for mail correspondence. Please email for in-person meetings.</p>
</div>
'''),

    "company/privacy.html": ("Privacy Policy", "Privacy Policy", "How we protect and use your data", '''
<p style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 2rem;"><strong>Last Updated:</strong> February 15, 2026</p>

<div style="max-width: 800px; margin: 0 auto;">
    <h2>Introduction</h2>
    <p>Campaign Manager ("we," "our," or "us") is committed to protecting your privacy. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you use our campaign management platform and services.</p>

    <h2 style="margin-top: 2rem;">Information We Collect</h2>
    <h3>Account Information</h3>
    <p>When you create an account, we collect your email address, password (encrypted), display name, and optional profile information such as avatar images and biographical details.</p>

    <h3>Campaign Data</h3>
    <p>We store all campaign-related content you create including campaign descriptions, character sheets, NPC data, locations, session notes, and any files you upload such as maps and images. This data is necessary to provide our core services.</p>

    <h3>Usage Information</h3>
    <p>We automatically collect information about how you interact with our platform including pages visited, features used, session duration, device information, IP address, and browser type. This helps us improve our services and troubleshoot technical issues.</p>

    <h3>Payment Information</h3>
    <p>Payment processing is handled by Stripe. We do not store complete credit card numbers on our servers. We receive only transaction records and billing addresses from our payment processor.</p>

    <h2 style="margin-top: 2rem;">How We Use Your Information</h2>
    <p>We use collected information to:</p>
    <ul style="margin-left: 1.5rem; color: var(--text-secondary); margin-top: 1rem;">
        <li>Provide, maintain, and improve our services</li>
        <li>Process transactions and send related information</li>
        <li>Send technical notices, updates, security alerts, and support messages</li>
        <li>Respond to your comments, questions, and provide customer service</li>
        <li>Monitor and analyze trends, usage, and activities</li>
        <li>Detect, prevent, and address technical issues and security concerns</li>
        <li>Personalize and improve your experience</li>
    </ul>

    <h2 style="margin-top: 2rem;">Data Sharing and Disclosure</h2>
    <p><strong>We do not sell your personal information or campaign data to third parties.</strong> We may share information in the following circumstances:</p>
    <ul style="margin-left: 1.5rem; color: var(--text-secondary); margin-top: 1rem;">
        <li><strong>With Other Users:</strong> Campaign data you explicitly share with players or co-GMs</li>
        <li><strong>Service Providers:</strong> Trusted third parties who assist in operating our platform (hosting, analytics, payment processing) under strict confidentiality agreements</li>
        <li><strong>Legal Requirements:</strong> When required by law or to protect rights, property, or safety</li>
        <li><strong>Business Transfers:</strong> In connection with a merger, acquisition, or asset sale</li>
    </ul>

    <h2 style="margin-top: 2rem;">Data Security</h2>
    <p>We implement industry-standard security measures including encryption in transit and at rest, regular security audits, access controls, and monitoring. However, no method of transmission over the internet is 100% secure, and we cannot guarantee absolute security.</p>

    <h2 style="margin-top: 2rem;">Your Rights and Choices</h2>
    <h3>Access and Control</h3>
    <p>You can access, update, or delete your account information through your account settings. You can export your campaign data at any time in multiple formats.</p>

    <h3>Data Deletion</h3>
    <p>You may delete your account at any time. Upon deletion, your account data will be permanently removed within 30 days, except where we're required to retain it for legal purposes.</p>

    <h3>Marketing Communications</h3>
    <p>You can opt out of marketing emails by clicking the unsubscribe link in any marketing email or adjusting your notification preferences in account settings.</p>

    <h2 style="margin-top: 2rem;">Cookies and Tracking</h2>
    <p>We use cookies and similar technologies to provide functionality, analyze usage, and personalize content. You can control cookie preferences through your browser settings, though some features may not function properly if cookies are disabled.</p>

    <h2 style="margin-top: 2rem;">Children's Privacy</h2>
    <p>Campaign Manager is not intended for users under 13 years of age. We do not knowingly collect personal information from children under 13. If we become aware that we have collected such information, we will take steps to delete it.</p>

    <h2 style="margin-top: 2rem;">International Data Transfers</h2>
    <p>Campaign Manager is based in the United States. If you access our services from outside the United States, your information will be transferred to, stored in, and processed in the United States.</p>

    <h2 style="margin-top: 2rem;">Changes to This Policy</h2>
    <p>We may update this Privacy Policy periodically. We will notify you of significant changes by email or through a prominent notice on our platform. Your continued use of Campaign Manager after changes constitutes acceptance of the updated policy.</p>

    <h2 style="margin-top: 2rem;">Contact Us</h2>
    <p>If you have questions about this Privacy Policy or our data practices, please contact us at:</p>
    <p style="margin-top: 1rem;"><strong>Email:</strong> privacy@campaignmanager.com<br>
    <strong>Mail:</strong> Campaign Manager, Attn: Privacy Officer, 123 RPG Street, Suite 456, San Francisco, CA 94102</p>
</div>
'''),

    "company/terms.html": ("Terms of Service", "Terms of Service", "Legal terms and conditions of use", '''
<p style="font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 2rem;"><strong>Last Updated:</strong> February 15, 2026</p>

<div style="max-width: 800px; margin: 0 auto;">
    <h2>Agreement to Terms</h2>
    <p>By accessing or using Campaign Manager, you agree to be bound by these Terms of Service and all applicable laws and regulations. If you do not agree with any of these terms, you are prohibited from using or accessing our services.</p>

    <h2 style="margin-top: 2rem;">User Accounts</h2>
    <h3>Account Creation</h3>
    <p>To use certain features of Campaign Manager, you must create an account. You agree to provide accurate, current, and complete information during registration and to update such information to keep it accurate, current, and complete.</p>

    <h3>Account Security</h3>
    <p>You are responsible for maintaining the confidentiality of your account credentials and for all activities that occur under your account. You agree to immediately notify us of any unauthorized use of your account or any other breach of security.</p>

    <h3>Account Termination</h3>
    <p>We reserve the right to suspend or terminate your account if you violate these Terms of Service or engage in conduct that we deem harmful to other users, us, or third parties.</p>

    <h2 style="margin-top: 2rem;">Acceptable Use</h2>
    <p>You agree not to:</p>
    <ul style="margin-left: 1.5rem; color: var(--text-secondary); margin-top: 1rem;">
        <li>Violate any applicable laws or regulations</li>
        <li>Infringe on intellectual property rights of others</li>
        <li>Upload or transmit viruses, malware, or other malicious code</li>
        <li>Attempt to gain unauthorized access to our systems or other users' accounts</li>
        <li>Use automated systems to access the service in ways that send more requests than a human could reasonably make</li>
        <li>Harass, abuse, or harm other users</li>
        <li>Use the service for any illegal or unauthorized purpose</li>
        <li>Share or distribute copyrighted content without proper authorization</li>
    </ul>

    <h2 style="margin-top: 2rem;">User Content</h2>
    <h3>Ownership</h3>
    <p>You retain all rights to the campaign content, character sheets, and other materials you create using Campaign Manager. We do not claim ownership of your creative work.</p>

    <h3>License to Us</h3>
    <p>By submitting content to Campaign Manager, you grant us a worldwide, non-exclusive, royalty-free license to use, reproduce, modify, and display your content solely for the purpose of providing and improving our services. This license terminates when you delete your content or account.</p>

    <h3>Content Standards</h3>
    <p>You are solely responsible for content you create or share. Content must not violate any laws, infringe on third-party rights, or contain malicious code. We reserve the right to remove content that violates these standards.</p>

    <h2 style="margin-top: 2rem;">Subscription and Payment</h2>
    <h3>Billing</h3>
    <p>Paid subscriptions are billed in advance on a monthly or annual basis. You authorize us to charge your payment method for all fees owed. Failure to pay may result in termination of your subscription.</p>

    <h3>Refunds</h3>
    <p>We offer a 30-day money-back guarantee for first-time subscribers. After 30 days, subscriptions are non-refundable except as required by law or at our discretion.</p>

    <h3>Changes to Pricing</h3>
    <p>We reserve the right to change subscription prices with 30 days' notice. Price changes will not affect your current billing cycle but will apply to subsequent renewals unless you cancel.</p>

    <h2 style="margin-top: 2rem;">Intellectual Property</h2>
    <p>Campaign Manager, including all software, features, content, and trademarks, is owned by us and protected by copyright, trademark, and other intellectual property laws. You may not copy, modify, distribute, or create derivative works without our express written permission.</p>

    <h2 style="margin-top: 2rem;">Disclaimers</h2>
    <p>CAMPAIGN MANAGER IS PROVIDED "AS IS" AND "AS AVAILABLE" WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT. WE DO NOT WARRANT THAT THE SERVICE WILL BE UNINTERRUPTED, SECURE, OR ERROR-FREE.</p>

    <h2 style="margin-top: 2rem;">Limitation of Liability</h2>
    <p>TO THE MAXIMUM EXTENT PERMITTED BY LAW, WE SHALL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, OR ANY LOSS OF PROFITS OR REVENUES, WHETHER INCURRED DIRECTLY OR INDIRECTLY, OR ANY LOSS OF DATA, USE, GOODWILL, OR OTHER INTANGIBLE LOSSES RESULTING FROM YOUR USE OF THE SERVICE.</p>

    <h2 style="margin-top: 2rem;">Indemnification</h2>
    <p>You agree to indemnify and hold harmless Campaign Manager and its officers, directors, employees, and agents from any claims, damages, losses, liabilities, and expenses (including attorneys' fees) arising from your use of the service, your content, or your violation of these Terms.</p>

    <h2 style="margin-top: 2rem;">Changes to Terms</h2>
    <p>We may modify these Terms of Service at any time. We will provide notice of material changes by email or through the service. Your continued use after such modifications constitutes acceptance of the updated Terms.</p>

    <h2 style="margin-top: 2rem;">Governing Law</h2>
    <p>These Terms shall be governed by and construed in accordance with the laws of the State of California, United States, without regard to its conflict of law provisions.</p>

    <h2 style="margin-top: 2rem;">Contact Information</h2>
    <p>For questions about these Terms of Service, please contact us at:</p>
    <p style="margin-top: 1rem;"><strong>Email:</strong> legal@campaignmanager.com<br>
    <strong>Mail:</strong> Campaign Manager, Legal Department, 123 RPG Street, Suite 456, San Francisco, CA 94102</p>
</div>
'''),
}

for filepath, (title, header, subtitle, content) in pages.items():
    create_page(filepath, title, header, subtitle, content)

print("All company pages created successfully!")
