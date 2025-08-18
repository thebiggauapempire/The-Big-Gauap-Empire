import { useState, useEffect } from "react";
import "./App.css";
import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Header Component
const Header = () => {
  const scrollToSection = (sectionId) => {
    const element = document.getElementById(sectionId);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <header className="fixed top-0 w-full flex justify-between items-center px-8 py-4 bg-black z-50">
      <div className="logo">
        <h2 className="text-xl font-bold text-yellow-400">Big Gauap Empire</h2>
      </div>
      <nav>
        <ul className="flex gap-6">
          <li><button onClick={() => scrollToSection('home')} className="text-white font-bold hover:text-yellow-400 transition-colors">Home</button></li>
          <li><button onClick={() => scrollToSection('about')} className="text-white font-bold hover:text-yellow-400 transition-colors">About</button></li>
          <li><button onClick={() => scrollToSection('store')} className="text-white font-bold hover:text-yellow-400 transition-colors">Store</button></li>
          <li><button onClick={() => scrollToSection('contact')} className="text-white font-bold hover:text-yellow-400 transition-colors">Contact</button></li>
        </ul>
      </nav>
    </header>
  );
};

// Hero Section Component
const HeroSection = () => {
  const scrollToStore = () => {
    const element = document.getElementById('store');
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <section id="home" className="min-h-screen flex items-center justify-center text-center bg-gradient-to-br from-gray-900 via-black to-gray-800 pt-20">
      <div className="max-w-4xl px-8">
        <h1 className="text-6xl font-bold text-white mb-6 tracking-tight">
          Welcome to <span className="text-yellow-400">Big Gauap Empire</span>
        </h1>
        <p className="text-xl text-gray-300 mb-8 leading-relaxed">
          Empowering hustlers and inspiring dreams through Rise & Grind streetwear.
        </p>
        <button
          onClick={scrollToStore}
          className="inline-block px-8 py-4 bg-yellow-400 text-black text-lg font-bold rounded-lg hover:bg-yellow-300 transition-all transform hover:scale-105 shadow-lg"
        >
          Shop Rise & Grind
        </button>
      </div>
    </section>
  );
};

// About Section Component
const AboutSection = () => {
  return (
    <section id="about" className="min-h-screen flex items-center justify-center bg-gray-900 px-8 py-20">
      <div className="max-w-4xl text-center">
        <h2 className="text-4xl font-bold text-white mb-8">About Big Gauap Empire</h2>
        <p className="text-lg text-gray-300 leading-relaxed mb-8">
          Big Gauap Empire inspires motivation and hustle. Our flagship brand, Rise & Grind, delivers 
          streetwear that empowers and uplifts. Hoodies, tees, and sneakers carry messages of 
          determination and style.
        </p>
        <div className="w-24 h-24 mx-auto bg-yellow-400 rounded-full flex items-center justify-center">
          <span className="text-black font-bold text-2xl">R&G</span>
        </div>
      </div>
    </section>
  );
};

// Product Card Component
const ProductCard = ({ product }) => {
  const handleBuyNow = () => {
    // Create PayPal form and submit
    const form = document.createElement('form');
    form.action = 'https://www.paypal.com/cgi-bin/webscr';
    form.method = 'post';
    form.target = '_top';

    const inputs = [
      { name: 'cmd', value: '_xclick' },
      { name: 'business', value: 'bennylight0@gmail.com' },
      { name: 'item_name', value: product.name },
      { name: 'amount', value: product.price.toFixed(2) },
      { name: 'currency_code', value: 'USD' }
    ];

    inputs.forEach(input => {
      const hiddenInput = document.createElement('input');
      hiddenInput.type = 'hidden';
      hiddenInput.name = input.name;
      hiddenInput.value = input.value;
      form.appendChild(hiddenInput);
    });

    document.body.appendChild(form);
    form.submit();
    document.body.removeChild(form);
  };

  return (
    <div className="bg-gray-800 rounded-xl p-6 w-80 text-center transform hover:scale-105 transition-all duration-300 shadow-xl">
      <img 
        src={product.image_url} 
        alt={product.name}
        className="w-full h-64 object-cover rounded-lg mb-4"
      />
      <h3 className="text-xl font-bold text-white mb-2">{product.name}</h3>
      <p className="text-gray-400 mb-3">{product.description}</p>
      <p className="text-2xl font-bold text-yellow-400 mb-4">${product.price}</p>
      <button
        onClick={handleBuyNow}
        className="w-full px-6 py-3 bg-yellow-400 text-black font-bold rounded-lg hover:bg-yellow-300 transition-all shadow-lg"
      >
        Buy Now
      </button>
    </div>
  );
};

// Store Section Component
const StoreSection = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await axios.get(`${API}/products`);
        setProducts(response.data);
        setLoading(false);
      } catch (err) {
        console.error('Error fetching products:', err);
        setError('Failed to load products');
        setLoading(false);
      }
    };

    fetchProducts();
  }, []);

  if (loading) {
    return (
      <section id="store" className="min-h-screen flex items-center justify-center bg-black px-8 py-20">
        <div className="text-white text-xl">Loading products...</div>
      </section>
    );
  }

  if (error) {
    return (
      <section id="store" className="min-h-screen flex items-center justify-center bg-black px-8 py-20">
        <div className="text-red-400 text-xl">{error}</div>
      </section>
    );
  }

  return (
    <section id="store" className="min-h-screen bg-black px-8 py-20">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold text-white text-center mb-12">Shop Rise & Grind</h2>
        <div className="flex flex-wrap justify-center gap-8">
          {products.map(product => (
            <ProductCard key={product.id} product={product} />
          ))}
        </div>
      </div>
    </section>
  );
};

// Contact Section Component
const ContactSection = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    message: ''
  });
  const [submitting, setSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState(null);

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    setError(null);

    try {
      await axios.post(`${API}/contact`, formData);
      setSubmitted(true);
      setFormData({ name: '', email: '', message: '' });
    } catch (err) {
      console.error('Error submitting contact form:', err);
      setError('Failed to send message. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (submitted) {
    return (
      <section id="contact" className="min-h-screen flex items-center justify-center bg-gray-900 px-8 py-20">
        <div className="max-w-2xl text-center">
          <h2 className="text-4xl font-bold text-white mb-8">Thank You!</h2>
          <p className="text-xl text-green-400 mb-6">Your message has been sent successfully.</p>
          <button
            onClick={() => setSubmitted(false)}
            className="px-6 py-3 bg-yellow-400 text-black font-bold rounded-lg hover:bg-yellow-300 transition-all"
          >
            Send Another Message
          </button>
        </div>
      </section>
    );
  }

  return (
    <section id="contact" className="min-h-screen flex items-center justify-center bg-gray-900 px-8 py-20">
      <div className="max-w-2xl w-full">
        <h2 className="text-4xl font-bold text-white text-center mb-8">Contact Us</h2>
        <p className="text-lg text-gray-300 text-center mb-8">
          Have questions or inquiries? Reach out to us:
        </p>
        
        <form onSubmit={handleSubmit} className="space-y-6">
          <input
            type="text"
            name="name"
            placeholder="Your Name"
            value={formData.name}
            onChange={handleInputChange}
            required
            className="w-full px-4 py-3 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-yellow-400 focus:outline-none"
          />
          
          <input
            type="email"
            name="email"
            placeholder="Your Email"
            value={formData.email}
            onChange={handleInputChange}
            required
            className="w-full px-4 py-3 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-yellow-400 focus:outline-none"
          />
          
          <textarea
            name="message"
            placeholder="Your Message"
            value={formData.message}
            onChange={handleInputChange}
            required
            rows="6"
            className="w-full px-4 py-3 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-yellow-400 focus:outline-none resize-vertical"
          />
          
          {error && (
            <div className="text-red-400 text-center">{error}</div>
          )}
          
          <button
            type="submit"
            disabled={submitting}
            className="w-full px-6 py-4 bg-yellow-400 text-black font-bold rounded-lg hover:bg-yellow-300 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {submitting ? 'Sending...' : 'Send Message'}
          </button>
        </form>
      </div>
    </section>
  );
};

// Footer Component
const Footer = () => {
  return (
    <footer className="text-center py-8 bg-black">
      <p className="text-gray-400">
        &copy; 2025 Big Gauap Empire. All rights reserved.
      </p>
    </footer>
  );
};

// Main App Component
function App() {
  return (
    <div className="App">
      <Header />
      <HeroSection />
      <AboutSection />
      <StoreSection />
      <ContactSection />
      <Footer />
    </div>
  );
}

export default App;