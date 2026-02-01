import React, { useState, useEffect } from 'react';
import axios from 'axios';

// --- STYLES & ANIMATIONS ---
const styles = {
  app: {
    minHeight: '100vh',
    background: 'linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)',
    fontFamily: "'Inter', 'Segoe UI', sans-serif",
    paddingBottom: '50px',
  },
  heroSection: {
    background: 'linear-gradient(to right, #1a2980, #26d0ce)',
    padding: '40px 20px 80px',
    color: 'white',
    textAlign: 'center',
    borderBottomLeftRadius: '50px',
    borderBottomRightRadius: '50px',
    boxShadow: '0 10px 30px rgba(0,0,0,0.2)',
    marginBottom: '-50px',
  },
  title: { fontSize: '2.8rem', fontWeight: '800', margin: '0', letterSpacing: '-1px' },
  subtitle: { fontSize: '1.1rem', opacity: '0.9', marginTop: '5px', fontWeight: '300' },
  
  searchContainer: {
    maxWidth: '850px',
    margin: '0 auto',
    background: 'rgba(255, 255, 255, 0.95)',
    backdropFilter: 'blur(10px)',
    borderRadius: '20px',
    padding: '30px',
    boxShadow: '0 20px 60px rgba(0,0,0,0.15)',
    animation: 'slideDown 0.8s ease-out',
  },
  
  tabGroup: { display: 'flex', gap: '15px', marginBottom: '25px', borderBottom: '2px solid #eee', paddingBottom: '15px' },
  tab: (isActive) => ({
    padding: '10px 20px',
    borderRadius: '30px',
    cursor: 'pointer',
    fontWeight: '600',
    fontSize: '0.95rem',
    transition: 'all 0.3s',
    background: isActive ? '#eef2ff' : 'transparent',
    color: isActive ? '#1a2980' : '#666',
    border: isActive ? '1px solid #1a2980' : '1px solid transparent',
  }),

  inputRow: { display: 'flex', gap: '15px', alignItems: 'center', flexWrap: 'wrap' },
  inputWrapper: { flex: 1, position: 'relative' },
  label: { fontSize: '0.8rem', color: '#888', marginBottom: '5px', display: 'block', fontWeight: '600' },
  input: {
    width: '100%', padding: '15px 15px 15px 45px', borderRadius: '12px',
    border: '1px solid #ddd', fontSize: '1.1rem', fontWeight: '600', color: '#333',
    outline: 'none', transition: '0.3s', backgroundColor: '#f9f9f9'
  },
  icon: { position: 'absolute', left: '15px', top: '42px', fontSize: '1.2rem', color: '#aaa' },
  
  swapBtn: (isRotated) => ({
    width: '45px', height: '45px', borderRadius: '50%', border: '1px solid #ddd',
    background: 'white', cursor: 'pointer', display: 'flex', alignItems: 'center', justifyContent: 'center',
    fontSize: '1.2rem', color: '#1a2980', marginTop: '20px',
    transition: 'transform 0.4s cubic-bezier(0.68, -0.55, 0.27, 1.55)',
    transform: isRotated ? 'rotate(180deg)' : 'rotate(0deg)',
    boxShadow: '0 4px 10px rgba(0,0,0,0.1)'
  }),

  searchBtn: {
    width: '100%', marginTop: '25px', padding: '18px', borderRadius: '12px',
    background: 'linear-gradient(to right, #1a2980, #26d0ce)',
    color: 'white', fontSize: '1.2rem', fontWeight: 'bold', border: 'none',
    cursor: 'pointer', boxShadow: '0 10px 20px rgba(26, 41, 128, 0.3)',
    transition: 'transform 0.2s',
  },

  filterPanel: {
    maxWidth: '850px', margin: '30px auto 10px', background: 'white', padding: '20px',
    borderRadius: '15px', boxShadow: '0 5px 15px rgba(0,0,0,0.05)', animation: 'fadeIn 1s ease-out'
  },
  filterLabel: { fontSize: '0.9rem', fontWeight: 'bold', color: '#555', marginBottom: '10px' },
  filterRow: { display: 'flex', gap: '10px', flexWrap: 'wrap', marginBottom: '15px' },
  filterChip: (isActive) => ({
    padding: '8px 16px', borderRadius: '8px', fontSize: '0.85rem', cursor: 'pointer',
    background: isActive ? '#1a2980' : '#f0f2f5', 
    color: isActive ? 'white' : '#555',
    border: isActive ? '1px solid #1a2980' : '1px solid #ddd', 
    transition: '0.2s', display: 'flex', alignItems: 'center', gap: '5px'
  }),

  resultsContainer: { maxWidth: '850px', margin: '0 auto' },
  card: (index) => ({
    background: 'white', borderRadius: '15px', padding: '25px', marginBottom: '20px',
    boxShadow: '0 5px 15px rgba(0,0,0,0.05)', position: 'relative', overflow: 'hidden',
    borderLeft: '5px solid #1a2980',
    animation: `slideUp 0.5s ease-out ${index * 0.1}s both`
  }),
  
  flexRow: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' },
  trainName: { fontSize: '1.3rem', fontWeight: 'bold', color: '#333' },
  trainNum: { background: '#eee', padding: '4px 8px', borderRadius: '6px', fontSize: '0.8rem', marginLeft: '10px', color: '#666' },
  
  timeSection: { display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: '10px' },
  timeBig: { fontSize: '1.8rem', fontWeight: '800', color: '#1a2980' },
  durationLine: { flex: 1, height: '2px', background: '#ddd', margin: '0 30px', position: 'relative' },
  durationDot: { width: '8px', height: '8px', background: '#ccc', borderRadius: '50%', position: 'absolute', top: '-3px' },
  
  badge: (color, bg) => ({ padding: '6px 12px', borderRadius: '20px', fontWeight: 'bold', fontSize: '0.85rem', color: color, background: bg }),
  
  yellowBox: {
    background: '#fff9c4', color: '#f57f17', padding: '12px', borderRadius: '10px',
    fontWeight: 'bold', textAlign: 'center', marginBottom: '20px', border: '1px solid #fff176'
  }
};

const TIME_SLOTS = [
  { id: '0-6', label: 'Early (0-6)', icon: '🌅', range: [0, 6] },
  { id: '6-12', label: 'Morning (6-12)', icon: '☀️', range: [6, 12] },
  { id: '12-18', label: 'Mid-Day (12-18)', icon: '🌥️', range: [12, 18] },
  { id: '18-24', label: 'Night (18-24)', icon: '🌙', range: [18, 24] },
];

function App() {
  // 1. DATE RESTRICTION LOGIC: Get Today's Date String (YYYY-MM-DD)
  const todayString = new Date().toISOString().split('T')[0];
  
  const [source, setSource] = useState('ERS');
  const [dest, setDest] = useState('TVC');
  const [date, setDate] = useState(todayString); // Default to today
  
  const [routes, setRoutes] = useState([]);
  const [filteredRoutes, setFilteredRoutes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [isSwapped, setIsSwapped] = useState(false);
  const [searchType, setSearchType] = useState('NORMAL'); 
  const [filters, setFilters] = useState({ departure: [], arrival: [], availableOnly: false });
  const [timeLeft, setTimeLeft] = useState("Checking Time...");

  // Timer Effect
  useEffect(() => {
    const timer = setInterval(() => {
      const now = new Date();
      now.setHours(9, 50, 0); 
      const diffMins = 9;
      const diffSecs = 60 - new Date().getSeconds();
      if (searchType === 'TATKAL') {
        setTimeLeft(`🔥 TATKAL WINDOW CLOSING IN: 00:${diffMins}:${diffSecs}`);
      } else {
        setTimeLeft(`⏳ General Booking Open`);
      }
    }, 1000);
    return () => clearInterval(timer);
  }, [searchType]);

  const handleSearch = async () => {
    setLoading(true);
    setTimeout(async () => {
      try {
        const response = await axios.get(`http://127.0.0.1:8000/api/routes?source=${source}&dest=${dest}&date=${date}`);
        const data = response.data.routes || [];
        setRoutes(data);
        setFilteredRoutes(data);
      } catch (err) {
        alert("Backend Error.");
      }
      setLoading(false);
    }, 800);
  };

  // 3. SWAP LOGIC (Fixed)
  const handleSwap = () => {
    setIsSwapped(!isSwapped);
    
    // 1. Flip the Text
    const temp = source;
    setSource(dest);
    setDest(temp);
    
    // 2. CLEAR THE OLD RESULTS (Crucial Fix)
    setRoutes([]);
    setFilteredRoutes([]);
  };
  
  // Filter Effect
  useEffect(() => {
    let result = routes;
    const matchesSlot = (timeStr, selectedSlots) => {
      if (selectedSlots.length === 0) return true;
      const hour = parseInt(timeStr.split(':')[0]);
      return selectedSlots.some(slotId => {
        const slot = TIME_SLOTS.find(s => s.id === slotId);
        return hour >= slot.range[0] && hour < slot.range[1];
      });
    };
    result = result.filter(r => matchesSlot(r.departs, filters.departure));
    result = result.filter(r => matchesSlot(r.arrives, filters.arrival));
    if (filters.availableOnly) result = result.filter(r => parseInt(r.train_no) % 2 === 0);
    setFilteredRoutes(result);
  }, [filters, routes]);

  const toggleFilter = (category, value) => {
    setFilters(prev => {
      const current = prev[category];
      const updated = current.includes(value) ? current.filter(item => item !== value) : [...current, value];
      return { ...prev, [category]: updated };
    });
  };

  // 2. NEW AVAILABILITY LOGIC (WITH TIME CHECK)
  const getAvailability = (trainNo, departureTime) => {
    // A. TIME CHECK: Has the train already left?
    // We compare strings "YYYY-MM-DD" to see if user selected TODAY
    if (date === todayString) {
        const now = new Date();
        const [hours, minutes] = departureTime.split(':').map(Number);
        
        // Create a date object for the train's departure TODAY
        const trainTime = new Date();
        trainTime.setHours(hours, minutes, 0);

        // If Train Time is in the past (< Now), it's DEPARTED
        if (trainTime < now) {
            return { text: "TRAIN DEPARTED", color: '#666', bg: '#e0e0e0' }; // Grey Badge
        }
    }

    // B. MOCK PREDICTION LOGIC (Only runs if train hasn't departed)
    const isEven = parseInt(trainNo) % 2 === 0;
    if (searchType === 'TATKAL') {
       return isEven 
        ? { text: "AVL 12 (Tatkal)", color: '#137333', bg: '#e6f4ea' }
        : { text: "CKWL 4 (Tatkal)", color: '#c5221f', bg: '#fce8e6' };
    }
    return isEven 
      ? { text: "AVAILABLE", color: '#137333', bg: '#e6f4ea' }
      : { text: "WL 45", color: '#c5221f', bg: '#fce8e6' };
  };

  return (
    <div style={styles.app}>
      <style>{`
        @keyframes slideDown { from { transform: translateY(-50px); opacity: 0; } to { transform: translateY(0); opacity: 1; } }
        @keyframes slideUp { from { transform: translateY(50px); opacity: 0; } to { transform: translateY(0); opacity: 1; } }
        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
      `}</style>

      <div style={styles.heroSection}>
        <h1 style={styles.title}>PASSENGER AI</h1>
        <p style={styles.subtitle}>Next-Gen Railway Intelligence System</p>
      </div>

      <div style={styles.searchContainer}>
        <div style={styles.tabGroup}>
          {['NORMAL', 'TATKAL', 'INDIRECT SEARCH'].map(type => (
            <div key={type} onClick={() => setSearchType(type)} style={styles.tab(searchType === type)}>
              {type}
            </div>
          ))}
        </div>

        <div style={{...styles.yellowBox, background: searchType === 'TATKAL' ? '#fff3e0' : '#e8f5e9', color: searchType === 'TATKAL' ? '#d84315' : '#2e7d32'}}>
           {timeLeft}
        </div>

        <div style={styles.inputRow}>
          <div style={styles.inputWrapper}>
            <span style={styles.label}>FROM</span>
            <input style={styles.input} value={source} onChange={e => setSource(e.target.value.toUpperCase())} />
          </div>
          <div style={styles.swapBtn(isSwapped)} onClick={handleSwap}>⇄</div>
          <div style={styles.inputWrapper}>
            <span style={styles.label}>TO</span>
            <input style={styles.input} value={dest} onChange={e => setDest(e.target.value.toUpperCase())} />
          </div>
          <div style={styles.inputWrapper}>
            <span style={styles.label}>DATE</span>
            {/* 3. INPUT RESTRICTION: min={todayString} prevents past dates */}
            <input type="date" min={todayString} style={styles.input} value={date} onChange={e => setDate(e.target.value)} />
          </div>
        </div>

        <button style={styles.searchBtn} onClick={handleSearch} disabled={loading}>
          {loading ? 'Analyzing Network...' : 'SEARCH TRAINS'}
        </button>
      </div>

      {routes.length > 0 && (
        <div style={styles.filterPanel}>
          <div style={{display:'flex', justifyContent:'space-between', alignItems:'center', marginBottom:'15px'}}>
             <span style={{fontWeight:'bold', fontSize:'1.1rem', color:'#333'}}>⚡ Filters</span>
             <span 
               onClick={() => setFilters({departure:[], arrival:[], availableOnly:false})} 
               style={{color:'#1a2980', cursor:'pointer', fontSize:'0.9rem', textDecoration:'underline'}}
             >
               Reset All
             </span>
          </div>

          <div style={styles.filterLabel}>Departure Time</div>
          <div style={styles.filterRow}>
            {TIME_SLOTS.map(slot => (
              <div key={slot.id} onClick={() => toggleFilter('departure', slot.id)} style={styles.filterChip(filters.departure.includes(slot.id))}>
                {slot.icon} {slot.label}
              </div>
            ))}
          </div>

          <div style={styles.filterLabel}>Arrival Time</div>
          <div style={styles.filterRow}>
            {TIME_SLOTS.map(slot => (
              <div key={slot.id} onClick={() => toggleFilter('arrival', slot.id)} style={styles.filterChip(filters.arrival.includes(slot.id))}>
                {slot.icon} {slot.label}
              </div>
            ))}
          </div>

          <div style={styles.filterRow}>
            <div onClick={() => setFilters(prev => ({...prev, availableOnly: !prev.availableOnly}))} style={styles.filterChip(filters.availableOnly)}>
              ✅ Show Available Only
            </div>
          </div>
        </div>
      )}

      <div style={styles.resultsContainer}>
        {routes.length > 0 && <p style={{margin:'20px 0', color:'#666'}}>Showing {filteredRoutes.length} of {routes.length} trains</p>}
        
        {filteredRoutes.map((route, index) => {
          // Pass departure time to logic
          const avail = getAvailability(route.train_no, route.departs);
          return (
            <div key={index} style={styles.card(index)}>
              <div style={styles.flexRow}>
                <div>
                  <span style={styles.trainName}>{route.train_name}</span>
                  <span style={styles.trainNum}>{route.train_no}</span>
                </div>
                <div style={styles.badge(avail.color, avail.bg)}>{avail.text}</div>
              </div>

              <div style={styles.timeSection}>
                <div style={{textAlign:'left'}}>
                  <div style={styles.timeBig}>{route.departs}</div>
                  <div style={{color:'#666', fontSize:'0.9rem'}}>{source}</div>
                  <div style={{color:'#1a2980', fontWeight:'bold', fontSize:'0.8rem'}}>{route.date_start}</div>
                </div>
                <div style={styles.durationLine}>
                  <div style={{...styles.durationDot, left:'0'}}></div>
                  <div style={{...styles.durationDot, right:'0'}}></div>
                  <div style={{position:'absolute', top:'-20px', width:'100%', textAlign:'center', fontSize:'0.8rem', color:'#888'}}>
                    {searchType === 'INDIRECT SEARCH' ? 'via Connector' : 'Direct'}
                  </div>
                </div>
                <div style={{textAlign:'right'}}>
                  <div style={styles.timeBig}>{route.arrives}</div>
                  <div style={{color:'#666', fontSize:'0.9rem'}}>{dest}</div>
                  <div style={{color:'#1a2980', fontWeight:'bold', fontSize:'0.8rem'}}>{route.date_end}</div>
                </div>
              </div>
            </div>
          );
        })}
        {routes.length > 0 && filteredRoutes.length === 0 && (
           <div style={{textAlign:'center', padding:'40px', color:'#888'}}>
             <h3>No trains match these filters.</h3>
           </div>
        )}
      </div>
    </div>
  );
}

export default App;