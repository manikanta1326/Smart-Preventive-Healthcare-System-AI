import { BrowserRouter, Routes, Route } from 'react-router-dom'
import HomePage from './pages/HomePage'
import SymptomCheckerPage from './pages/SymptomCheckerPage'
import FeaturesPage from './pages/FeaturesPage'
import HowToUsePage from './pages/HowToUsePage'
import AboutPage from './pages/AboutPage'
import TeamPage from './pages/TeamPage'
import NotFoundPage from './pages/NotFoundPage'
import Login from "./pages/Login";
import Register from "./pages/Register";
import ProtectedRoute from "./pages/ProtectedRoute";
export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route
    path="/"
    element={
        <ProtectedRoute>
            <HomePage />
        </ProtectedRoute>
    }
/><Route
path="/symptom-checker"
element={
<ProtectedRoute>
<SymptomCheckerPage />
</ProtectedRoute>
}
/>
        <Route path="/features" element={<FeaturesPage />} />
        <Route path="/how-to-use" element={<HowToUsePage />} />
        <Route path="/about" element={<AboutPage />} />
        <Route path="/team" element={<TeamPage />} />
        <Route path="*" element={<NotFoundPage />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        
      </Routes>
    </BrowserRouter>
  )
}