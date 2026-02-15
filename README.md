# D&D Campaign Manager Dashboard

A comprehensive, responsive website for managing D&D and tabletop RPG campaigns with full feature set for Game Masters and players.

## 🎲 Features

### Core Functionality
- **Dual Home Pages**: Two different home page layouts accessible via dropdown navigation
- **Theme Toggle**: Switch between light and dark themes with persistent preferences
- **RTL Support**: Full right-to-left language support with toggle button
- **Authentication State**: Login/Logout functionality with state management
- **Responsive Design**: Fully responsive across all devices (desktop, tablet, mobile)
- **Consistent Color Scheme**: Single color scheme (burgundy/maroon) used throughout

### Pages Included (25 Total)

**Main Pages:**
1. **index.html** - Home Page 1 (Feature-focused layout)
2. **home-2.html** - Home Page 2 (Alternative layout with stats and testimonials)
3. **features.html** - Comprehensive features overview
4. **pricing.html** - Pricing plans with detailed comparison
5. **integrations.html** - Third-party integrations and API information
6. **documentation.html** - Complete documentation with sidebar navigation
7. **changelog.html** - Version history and updates
8. **status.html** - System status page
9. **404.html** - Custom error page

**Resources Pages (8 pages):**
10. **resources/getting-started.html** - Comprehensive getting started guide
11. **resources/video-tutorials.html** - Video tutorial library
12. **resources/campaign-templates.html** - Pre-built campaign templates
13. **resources/character-templates.html** - Character sheet templates
14. **resources/community-forums.html** - Community forum overview
15. **resources/support-center.html** - Support and help center
16. **resources/api-docs.html** - API documentation
17. **resources/developer-resources.html** - Developer tools and resources

**Company Pages (8 pages):**
18. **company/about.html** - About Campaign Manager
19. **company/story.html** - Company story and history
20. **company/team.html** - Team members and leadership
21. **company/careers.html** - Job openings and careers
22. **company/press.html** - Press kit and media resources
23. **company/contact.html** - Contact information and form
24. **company/privacy.html** - Privacy policy
25. **company/terms.html** - Terms of service

### Design Highlights
- Clean, professional D&D-themed design
- Custom typography using Cinzel, Lora, and Open Sans fonts
- Smooth animations and transitions
- Accessible color contrasts in both themes
- Hover effects and micro-interactions

## 🚀 Getting Started

### Installation
1. Extract the ZIP file
2. Open `index.html` in your web browser
3. All files are self-contained - no build process required

### File Structure
```
dnd-campaign-manager/
├── index.html              # Main home page
├── home-2.html            # Alternative home page
├── features.html          # Features page
├── pricing.html           # Pricing page
├── integrations.html      # Integrations page
├── documentation.html     # Documentation page
├── changelog.html         # Changelog page
├── status.html            # Status page
├── 404.html               # Error page
├── styles.css             # Main stylesheet
├── script.js              # JavaScript functionality
├── README.md              # This file
├── resources/             # Resource pages directory
│   ├── getting-started.html
│   ├── video-tutorials.html
│   ├── campaign-templates.html
│   ├── character-templates.html
│   ├── community-forums.html
│   ├── support-center.html
│   ├── api-docs.html
│   └── developer-resources.html
└── company/               # Company pages directory
    ├── about.html
    ├── story.html
    ├── team.html
    ├── careers.html
    ├── press.html
    ├── contact.html
    ├── privacy.html
    └── terms.html
```

## 🎨 Customization

### Colors
The primary color scheme is defined in CSS variables in `styles.css`:
```css
--primary-color: #8B1538;
--primary-hover: #6B0F2B;
--primary-light: #A52045;
```

### Themes
- Light theme (default)
- Dark theme
Themes persist across page reloads using localStorage

### Fonts
- **Headers**: Cinzel (serif)
- **Secondary**: Lora (serif)
- **Body**: Open Sans (sans-serif)

## 💻 Technical Details

### Browser Compatibility
- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- Mobile browsers: ✅ Full support

### Responsive Breakpoints
- Desktop: > 1024px
- Tablet: 768px - 1024px
- Mobile: < 768px

### External Dependencies
- Font Awesome 6.4.0 (CDN)
- Google Fonts (Cinzel, Lora, Open Sans)

## 🔧 Features Details

### Navigation
- Sticky navbar with dropdown menu
- Home dropdown with two page options
- Mobile-responsive hamburger menu
- Theme and RTL toggle buttons
- Login/Logout state management

### Footer
- Four-column layout with comprehensive links
- Social media icons
- Quick links to all pages
- Resource links
- Company information
- 404 page link included

### Forms
- Email subscription form on status page
- Form validation
- Success/error notifications

### Authentication
- Mock login/logout system
- Persistent state using localStorage
- Shows only Login button when logged out
- Shows only Logout button when logged in

## 📱 Mobile Experience

The site is fully optimized for mobile devices:
- Touch-friendly navigation
- Optimized font sizes
- Stacked layouts on small screens
- Mobile menu with smooth animations
- All features accessible on mobile

## 🌐 RTL Support

Complete right-to-left language support:
- Toggle button in navigation
- All layouts adjust automatically
- Text alignment reverses
- Menus and dropdowns positioned correctly
- Persistent preference

## 🎯 Best Practices

### Performance
- Optimized CSS with minimal specificity
- Efficient JavaScript with event delegation
- Lazy loading for animations
- Debounced resize handlers

### Accessibility
- Semantic HTML structure
- ARIA labels on icon buttons
- Keyboard navigation support
- High contrast ratios
- Focus indicators

### SEO
- Proper heading hierarchy
- Meta descriptions ready (add your own)
- Semantic markup
- Clean URLs

## 📝 Usage Notes

### Login/Logout
- Click "Login" button to simulate login
- Click "Logout" button to simulate logout
- State persists across page navigation
- Uses localStorage for persistence

### Theme Toggle
- Click moon/sun icon to toggle theme
- Preference saved automatically
- Applies to all pages

### RTL Toggle
- Click RTL icon to toggle text direction
- Preference saved automatically
- All layouts adjust dynamically

### Dropdown Menu
- Click "Home" to see dropdown
- Select between two home page options
- Closes when clicking outside

## 🔮 Future Enhancements

Potential additions for production use:
- Backend API integration
- Database connectivity
- User authentication system
- Campaign management dashboard
- Character sheet functionality
- Session tracking
- Real-time collaboration features

## 📄 License

This is a template project for educational and commercial use.

## 🤝 Support

For questions or issues, refer to the documentation page or contact support through the website.

---

**Made with ❤️ for the D&D community**

© 2026 Campaign Manager. All rights reserved.
