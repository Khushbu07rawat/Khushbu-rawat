import { BrowserRouter, Routes, Route } from "react-router-dom";
import LandingPage from "./LandingPage";
import Auth from "./pages/Auth";
import Dashboard from "./pages/Dashboard";
import Upload from "./pages/Upload";
import AIAssistant from "./pages/AIAssistant";
import PYQAnalysis from "./pages/PYQAnalysis";
import StudyPlan from "./pages/StudyPlan";
import MySubjects from "./pages/MySubjects";
import Settings from "./pages/Settings";
import { Settings2 } from "lucide-react";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/login" element={<Auth />} />
        <Route path="/register" element={<Auth />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/upload" element={<Upload />} />
        <Route path="/ai-assistant" element={<AIAssistant />} />
        <Route path="/pyq-analysis" element={<PYQAnalysis />} />
        <Route path="/study-plan" element={<StudyPlan />} />
        <Route path="/subjects" element={<MySubjects />} />
        <Route path="/settings" element = {<Settings />} />
        
        
      </Routes>
    </BrowserRouter>
  );
}

export default App;