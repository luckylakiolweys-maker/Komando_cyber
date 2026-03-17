import React, { useState, useEffect, useRef } from 'react';
import { 
  Shield, 
  Terminal, 
  Cpu, 
  MessageSquare, 
  Activity, 
  Lock, 
  Unlock, 
  Send, 
  Settings, 
  Zap, 
  Wifi, 
  Globe,
  AlertTriangle,
  User,
  Power
} from 'lucide-react';

// Konfigurasi API
const apiKey = ""; // Diset otomatis oleh environment

const App = () => {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [isAiLoading, setIsAiLoading] = useState(false);
  const [chatHistory, setChatHistory] = useState([
    { role: 'system', text: 'Sistem Terhubung. Selamat datang, Komandan. Menunggu instruksi...' }
  ]);
  const [userInput, setUserInput] = useState('');
  const [encryptionInput, setEncryptionInput] = useState('');
  const [encryptionResult, setEncryptionResult] = useState('');
  const [systemLogs, setSystemLogs] = useState([]);
  const chatEndRef = useRef(null);

  // Auto-scroll chat
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatHistory]);

  // Simulasi Log Sistem
  useEffect(() => {
    const logs = [
      "Mendeteksi percobaan penetrasi dari IP 192.168.1.102...",
      "Firewall aktif. Ancaman dinetralkan.",
      "Database SSN sedang sinkronisasi...",
      "Enkripsi Quantum diaktifkan.",
      "Menganalisis paket data mencurigakan..."
    ];
    
    const interval = setInterval(() => {
      const randomLog = logs[Math.floor(Math.random() * logs.length)];
      setSystemLogs(prev => [
        { time: new Date().toLocaleTimeString(), msg: randomLog },
        ...prev.slice(0, 5)
      ]);
    }, 4000);
    
    return () => clearInterval(interval);
  }, []);

  // Fungsi Chat AI Gemini
  const handleAiChat = async (e) => {
    e.preventDefault();
    if (!userInput.trim()) return;

    const currentInput = userInput;
    setUserInput('');
    setChatHistory(prev => [...prev, { role: 'user', text: currentInput }]);
    setIsAiLoading(true);

    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${apiKey}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [{ parts: [{ text: `Kamu adalah asisten AI canggih untuk Komando Cyber SSN. Kamu ahli dalam keamanan siber, pemrograman, dan strategi digital. Jawablah dengan gaya profesional, teknis, namun tetap ramah. Pertanyaan: ${currentInput}` }] }],
          systemInstruction: { parts: [{ text: "Bertindaklah sebagai operator pusat komando siber elit." }] }
        })
      });

      const data = await response.json();
      const aiText = data.candidates?.[0]?.content?.parts?.[0]?.text || "Maaf Komandan, ada gangguan pada uplink satelit.";
      
      setChatHistory(prev => [...prev, { role: 'ai', text: aiText }]);
    } catch (error) {
      setChatHistory(prev => [...prev, { role: 'ai', text: "Error: Gagal menghubungi pusat data." }]);
    } finally {
      setIsAiLoading(false);
    }
  };

  // Fungsi Enkripsi (Sederhana untuk demo)
  const handleEncrypt = () => {
    setEncryptionResult(btoa(encryptionInput));
    setSystemLogs(prev => [{ time: new Date().toLocaleTimeString(), msg: "Proses enkripsi berhasil." }, ...prev]);
  };

  const handleDecrypt = () => {
    try {
      setEncryptionResult(atob(encryptionInput));
      setSystemLogs(prev => [{ time: new Date().toLocaleTimeString(), msg: "Proses dekripsi berhasil." }, ...prev]);
    } catch (e) {
      setEncryptionResult("Data tidak valid untuk didekripsi.");
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-cyan-400 font-mono selection:bg-cyan-900 selection:text-white">
      {/* Background Effect */}
      <div className="fixed inset-0 pointer-events-none opacity-5 overflow-hidden">
        <div className="absolute inset-0 bg-[linear-gradient(rgba(18,16,16,0)_50%,rgba(0,0,0,0.25)_50%),linear-gradient(90deg,rgba(255,0,0,0.06),rgba(0,255,0,0.02),rgba(0,0,255,0.06))] z-10 bg-[length:100%_2px,3px_100%]" />
        <div className="grid grid-cols-12 gap-2 p-4 animate-pulse">
          {Array.from({ length: 48 }).map((_, i) => (
            <div key={i} className="h-24 bg-cyan-900/20 rounded border border-cyan-800/30" />
          ))}
        </div>
      </div>

      {/* Top Navigation */}
      <header className="sticky top-0 z-50 bg-slate-950/80 backdrop-blur-md border-b border-cyan-800 p-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-cyan-900/30 rounded-lg border border-cyan-500 shadow-[0_0_15px_rgba(6,182,212,0.5)]">
              <Shield size={24} className="text-cyan-400" />
            </div>
            <div>
              <h1 className="text-xl font-bold tracking-widest text-white uppercase">Komando Cyber <span className="text-cyan-400">SSN</span></h1>
              <p className="text-[10px] text-cyan-600 flex items-center gap-1">
                <Activity size={10} className="animate-pulse" /> SYSTEM: SECURE | ENCRYPTION: ACTIVE
              </p>
            </div>
          </div>
          
          <nav className="hidden md:flex items-center gap-1 bg-slate-900 p-1 rounded-lg border border-cyan-900/50">
            {[
              { id: 'dashboard', icon: Cpu, label: 'CMD Center' },
              { id: 'ai', icon: MessageSquare, label: 'Cyber AI' },
              { id: 'tools', icon: Settings, label: 'Arsenal' },
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-4 py-2 rounded transition-all ${
                  activeTab === tab.id 
                  ? 'bg-cyan-500 text-slate-950 shadow-[0_0_10px_rgba(6,182,212,0.4)]' 
                  : 'text-cyan-600 hover:text-cyan-400 hover:bg-slate-800'
                }`}
              >
                <tab.icon size={16} />
                <span className="text-sm font-bold">{tab.label}</span>
              </button>
            ))}
          </nav>

          <div className="flex items-center gap-4">
             <div className="flex items-center gap-2 px-3 py-1 bg-green-500/10 border border-green-500/30 rounded-full">
                <span className="w-2 h-2 bg-green-500 rounded-full animate-ping" />
                <span className="text-xs text-green-400">ONLINE</span>
             </div>
             <button className="p-2 text-red-500 hover:bg-red-500/10 rounded-full border border-transparent hover:border-red-500/30 transition-all">
                <Power size={20} />
             </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative z-10 max-w-7xl mx-auto p-4 md:p-6 lg:p-8">
        
        {/* DASHBOARD TAB */}
        {activeTab === 'dashboard' && (
          <div className="space-y-6 animate-in fade-in duration-500">
            {/* Stats Row */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              {[
                { label: 'Uplink Speed', value: '450 Gbps', icon: Zap, color: 'text-yellow-400' },
                { label: 'Threats Blocked', value: '14,293', icon: Shield, color: 'text-green-400' },
                { label: 'Network Load', value: '24%', icon: Activity, color: 'text-cyan-400' },
                { label: 'Active Nodes', value: '1,042', icon: Globe, color: 'text-purple-400' },
              ].map((stat, i) => (
                <div key={i} className="bg-slate-900/50 border border-cyan-900 p-4 rounded-xl flex items-center justify-between group hover:border-cyan-500/50 transition-all">
                  <div>
                    <p className="text-[10px] text-cyan-600 uppercase tracking-tighter">{stat.label}</p>
                    <p className={`text-2xl font-black ${stat.color}`}>{stat.value}</p>
                  </div>
                  <stat.icon size={24} className={`${stat.color} opacity-40 group-hover:opacity-100 transition-all`} />
                </div>
              ))}
            </div>

            {/* Middle Row */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* System Log */}
              <div className="lg:col-span-2 bg-slate-900/50 border border-cyan-900 rounded-xl overflow-hidden">
                <div className="bg-cyan-950/30 p-3 border-b border-cyan-900 flex justify-between items-center">
                  <div className="flex items-center gap-2 text-cyan-400">
                    <Terminal size={16} />
                    <span className="text-sm font-bold uppercase tracking-wider">Pusat Log Sistem</span>
                  </div>
                  <div className="flex gap-1">
                    <div className="w-2 h-2 rounded-full bg-red-500/50" />
                    <div className="w-2 h-2 rounded-full bg-yellow-500/50" />
                    <div className="w-2 h-2 rounded-full bg-green-500/50" />
                  </div>
                </div>
                <div className="p-4 h-[350px] overflow-y-auto space-y-2 text-sm">
                  {systemLogs.map((log, i) => (
                    <div key={i} className="flex gap-4 border-l border-cyan-900/50 pl-4 py-1 hover:bg-cyan-900/10">
                      <span className="text-cyan-700 min-w-[80px]">[{log.time}]</span>
                      <span className="text-white/80">{log.msg}</span>
                    </div>
                  ))}
                  <div className="animate-pulse text-cyan-500">_</div>
                </div>
              </div>

              {/* Status Map/Visual */}
              <div className="bg-slate-900/50 border border-cyan-900 rounded-xl p-6 flex flex-col items-center justify-center space-y-4 text-center">
                <div className="relative">
                  <div className="w-32 h-32 rounded-full border-4 border-cyan-500/20 border-t-cyan-500 animate-spin" />
                  <div className="absolute inset-0 flex items-center justify-center">
                    <Globe size={48} className="text-cyan-500 animate-pulse" />
                  </div>
                </div>
                <div>
                  <h3 className="text-white font-bold text-lg">Cakupan Global</h3>
                  <p className="text-sm text-cyan-600">Pemantauan trafik real-time dari 7 benua aktif.</p>
                </div>
                <button className="w-full py-2 bg-cyan-900/30 hover:bg-cyan-900/50 border border-cyan-700 rounded-lg text-xs font-bold transition-all">
                  LIHAT PETA PENETRASI
                </button>
              </div>
            </div>
          </div>
        )}

        {/* AI CHAT TAB */}
        {activeTab === 'ai' && (
          <div className="max-w-4xl mx-auto h-[70vh] flex flex-col animate-in slide-in-from-bottom duration-500">
            <div className="flex-1 bg-slate-900/50 border border-cyan-900 rounded-t-xl overflow-hidden flex flex-col">
              <div className="p-4 border-b border-cyan-900 bg-cyan-950/20 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-full bg-cyan-500 flex items-center justify-center text-slate-950">
                    <MessageSquare size={18} />
                  </div>
                  <div>
                    <h2 className="text-sm font-bold text-white uppercase">Neural Network Asissten</h2>
                    <p className="text-[10px] text-green-500">Enkripsi End-to-End Aktif</p>
                  </div>
                </div>
              </div>

              <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-[url('https://www.transparenttextures.com/patterns/carbon-fibre.png')]">
                {chatHistory.map((msg, i) => (
                  <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-[80%] p-4 rounded-2xl ${
                      msg.role === 'user' 
                      ? 'bg-cyan-600 text-white rounded-br-none' 
                      : msg.role === 'system'
                      ? 'bg-slate-800 text-cyan-500 border border-cyan-900 text-xs italic'
                      : 'bg-slate-800 text-cyan-100 rounded-bl-none border border-cyan-900/50'
                    }`}>
                      {msg.text}
                    </div>
                  </div>
                ))}
                {isAiLoading && (
                  <div className="flex justify-start">
                    <div className="bg-slate-800 p-4 rounded-2xl rounded-bl-none border border-cyan-900/50">
                      <div className="flex gap-1">
                        <div className="w-2 h-2 bg-cyan-500 rounded-full animate-bounce" />
                        <div className="w-2 h-2 bg-cyan-500 rounded-full animate-bounce [animation-delay:0.2s]" />
                        <div className="w-2 h-2 bg-cyan-500 rounded-full animate-bounce [animation-delay:0.4s]" />
                      </div>
                    </div>
                  </div>
                )}
                <div ref={chatEndRef} />
              </div>

              <form onSubmit={handleAiChat} className="p-4 bg-slate-950 border-t border-cyan-900">
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={userInput}
                    onChange={(e) => setUserInput(e.target.value)}
                    placeholder="Masukkan perintah atau pertanyaan..."
                    className="flex-1 bg-slate-900 border border-cyan-900 rounded-lg px-4 py-3 text-cyan-400 focus:outline-none focus:ring-1 focus:ring-cyan-500"
                  />
                  <button 
                    disabled={isAiLoading}
                    className="p-3 bg-cyan-500 text-slate-950 rounded-lg hover:bg-cyan-400 transition-all disabled:opacity-50"
                  >
                    <Send size={20} />
                  </button>
                </div>
              </form>
            </div>
          </div>
        )}

        {/* TOOLS TAB */}
        {activeTab === 'tools' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 animate-in zoom-in duration-500">
            {/* Tool 1: Encoder */}
            <div className="bg-slate-900/50 border border-cyan-900 rounded-xl p-6 space-y-4">
              <div className="flex items-center gap-2 text-cyan-400">
                <Lock size={20} />
                <h2 className="text-lg font-bold">Base64 Crypter</h2>
              </div>
              <p className="text-sm text-cyan-700">Gunakan alat ini untuk mengenkripsi atau mendekripsi pesan singkat sebelum dikirim melalui jaringan publik.</p>
              <textarea 
                value={encryptionInput}
                onChange={(e) => setEncryptionInput(e.target.value)}
                placeholder="Teks untuk diproses..."
                className="w-full h-32 bg-slate-950 border border-cyan-900 rounded-lg p-3 text-cyan-400 focus:outline-none focus:border-cyan-500 resize-none"
              />
              <div className="grid grid-cols-2 gap-3">
                <button onClick={handleEncrypt} className="flex items-center justify-center gap-2 py-3 bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-500/50 rounded-lg text-cyan-400 font-bold">
                  <Lock size={16} /> ENCRYPT
                </button>
                <button onClick={handleDecrypt} className="flex items-center justify-center gap-2 py-3 bg-cyan-900/20 hover:bg-cyan-900/40 border border-cyan-800 rounded-lg text-cyan-600 font-bold">
                  <Unlock size={16} /> DECRYPT
                </button>
              </div>
              {encryptionResult && (
                <div className="mt-4 p-3 bg-slate-950 border border-dashed border-cyan-700 rounded-lg">
                  <p className="text-[10px] text-cyan-700 mb-1 uppercase">Output:</p>
                  <p className="break-all text-white font-bold">{encryptionResult}</p>
                </div>
              )}
            </div>

            {/* Tool 2: Vulnerability Scanner (Visual Only) */}
            <div className="bg-slate-900/50 border border-cyan-900 rounded-xl p-6 space-y-4 relative overflow-hidden">
               <div className="flex items-center gap-2 text-red-400">
                <AlertTriangle size={20} />
                <h2 className="text-lg font-bold">Vulnerability Scanner</h2>
              </div>
              <p className="text-sm text-slate-500">Simulasi pemindaian kerentanan sistem untuk tujuan edukasi keamanan informasi.</p>
              
              <div className="space-y-3">
                {[
                  { label: 'SQL Injection Test', progress: 100, status: 'SECURE' },
                  { label: 'XSS Protection', progress: 100, status: 'SECURE' },
                  { label: 'Brute Force Shield', progress: 100, status: 'ACTIVE' },
                  { label: 'Port 80/443 Scan', progress: 45, status: 'SCANNING...' },
                ].map((item, i) => (
                  <div key={i} className="space-y-1">
                    <div className="flex justify-between text-[10px]">
                      <span>{item.label}</span>
                      <span className={item.status === 'SECURE' ? 'text-green-500' : 'text-cyan-500'}>{item.status}</span>
                    </div>
                    <div className="w-full h-1 bg-slate-800 rounded-full overflow-hidden">
                      <div 
                        className={`h-full transition-all duration-1000 ${item.status === 'SECURE' ? 'bg-green-500' : 'bg-cyan-500 animate-pulse'}`}
                        style={{ width: `${item.progress}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
              <div className="pt-4">
                <div className="p-4 border border-red-500/20 bg-red-500/5 rounded-lg flex items-center gap-4">
                  <Wifi className="text-red-500 animate-pulse" size={32} />
                  <div>
                    <p className="text-xs font-bold text-red-500">ANCAMAN TERDETEKSI</p>
                    <p className="text-[10px] text-red-400/70">Anomali pada gateway utama. Tim respons siaga.</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

      </main>

      {/* Footer / Status Bar */}
      <footer className="fixed bottom-0 w-full z-50 bg-slate-950 border-t border-cyan-900 px-4 py-2 flex items-center justify-between text-[10px] text-cyan-800">
        <div className="flex gap-4">
          <span className="flex items-center gap-1"><User size={10}/> OPERATOR: ADMIN_SSN</span>
          <span className="flex items-center gap-1"><Settings size={10}/> VERSION: 4.0.2-STABLE</span>
        </div>
        <div className="flex gap-4 items-center">
          <span className="animate-pulse flex items-center gap-1">
             <div className="w-1.5 h-1.5 bg-cyan-500 rounded-full" /> 
             SATELIT TERHUBUNG: ID-294-X
          </span>
          <span className="hidden md:inline">© 2024 KOMANDO CYBER SSN | ALL RIGHTS RESERVED</span>
        </div>
      </footer>
    </div>
  );
};

export default App;

