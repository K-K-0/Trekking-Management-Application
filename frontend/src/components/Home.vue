<script setup>
import { ref } from 'vue'

const stats = [
    { value: '25+', label: 'Treks' },
    { value: '120+', label: 'Happy Trekkers' },
    { value: '18', label: 'Expert Guides' },
    { value: '4.8★', label: 'Average Rating' }
]

const treks = [
    { name: 'Triund Trek', location: 'Himachal Pradesh', difficulty: 'Easy', days: 2, altitude: '2,850 m', emoji: '⛰️', color: 'linear-gradient(135deg, #43a870, #2e7d5b)' },
    { name: 'Valley of Flowers', location: 'Uttarakhand', difficulty: 'Moderate', days: 4, altitude: '3,658 m', emoji: '🌸', color: 'linear-gradient(135deg, #e0a030, #c97a2b)' },
    { name: 'Roopkund Trek', location: 'Uttarakhand', difficulty: 'Hard', days: 8, altitude: '5,029 m', emoji: '🏔️', color: 'linear-gradient(135deg, #5a7fb5, #34527e)' },
    { name: 'Kedarkantha Trek', location: 'Uttarakhand', difficulty: 'Moderate', days: 4, altitude: '3,800 m', emoji: '❄️', color: 'linear-gradient(135deg, #6aa5c9, #3f7aa3)' },
    { name: 'Hampta Pass', location: 'Himachal Pradesh', difficulty: 'Moderate', days: 5, altitude: '4,270 m', emoji: '🌄', color: 'linear-gradient(135deg, #b0709e, #7e4a73)' },
    { name: 'Everest Base Camp', location: 'Nepal', difficulty: 'Hard', days: 12, altitude: '5,364 m', emoji: '🗻', color: 'linear-gradient(135deg, #4a5568, #2d3748)' }
]

const features = [
    { icon: '🧭', title: 'Expert Guides', text: 'Every group is led by trained staff who know the route well.' },
    { icon: '🛡️', title: 'Safety First', text: 'Small groups, planned routes, first aid and proper checks.' },
    { icon: '📅', title: 'Easy Planning', text: 'Clear dates, durations and slots left for every trek.' },
    { icon: '🎒', title: 'Gear Advice', text: 'Simple packing lists so you carry what you need, nothing more.' },
    { icon: '🍲', title: 'Good Food', text: 'Hot meals and snacks to keep your energy up on the trail.' },
    { icon: '🌱', title: 'Eco Friendly', text: 'We follow leave-no-trace rules and keep the mountains clean.' }
]

const levels = [
    { name: 'Easy', badge: 'bg-success', text: 'Short trails, gentle slopes. Good for beginners and families.' },
    { name: 'Moderate', badge: 'bg-warning text-dark', text: 'Longer days and some steep sections. Basic fitness needed.' },
    { name: 'Hard', badge: 'bg-danger', text: 'High altitude and long climbs. For experienced trekkers.' }
]

const steps = [
    { number: 1, title: 'Pick a Trek', text: 'Browse treks by location, difficulty and duration.' },
    { number: 2, title: 'Check the Dates', text: 'See the schedule and how many slots are left.' },
    { number: 3, title: 'Get Ready', text: 'Pack your bag using our simple checklist.' },
    { number: 4, title: 'Start Trekking', text: 'Meet your guide and enjoy the trail.' }
]

const reviews = [
    { name: 'Amit Sharma', trek: 'Valley of Flowers', text: 'Well organized from start to end. The guide was friendly and very helpful.' },
    { name: 'Priya Patel', trek: 'Triund Trek', text: 'My first trek and I felt safe the whole time. The views were amazing.' },
    { name: 'Rahul Verma', trek: 'Roopkund Trek', text: 'Tough climb, but the team made it smooth. Would go again.' }
]

const faqs = [
    { q: 'Do I need experience to trek?', a: 'Not for easy treks. Each trek shows its difficulty so you can pick one that suits your fitness.' },
    { q: 'What should I carry?', a: 'Comfortable shoes, warm layers, a rain jacket, water bottle and a small first aid kit. We share a full list before each trek.' },
    { q: 'What if a trek is full?', a: 'The slots left are shown on every trek. When it reaches zero, the trek is marked as fully booked.' },
    { q: 'Can I cancel a booking?', a: 'Yes, you can cancel a booked trek from your bookings page before it starts.' }
]

const openFaq = ref(0)

const toggleFaq = (index) => {
    openFaq.value = openFaq.value === index ? -1 : index
}
</script>

<template>
    <div class="home">

        <nav class="navbar bg-white border-bottom px-4 sticky-top">
            <span class="navbar-brand fw-bold">🏔️ Trekking Management</span>

            <div class="d-none d-md-flex gap-4 small fw-semibold">
                <a href="#treks" class="nav-link-simple">Treks</a>
                <a href="#why" class="nav-link-simple">Why Us</a>
                <a href="#levels" class="nav-link-simple">Difficulty</a>
                <a href="#reviews" class="nav-link-simple">Reviews</a>
                <a href="#faq" class="nav-link-simple">FAQ</a>
            </div>

            <div class="d-flex gap-2">
                <router-link to="/login" class="btn btn-outline-success btn-sm px-3">Login</router-link>
                <router-link to="/register" class="btn btn-success btn-sm px-3">Sign Up</router-link>
            </div>
        </nav>

        <section class="hero text-white text-center">
            <div class="container hero-content">
                <span class="hero-tag">Guided treks across the Himalayas</span>
                <h1 class="fw-bold display-3 mt-3">Find Your Next<br>Mountain Adventure</h1>
                <p class="lead mt-3 mb-4 mx-auto hero-text">
                    Easy weekend trails to high-altitude climbs. Pick a trek, meet your guide and go.
                </p>
                <div class="d-flex flex-wrap justify-content-center gap-3">
                    <router-link to="/register" class="btn btn-success btn-lg px-4">Get Started</router-link>
                    <router-link to="/login" class="btn btn-outline-light btn-lg px-4">Login</router-link>
                </div>
            </div>
        </section>

        <section class="container stats-wrap">
            <div class="row g-3">
                <div v-for="s in stats" :key="s.label" class="col-6 col-lg-3">
                    <div class="stat-box text-center">
                        <div class="stat-value">{{ s.value }}</div>
                        <div class="text-muted small">{{ s.label }}</div>
                    </div>
                </div>
            </div>
        </section>

        <section id="treks" class="container py-5 mt-4">
            <h2 class="fw-bold text-center mb-1">Popular Treks</h2>
            <p class="text-muted text-center mb-4">Hand-picked routes loved by our trekkers</p>

            <div class="row g-4">
                <div v-for="trek in treks" :key="trek.name" class="col-12 col-md-6 col-lg-4">
                    <div class="trek-card">
                        <div class="trek-image" :style="{ background: trek.color }">
                            <span>{{ trek.emoji }}</span>
                        </div>
                        <div class="p-3">
                            <div class="d-flex justify-content-between align-items-start mb-2">
                                <h5 class="fw-bold mb-0">{{ trek.name }}</h5>
                                <span class="badge" :class="{
                                    'bg-success': trek.difficulty === 'Easy',
                                    'bg-warning text-dark': trek.difficulty === 'Moderate',
                                    'bg-danger': trek.difficulty === 'Hard'
                                }">{{ trek.difficulty }}</span>
                            </div>
                            <p class="text-muted small mb-3">📍 {{ trek.location }}</p>
                            <div class="d-flex justify-content-between small border-top pt-2">
                                <span>🕒 {{ trek.days }} days</span>
                                <span>📈 {{ trek.altitude }}</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="why" class="bg-white py-5">
            <div class="container">
                <h2 class="fw-bold text-center mb-1">Why Trek With Us</h2>
                <p class="text-muted text-center mb-4">Everything is taken care of, so you can enjoy the walk</p>

                <div class="row g-3">
                    <div v-for="item in features" :key="item.title" class="col-12 col-sm-6 col-lg-4">
                        <div class="feature-box">
                            <div class="feature-icon">{{ item.icon }}</div>
                            <div>
                                <h6 class="fw-bold mb-1">{{ item.title }}</h6>
                                <p class="text-muted small mb-0">{{ item.text }}</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="levels" class="container py-5">
            <h2 class="fw-bold text-center mb-1">Choose Your Level</h2>
            <p class="text-muted text-center mb-4">Every trek is rated so you know what to expect</p>

            <div class="row g-3">
                <div v-for="level in levels" :key="level.name" class="col-12 col-md-4">
                    <div class="level-box text-center">
                        <span class="badge fs-6 px-3 py-2 mb-3" :class="level.badge">{{ level.name }}</span>
                        <p class="text-muted mb-0">{{ level.text }}</p>
                    </div>
                </div>
            </div>
        </section>

        <section id="how" class="bg-white py-5">
            <div class="container">
                <h2 class="fw-bold text-center mb-4">How It Works</h2>
                <div class="row g-3">
                    <div v-for="step in steps" :key="step.number" class="col-12 col-sm-6 col-lg-3">
                        <div class="text-center px-2">
                            <div class="step-number">{{ step.number }}</div>
                            <h6 class="fw-bold">{{ step.title }}</h6>
                            <p class="text-muted small mb-0">{{ step.text }}</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="reviews" class="container py-5">
            <h2 class="fw-bold text-center mb-1">What Trekkers Say</h2>
            <p class="text-muted text-center mb-4">Real feedback from our groups</p>

            <div class="row g-3">
                <div v-for="r in reviews" :key="r.name" class="col-12 col-md-4">
                    <div class="review-box">
                        <div class="stars mb-2">★★★★★</div>
                        <p class="mb-3">"{{ r.text }}"</p>
                        <div class="d-flex align-items-center gap-2">
                            <div class="avatar">{{ r.name.charAt(0) }}</div>
                            <div>
                                <div class="fw-semibold small">{{ r.name }}</div>
                                <div class="text-muted" style="font-size: 0.75rem;">{{ r.trek }}</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section id="faq" class="bg-white py-5">
            <div class="container faq-wrap">
                <h2 class="fw-bold text-center mb-4">Frequently Asked Questions</h2>

                <div v-for="(item, index) in faqs" :key="item.q" class="faq-item">
                    <button class="faq-question" @click="toggleFaq(index)">
                        <span>{{ item.q }}</span>
                        <span>{{ openFaq === index ? '−' : '+' }}</span>
                    </button>
                    <p v-if="openFaq === index" class="faq-answer">{{ item.a }}</p>
                </div>
            </div>
        </section>

        <section class="cta text-white text-center">
            <div class="container py-5">
                <h2 class="fw-bold mb-2">Ready for the mountains?</h2>
                <p class="mb-4">Create a free account and book your first trek today.</p>
                <router-link to="/register" class="btn btn-light btn-lg px-4 fw-semibold me-2">Sign Up</router-link>
                <router-link to="/login" class="btn btn-outline-light btn-lg px-4">Login</router-link>
            </div>
        </section>

        <footer class="footer text-white-50 py-5">
            <div class="container">
                <div class="row g-4">
                    <div class="col-12 col-md-5">
                        <h5 class="text-white fw-bold">🏔️ Trekking Management</h5>
                        <p class="small mb-0">Guided treks for beginners and experienced hikers. Safe, organized and unforgettable.</p>
                    </div>
                    <div class="col-6 col-md-3">
                        <h6 class="text-white">Explore</h6>
                        <ul class="list-unstyled small mb-0">
                            <li><a href="#treks" class="footer-link">Treks</a></li>
                            <li><a href="#levels" class="footer-link">Difficulty</a></li>
                            <li><a href="#reviews" class="footer-link">Reviews</a></li>
                            <li><a href="#faq" class="footer-link">FAQ</a></li>
                        </ul>
                    </div>
                    <div class="col-6 col-md-4">
                        <h6 class="text-white">Account</h6>
                        <ul class="list-unstyled small mb-0">
                            <li><router-link to="/login" class="footer-link">Login</router-link></li>
                            <li><router-link to="/register" class="footer-link">Sign Up</router-link></li>
                            <li>📧 hello@trekking.com</li>
                            <li>📞 +91 98765 43210</li>
                        </ul>
                    </div>
                </div>
                <hr class="border-secondary my-4">
                <div class="text-center small">© 2026 Trekking Management Application</div>
            </div>
        </footer>

    </div>
</template>

<style scoped>
.home {
    background: #f8f9fa;
    min-height: 100vh;
    scroll-behavior: smooth;
}

.nav-link-simple {
    color: #495057;
    text-decoration: none;
}

.nav-link-simple:hover {
    color: #198754;
}

.hero {
    padding: 130px 16px 150px;
    background:
        linear-gradient(rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.6)),
        linear-gradient(135deg, #2e7d5b, #3a6ea5 60%, #2d3a63);
}

.hero-tag {
    display: inline-block;
    padding: 6px 16px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.15);
    font-size: 0.85rem;
}

.hero-text {
    max-width: 600px;
}

.stats-wrap {
    margin-top: -60px;
    position: relative;
    z-index: 2;
}

.stat-box {
    background: white;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.1);
}

.stat-value {
    font-size: 1.9rem;
    font-weight: 700;
    color: #198754;
}

.trek-card {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 14px;
    overflow: hidden;
    height: 100%;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.trek-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 22px rgba(0, 0, 0, 0.12);
}

.trek-image {
    height: 150px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3.5rem;
}

.feature-box {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    background: #f8f9fa;
    border: 1px solid #e9ecef;
    border-radius: 12px;
    padding: 18px;
    height: 100%;
}

.feature-icon {
    font-size: 1.6rem;
    width: 48px;
    height: 48px;
    flex-shrink: 0;
    border-radius: 12px;
    background: #e8f5ee;
    display: flex;
    align-items: center;
    justify-content: center;
}

.level-box {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 12px;
    padding: 28px 20px;
    height: 100%;
}

.step-number {
    width: 48px;
    height: 48px;
    margin: 0 auto 12px;
    border-radius: 50%;
    background: #198754;
    color: white;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}

.review-box {
    background: white;
    border: 1px solid #dee2e6;
    border-radius: 12px;
    padding: 20px;
    height: 100%;
}

.stars {
    color: #f5b301;
    letter-spacing: 2px;
}

.avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #eaf2ff;
    color: #0d6efd;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
}

.faq-wrap {
    max-width: 760px;
}

.faq-item {
    border: 1px solid #dee2e6;
    border-radius: 10px;
    margin-bottom: 10px;
    background: white;
    overflow: hidden;
}

.faq-question {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 18px;
    background: white;
    border: 0;
    font-weight: 600;
    text-align: left;
}

.faq-answer {
    margin: 0;
    padding: 0 18px 16px;
    color: #6c757d;
}

.cta {
    background: linear-gradient(135deg, #198754, #2e7d5b 50%, #3a6ea5);
}

.footer {
    background: #212529;
}

.footer-link {
    color: rgba(255, 255, 255, 0.6);
    text-decoration: none;
    line-height: 2;
}

.footer-link:hover {
    color: white;
}
</style>