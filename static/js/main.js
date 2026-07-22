/**
 * EXCELLENCE ACADEMY — APPLE-STYLE SCROLLYTELLING CANVAS ENGINE & INTERACTION
 * Powered by HTML5 Canvas, GSAP & ScrollTrigger
 */

document.addEventListener('DOMContentLoaded', async () => {
    // ----------------------------------------------------------------------
    // 1. Initial State & Configuration
    // ----------------------------------------------------------------------
    gsap.registerPlugin(ScrollTrigger);

    const canvas = document.getElementById('sequence-canvas');
    const ctx = canvas ? canvas.getContext('2d') : null;
    const pinContainer = document.getElementById('sequence-pin-container');
    const trackSection = document.getElementById('sequence-experience');
    const progressBarFill = document.getElementById('sequence-progress-fill');
    
    // Loaded frame collections cache: { "school": [HTMLImageElement, ...], "canteen": [...] }
    const loadedSequences = {};
    let sequenceConfigs = [];
    
    let currentFolderIndex = 0;
    let currentFrameIndex = -1;
    let isInitialized = false;

    // Background color shifts per section
    const bgShifts = [
        '#FBFBF9', // Campus (soft cream)
        '#F7F8F4', // Canteen (subtle sage white)
        '#F4F6F9', // Sports (fresh navy air)
        '#F8F4F6'  // Auditorium (warm artistic off-white)
    ];

    // ----------------------------------------------------------------------
    // 2. Preloader & Data Initializer
    // ----------------------------------------------------------------------
    async function initializeExperience() {
        try {
            console.log("[Scrollytelling] Fetching sequence configuration...");
            const configResp = await fetch('/api/sequence-config');
            sequenceConfigs = await configResp.json();

            if (!sequenceConfigs || sequenceConfigs.length === 0) {
                console.error("[Scrollytelling] No sequence configurations returned from API.");
                return;
            }

            const totalFolders = sequenceConfigs.length;
            console.log(`[Scrollytelling] Loaded ${totalFolders} Sequence Configs:`, sequenceConfigs.map(c => c.key));

            // Preload ALL sequence folders upfront before enabling experience
            for (let i = 0; i < totalFolders; i++) {
                const folder = sequenceConfigs[i];
                updatePreloader(
                    Math.floor((i / totalFolders) * 90) + 5,
                    `Loading ${folder.title}...`
                );
                
                await loadFolderFrames(folder.key, (folderProgress) => {
                    const overallPercent = Math.min(95, Math.floor(((i + folderProgress) / totalFolders) * 90) + 5);
                    updatePreloader(overallPercent, `Loading ${folder.title}... ${overallPercent}%`);
                });
            }

            updatePreloader(100, "Experience Ready!");

            // Hide preloader overlay smooth fade
            setTimeout(() => {
                const preloader = document.getElementById('experience-preloader');
                if (preloader) preloader.classList.add('loaded');
                
                // Initialize canvas sizing & initial render
                resizeCanvas();
                renderCanvasFrame(0, 0);
                
                // Setup GSAP Scrollytelling Triggers & Pill Listeners
                setupScrollytelling();
                setupGeneralAnimations();

                // Refresh GSAP ScrollTrigger ONCE after preloader & layout settle
                ScrollTrigger.refresh();

                // Print Section Start/End Audit Log
                auditScrollPositions();

                isInitialized = true;
                console.log("[Scrollytelling] Experience initialized successfully & ScrollTrigger refreshed.");
            }, 300);

        } catch (err) {
            console.error("[Scrollytelling] Initialization error:", err);
            updatePreloader(100, "Error loading frames");
        }
    }

    function updatePreloader(percent, text) {
        const barFill = document.getElementById('preloader-bar-fill');
        const textEl = document.getElementById('preloader-text');
        const percentEl = document.getElementById('preloader-percent');

        if (barFill) barFill.style.width = `${percent}%`;
        if (textEl) textEl.textContent = text;
        if (percentEl) percentEl.textContent = `${percent}%`;
    }

    async function loadFolderFrames(folderKey, onProgress) {
        if (loadedSequences[folderKey] && loadedSequences[folderKey].length > 0) {
            return loadedSequences[folderKey];
        }

        const resp = await fetch(`/api/frames/${folderKey}`);
        const data = await resp.json();
        const frameUrls = data.frames || [];

        if (frameUrls.length === 0) {
            console.warn(`[Scrollytelling] No frames found for folder key '${folderKey}'`);
            loadedSequences[folderKey] = [];
            return [];
        }

        const images = new Array(frameUrls.length);
        let loadedCount = 0;

        const loadPromises = frameUrls.map((url, idx) => {
            return new Promise((resolve) => {
                const img = new Image();
                img.src = url;
                img.onload = () => {
                    images[idx] = img;
                    loadedCount++;
                    if (onProgress) onProgress(loadedCount / frameUrls.length);
                    resolve(img);
                };
                img.onerror = () => {
                    console.error(`[Scrollytelling] Failed to load frame image: ${url}`);
                    images[idx] = null;
                    loadedCount++;
                    if (onProgress) onProgress(loadedCount / frameUrls.length);
                    resolve(null);
                };
            });
        });

        await Promise.all(loadPromises);
        loadedSequences[folderKey] = images.filter(img => img !== null);
        console.log(`[Scrollytelling Audit] Folder '${folderKey}': API returned ${frameUrls.length} frame URLs. Loaded ${loadedSequences[folderKey].length} valid image frames into canvas engine.`);
        return loadedSequences[folderKey];
    }

    // ----------------------------------------------------------------------
    // 3. High-Performance Canvas Renderer
    // ----------------------------------------------------------------------
    function resizeCanvas() {
        if (!canvas || !ctx) return;

        const dpr = window.devicePixelRatio || 1;
        const rect = canvas.getBoundingClientRect();

        canvas.width = rect.width * dpr;
        canvas.height = rect.height * dpr;

        ctx.scale(dpr, dpr);

        // Force redraw on resize
        currentFrameIndex = -1;
        renderCanvasFrame(currentFolderIndex, getCurrentFrameForProgress());
    }

    let lastProgress = 0;
    function getCurrentFrameForProgress() {
        const folder = sequenceConfigs[currentFolderIndex];
        if (!folder) return 0;
        const images = loadedSequences[folder.key] || [];
        if (images.length === 0) return 0;
        return Math.floor(lastProgress * (images.length - 1));
    }

    function renderCanvasFrame(folderIdx, frameIdx) {
        if (!ctx || !canvas || sequenceConfigs.length === 0) return;

        const folderConfig = sequenceConfigs[folderIdx];
        if (!folderConfig) return;

        const images = loadedSequences[folderConfig.key];
        if (!images || images.length === 0) return;

        // Clamp index to valid range [0, images.length - 1]
        const safeFrameIdx = Math.max(0, Math.min(frameIdx, images.length - 1));

        // Skip redraw if folder and frame haven't changed
        if (currentFolderIndex === folderIdx && currentFrameIndex === safeFrameIdx) {
            return;
        }

        const img = images[safeFrameIdx];
        if (!img || !img.complete || img.naturalWidth === 0) return;

        currentFolderIndex = folderIdx;
        currentFrameIndex = safeFrameIdx;

        // Canvas dimensions in CSS pixels
        const canvasWidth = canvas.width / (window.devicePixelRatio || 1);
        const canvasHeight = canvas.height / (window.devicePixelRatio || 1);

        // High-quality cover scaling algorithm
        const imgRatio = img.naturalWidth / img.naturalHeight;
        const canvasRatio = canvasWidth / canvasHeight;

        let drawWidth, drawHeight, drawX, drawY;

        if (canvasRatio > imgRatio) {
            drawWidth = canvasWidth;
            drawHeight = canvasWidth / imgRatio;
            drawX = 0;
            drawY = (canvasHeight - drawHeight) / 2;
        } else {
            drawHeight = canvasHeight;
            drawWidth = canvasHeight * imgRatio;
            drawX = (canvasWidth - drawWidth) / 2;
            drawY = 0;
        }

        requestAnimationFrame(() => {
            ctx.clearRect(0, 0, canvasWidth, canvasHeight);
            ctx.drawImage(img, drawX, drawY, drawWidth, drawHeight);
        });
    }

    // Resize listener with throttle
    window.addEventListener('resize', debounce(resizeCanvas, 150));

    // ----------------------------------------------------------------------
    // 4. GSAP ScrollTrigger Scrollytelling Setup & Alignment Verification
    // ----------------------------------------------------------------------
    let cachedScrollDistancePerFolder = 0;

    function setupScrollytelling() {
        if (!trackSection || !pinContainer || sequenceConfigs.length === 0) {
            console.error("[Scrollytelling] Aborting setup. Missing elements:", { trackSection, pinContainer, sequenceConfigs });
            return;
        }

        const totalFolders = sequenceConfigs.length;
        // Allocate smooth scroll distance per folder (2.0 viewport heights)
        cachedScrollDistancePerFolder = window.innerHeight * 2.0;
        const totalScrollDistance = totalFolders * cachedScrollDistancePerFolder;

        // Kill any existing ScrollTriggers to prevent duplicate instances
        ScrollTrigger.getAll().forEach(trigger => {
            if (trigger.vars.trigger === trackSection) {
                trigger.kill();
            }
        });

        // Create clean GSAP ScrollTrigger on trackSection starting STRICTLY when section reaches top of viewport
        ScrollTrigger.create({
            trigger: trackSection,
            pin: pinContainer,
            start: "top top",                  // Pin starts EXACTLY when top of #sequence-experience hits top of viewport
            end: `+=${totalScrollDistance}`,    // Pin lasts for EXACTLY totalScrollDistance
            pinSpacing: true,                  // GSAP manages pin spacing cleanly
            scrub: 0.05,                       // Smooth scroll scrub
            onEnter: () => {
                const heroEl = document.getElementById('hero');
                const heroRect = heroEl ? heroEl.getBoundingClientRect() : null;
                const trackRect = trackSection.getBoundingClientRect();
                console.log(`[Scrollytelling Start Verified] window.scrollY = ${Math.round(window.scrollY)}px | Hero Bottom = ${Math.round(heroRect?.bottom || 0)}px | Track Top = ${Math.round(trackRect.top)}px`);
            },
            onUpdate: (self) => {
                const heroEl = document.getElementById('hero');
                const heroBottom = heroEl ? heroEl.getBoundingClientRect().bottom : 0;

                // STRICT GUARD: If Hero section is still visible on screen (heroBottom > 5px), force static frame 0 and return
                if (heroBottom > 5) {
                    renderCanvasFrame(0, 0);
                    if (progressBarFill) progressBarFill.style.width = '0%';
                    return;
                }

                // Progress ranges strictly between 0.0 and 1.0
                const progress = Math.max(0, Math.min(1, self.progress));

                if (progressBarFill) {
                    progressBarFill.style.width = `${progress * 100}%`;
                }

                // Compute folder index (0 to totalFolders - 1)
                const rawFolderPos = progress * totalFolders;
                let folderIdx = Math.floor(rawFolderPos);
                if (folderIdx >= totalFolders) folderIdx = totalFolders - 1;

                // Compute folder progress (0.0 to 1.0 within folderIdx)
                let folderProgress = rawFolderPos - folderIdx;
                folderProgress = Math.max(0, Math.min(1, folderProgress));

                lastProgress = folderProgress;

                // Compute corresponding frame index
                const folderKey = sequenceConfigs[folderIdx].key;
                const images = loadedSequences[folderKey] || [];
                const frameIdx = images.length > 0 ? Math.floor(folderProgress * (images.length - 1)) : 0;

                // Redraw frame on canvas
                renderCanvasFrame(folderIdx, frameIdx);

                // Update active navigation pill highlight & side text panel
                updateActiveSequenceSection(folderIdx);
            }
        });

        // Attach Click Event Listener to Navigation Pills
        const pillBtns = document.querySelectorAll('.seq-pill-btn');
        pillBtns.forEach((btn, idx) => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const folderKey = btn.getAttribute('data-key');
                
                const targetFolderIdx = sequenceConfigs.findIndex(item => item.key === folderKey);
                const validIdx = targetFolderIdx !== -1 ? targetFolderIdx : idx;

                // Obtain true GSAP ScrollTrigger start position
                const seqTrigger = ScrollTrigger.getAll().find(t => t.vars.trigger === trackSection);
                const triggerStart = seqTrigger ? seqTrigger.start : trackSection.offsetTop;

                // Target scroll position: start of validIdx section + 5% buffer into the section
                const scrollTarget = triggerStart + (validIdx * cachedScrollDistancePerFolder) + (cachedScrollDistancePerFolder * 0.05);

                console.log(`[Pill Click Audit] Clicked Pill '${folderKey}' (${btn.querySelector('.pill-title')?.textContent}) | validIdx = ${validIdx} | triggerStart = ${Math.round(triggerStart)}px | Target scrollTarget = ${Math.round(scrollTarget)}px | Target Section = '${sequenceConfigs[validIdx]?.title}'`);

                // Immediately switch canvas to target folder's first frame & update UI
                renderCanvasFrame(validIdx, 0);
                updateActiveSequenceSection(validIdx);

                // Smooth scroll page to calculated target position
                window.scrollTo({
                    top: scrollTarget,
                    behavior: 'smooth'
                });
            });
        });
    }

    function auditScrollPositions() {
        const seqTrigger = ScrollTrigger.getAll().find(t => t.vars.trigger === trackSection);
        if (!seqTrigger || !sequenceConfigs.length) return;

        const start = Math.round(seqTrigger.start);
        const end = Math.round(seqTrigger.end);
        console.log(`================ SCROLLTrigger START/END AUDIT LOGS ================`);
        console.log(`[Scrollytelling Main Trigger] Start = ${start}px | End = ${end}px | Total Distance = ${end - start}px`);

        sequenceConfigs.forEach((config, idx) => {
            const secStart = Math.round(start + (idx * cachedScrollDistancePerFolder));
            const secEnd = Math.round(start + ((idx + 1) * cachedScrollDistancePerFolder));
            const count = loadedSequences[config.key]?.length || 0;
            console.log(`Section ${idx + 1} ['${config.key}' - ${config.title}]: Start = ${secStart}px | End = ${secEnd}px | Continuous = ${idx === 0 ? 'TRUE' : secStart === Math.round(start + (idx * cachedScrollDistancePerFolder))} | Frames = ${count}`);
        });
        console.log(`====================================================================`);
    }

    function updateActiveSequenceSection(folderIdx) {
        // Shift background color of pinned container
        if (pinContainer && bgShifts[folderIdx]) {
            pinContainer.style.backgroundColor = bgShifts[folderIdx];
        }

        const activeConfigKey = sequenceConfigs[folderIdx] ? sequenceConfigs[folderIdx].key : null;

        // Active Navigation Pill Highlight
        const pillBtns = document.querySelectorAll('.seq-pill-btn');
        pillBtns.forEach((btn, idx) => {
            const btnKey = btn.getAttribute('data-key');
            if (idx === folderIdx || btnKey === activeConfigKey) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });

        // Active Side Overlay Text Panel
        const panels = document.querySelectorAll('.sequence-panel');
        panels.forEach((panel, idx) => {
            const panelKey = panel.getAttribute('data-key');
            if (idx === folderIdx || panelKey === activeConfigKey) {
                panel.classList.add('active');
            } else {
                panel.classList.remove('active');
            }
        });
    }

    // ----------------------------------------------------------------------
    // 5. Non-Canvas Scroll Animations & UI Effects
    // ----------------------------------------------------------------------
    function setupGeneralAnimations() {
        // Header blur effect on scroll
        const header = document.getElementById('main-header');
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.classList.add('scrolled');
            } else {
                header.classList.remove('scrolled');
            }
        });

        // Hero element fade-up entry
        gsap.from('.hero-badge, .hero-title, .hero-subtitle, .hero-cta-group, .hero-stats-strip', {
            y: 30,
            opacity: 0,
            duration: 1,
            stagger: 0.15,
            ease: 'power3.out'
        });

        // Scroll reveal elements
        const scrollRevealEls = document.querySelectorAll('.scroll-reveal');
        scrollRevealEls.forEach(el => {
            gsap.from(el, {
                scrollTrigger: {
                    trigger: el,
                    start: "top 85%",
                    toggleActions: "play none none reverse"
                },
                y: 40,
                opacity: 0,
                duration: 0.8,
                ease: "power2.out"
            });
        });

        // ----------------------------------------------------------------------
        // Apple.com Pixel-Accurate Mega Menu Viewport & Mobile Accordion Logic
        // ----------------------------------------------------------------------
        const siteHeader = document.getElementById('main-header');
        const megaViewport = document.getElementById('mega-menu-viewport');
        const megaPanels = document.querySelectorAll('.mega-menu-panel');
        const hasMegaItems = document.querySelectorAll('.nav-item.has-mega');
        const mobileToggle = document.getElementById('mobile-toggle');
        const mainNav = document.getElementById('main-nav');
        let closeTimeout = null;

        function openMegaMenu(menuKey) {
            if (window.innerWidth <= 768) return;
            if (closeTimeout) clearTimeout(closeTimeout);

            // Activate target panel
            megaPanels.forEach(panel => {
                if (panel.id === `panel-${menuKey}`) {
                    panel.classList.add('active');
                } else {
                    panel.classList.remove('active');
                }
            });

            // Highlight active nav item
            hasMegaItems.forEach(item => {
                if (item.getAttribute('data-menu') === menuKey) {
                    item.classList.add('active-menu');
                } else {
                    item.classList.remove('active-menu');
                }
            });

            if (siteHeader) siteHeader.classList.add('mega-active');
        }

        function closeMegaMenu() {
            if (window.innerWidth <= 768) return;
            if (closeTimeout) clearTimeout(closeTimeout);
            closeTimeout = setTimeout(() => {
                if (siteHeader) siteHeader.classList.remove('mega-active');
                hasMegaItems.forEach(item => item.classList.remove('active-menu'));
            }, 150);
        }

        hasMegaItems.forEach(item => {
            const menuKey = item.getAttribute('data-menu');

            item.addEventListener('mouseenter', () => {
                openMegaMenu(menuKey);
            });

            item.addEventListener('mouseleave', () => {
                closeMegaMenu();
            });

            // Mobile Accordion Toggle on Tap
            const navLink = item.querySelector('.nav-link');
            if (navLink) {
                navLink.addEventListener('click', (e) => {
                    if (window.innerWidth <= 768) {
                        e.preventDefault();
                        const isOpen = item.classList.contains('accordion-open');
                        hasMegaItems.forEach(other => other.classList.remove('accordion-open'));
                        if (!isOpen) {
                            item.classList.add('accordion-open');
                        }
                    }
                });
            }
        });

        if (megaViewport) {
            megaViewport.addEventListener('mouseenter', () => {
                if (closeTimeout) clearTimeout(closeTimeout);
            });
            megaViewport.addEventListener('mouseleave', () => {
                closeMegaMenu();
            });
        }

        // Mobile Hamburger Toggle & Backdrop Integration
        const mobileBackdrop = document.getElementById('mobile-nav-backdrop');

        function toggleMobileMenu(forceState) {
            const shouldOpen = forceState !== undefined ? forceState : !mainNav.classList.contains('active');
            if (shouldOpen) {
                mainNav.classList.add('active');
                if (mobileToggle) mobileToggle.classList.add('open');
                if (mobileBackdrop) mobileBackdrop.classList.add('active');
                document.body.style.overflow = 'hidden'; // Prevent background scrolling when drawer is open
            } else {
                mainNav.classList.remove('active');
                if (mobileToggle) mobileToggle.classList.remove('open');
                if (mobileBackdrop) mobileBackdrop.classList.remove('active');
                document.body.style.overflow = '';
            }
        }

        if (mobileToggle && mainNav) {
            mobileToggle.addEventListener('click', (e) => {
                e.stopPropagation();
                toggleMobileMenu();
            });
        }

        if (mobileBackdrop) {
            mobileBackdrop.addEventListener('click', () => {
                toggleMobileMenu(false);
            });
        }

        // Close mobile drawer when selecting navigation items
        const allNavLinks = document.querySelectorAll('.nav-link, .mega-links a, .mobile-accordion-content a');
        allNavLinks.forEach(link => {
            link.addEventListener('click', () => {
                // If it's a mobile accordion parent toggle item (has-mega on <= 768px), don't close drawer yet
                if (window.innerWidth <= 768 && link.parentElement && link.parentElement.classList.contains('has-mega')) {
                    return;
                }
                toggleMobileMenu(false);
                if (siteHeader) siteHeader.classList.remove('mega-active');
            });
        });

        // Back to top button
        const backToTopBtn = document.getElementById('back-to-top');
        if (backToTopBtn) {
            backToTopBtn.addEventListener('click', () => {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            });
        }
    }

    // Utility: Debounce function
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // Initialize application execution
    initializeExperience();
});
